"""Pre-export CVAT 3D label linter using only labels, ego motion, and LiDAR points.

Never reads model predictions so annotation QC remains independent of v1/v2.
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evalkit.core import SEQS, _track_rows, find_pack, wrap  # noqa: E402

BOX_COLS = ("x", "y", "z", "l", "w", "h", "yaw")


def load_label_only_seq(seq: str, pack: Path) -> dict:
    """Load labels.csv, support.csv (label rows), ego.json, and bev_points.json."""
    root = pack / seq
    ego = json.loads((root / "ego.json").read_text(encoding="utf-8"))
    T = [None if e is None else np.array(e + [[0.0, 0.0, 1.0]], float) for e in ego["T"]]
    with open(root / "labels.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    labels = {
        "frame": np.array([int(r["frame"]) for r in rows], int),
        "id": np.array([int(r["track_id"]) for r in rows], int),
        "box": np.array([[float(r[k]) for k in BOX_COLS] for r in rows], float).reshape(-1, 7),
        "cls": np.array([int(float(r["cls"])) for r in rows], int),
    }
    support = {}
    with open(root / "support.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["src"] == "label":
                support[(int(r["frame"]), int(r["id"]))] = (int(r["n_points"]), float(r["dist"]))
    bev_raw = json.loads((root / "bev_points.json").read_text(encoding="utf-8"))
    scale = float(bev_raw.get("scale_m", 0.1))
    bev = [
        (np.frombuffer(base64.b64decode(fr), dtype="<i2").astype(np.float32) * scale).reshape(-1, 2)
        for fr in bev_raw["frames"]
    ]
    return {"name": seq, "n_frames": len(ego["timestamps_ms"]), "ego": T, "labels": labels, "support": support, "bev": bev}


def _pts_in_boxes(pts: np.ndarray, boxes: np.ndarray) -> int:
    """Count total LiDAR points falling inside any 2D BEV label box."""
    if not len(pts) or not len(boxes):
        return 0
    hits = 0
    for b in boxes:
        dx, dy = pts[:, 0] - b[0], pts[:, 1] - b[1]
        c, s = math.cos(-b[6]), math.sin(-b[6])
        lx = c * dx - s * dy
        ly = s * dx + c * dy
        hits += int(((np.abs(lx) <= b[3] / 2) & (np.abs(ly) <= b[4] / 2)).sum())
    return hits


def lint_sequence(sd: dict) -> list[dict]:
    """Run all 6 annotation integrity rules on one sequence dict."""
    seq = sd["name"]
    L, sup, ego, bev = sd["labels"], sd["support"], sd["ego"], sd["bev"]
    tracks = _track_rows(L)
    issues: list[dict] = []

    def add(rule: str, track: int | str, frames: str, detail: str):
        issues.append({"seq": seq, "rule": rule, "track": track, "frames": frames, "detail": detail})

    # 1. PHANTOM: 0/1-point frozen boxes (cls != 5)
    for tid, rows in tracks.items():
        if len(rows) < 3 or int(np.bincount(L["cls"][rows]).argmax()) == 5:
            continue
        pts = [sup.get((int(L["frame"][r]), tid), (0, 0.0))[0] for r in rows]
        if np.median(pts) <= 1.0 and L["box"][rows, 3:6].std(axis=0).max() < 1e-4:
            add("PHANTOM", tid, f"f{L['frame'][rows[0]]}-{L['frame'][rows[-1]]}",
                f"n={len(rows)}, med_pts={np.median(pts):.0f}, std_lwh=0.0")

    # 2. SIZE_JUMP: sudden >=1.35x l/w/h jump in vehicle tracks (cls 1..3)
    for tid, rows in tracks.items():
        c0 = int(np.bincount(L["cls"][rows]).argmax())
        if len(rows) < 4 or c0 not in (1, 2, 3):
            continue
        lwh = L["box"][rows, 3:6]
        ratios = lwh.max(axis=0) / np.maximum(lwh.min(axis=0), 1e-3)
        if ratios.max() > 1.35:
            add("SIZE_JUMP", tid, f"f{L['frame'][rows[0]]}-{L['frame'][rows[-1]]}",
                f"cls={c0}, max_ratio={ratios.max():.2f}x, min={lwh.min(0).round(2).tolist()}, max={lwh.max(0).round(2).tolist()}")

    # 3. CLASS_MISMATCH: cls=2 with sedan dims or intra-track class flip
    for tid, rows in tracks.items():
        if len(rows) < 3:
            continue
        cs = sorted({int(c) for c in L["cls"][rows]})
        med = np.median(L["box"][rows, 3:6], axis=0)
        if (len(cs) == 1 and cs[0] == 2 and med[0] < 5.0 and med[2] < 1.9) or len(cs) > 1:
            add("CLASS_MISMATCH", tid, f"f{L['frame'][rows[0]]}-{L['frame'][rows[-1]]}",
                f"cls={cs}, med_lwh={med.round(2).tolist()}")

    # 4. YAW_FLIP: moving track (speed > 2.5 m/s) with >140 deg yaw-vs-velocity reversal
    for tid, rows in tracks.items():
        if len(rows) < 3:
            continue
        opp_frames = []
        intra_flip = False
        for k in range(1, len(rows)):
            fa, fb = int(L["frame"][rows[k - 1]]), int(L["frame"][rows[k]])
            if abs(math.degrees(float(wrap(L["box"][rows[k], 6] - L["box"][rows[k - 1], 6])))) > 140:
                intra_flip = True
            if fb != fa + 1 or ego[fb] is None:
                continue
            pa = (ego[fb] @ np.array([L["box"][rows[k - 1], 0], L["box"][rows[k - 1], 1], 1.0]))[:2]
            dp = L["box"][rows[k], :2] - pa
            spd = math.hypot(dp[0], dp[1])
            if spd > 2.5 and abs(math.degrees(float(wrap(L["box"][rows[k], 6] - math.atan2(dp[1], dp[0]))))) > 140:
                opp_frames.append(fb)
        has_neg_yaw = bool((L["box"][rows, 6] < 0).any())
        if len(opp_frames) >= 2 and (has_neg_yaw or intra_flip):
            add("YAW_FLIP", tid, f"f{opp_frames[0]}-{opp_frames[-1]}",
                f"{len(opp_frames)}/{len(rows) - 1} moving frames reversed >140 deg")

    # 5a. TRACK_ID SPLIT: sudden lateral jump > 4m and velocity residual > 10m
    for tid, rows in tracks.items():
        for k in range(2, len(rows)):
            f0, f1, f2 = int(L["frame"][rows[k - 2]]), int(L["frame"][rows[k - 1]]), int(L["frame"][rows[k]])
            if f1 != f0 + 1 or f2 != f1 + 1 or ego[f1] is None or ego[f2] is None:
                continue
            p0_in_1 = (ego[f1] @ np.array([L["box"][rows[k - 2], 0], L["box"][rows[k - 2], 1], 1.0]))[:2]
            vel = L["box"][rows[k - 1], :2] - p0_in_1
            p1_in_2 = (ego[f2] @ np.array([L["box"][rows[k - 1], 0], L["box"][rows[k - 1], 1], 1.0]))[:2]
            pred2 = p1_in_2 + ego[f2][:2, :2] @ vel
            dp = L["box"][rows[k], :2] - p1_in_2
            yaw = float(L["box"][rows[k], 6])
            lat = abs(-dp[0] * math.sin(yaw) + dp[1] * math.cos(yaw))
            res = math.hypot(L["box"][rows[k], 0] - pred2[0], L["box"][rows[k], 1] - pred2[1])
            if lat > 4.0 and res > 10.0:
                add("TRACK_ID", tid, f"f{f2}", f"SPLIT candidate: lat={lat:.2f}m, vel_res={res:.2f}m")

    # 5b. TRACK_ID MERGE: consecutive gap=1 tracks aligned by constant-velocity extrapolation
    tinfo = {
        tid: (int(L["frame"][r[0]]), int(L["frame"][r[-1]]), r, int(np.bincount(L["cls"][r]).argmax()), np.median(L["box"][r, 3:6], 0))
        for tid, r in tracks.items()
    }
    for ta, (fa0, fa1, ra, ca, lwha) in tinfo.items():
        if len(ra) < 2 or L["frame"][ra[-1]] != L["frame"][ra[-2]] + 1 or ego[fa1] is None:
            continue
        pa_prev = (ego[fa1] @ np.array([L["box"][ra[-2], 0], L["box"][ra[-2], 1], 1.0]))[:2]
        va = L["box"][ra[-1], :2] - pa_prev
        for tb, (fb0, fb1, rb, cb, lwhb) in tinfo.items():
            if ta == tb or fb0 != fa1 + 1 or ego[fb0] is None or ca != cb or len(ra) + len(rb) < 4:
                continue
            T = ego[fb0]
            pos = (T @ np.array([L["box"][ra[-1], 0], L["box"][ra[-1], 1], 1.0]))[:2] + T[:2, :2] @ va
            d_ext = math.hypot(L["box"][rb[0], 0] - pos[0], L["box"][rb[0], 1] - pos[1])
            dyaw = abs(math.degrees(float(wrap(L["box"][rb[0], 6] - L["box"][ra[-1], 6]))))
            srel = float(np.abs(lwha - lwhb).max() / max(lwha.max(), 0.5))
            if d_ext < 2.5 and dyaw < 20.0 and srel < 0.2:
                add("TRACK_ID", f"{ta}+{tb}", f"f{fa0}-{fb1}",
                    f"MERGE candidate: d_extrap={d_ext:.2f}m, dyaw={dyaw:.1f}deg, srel={srel:.2f}")

    # 6. FRAME_SHIFT: consecutive >=3 frames where bev_points[f] fits labels[f-1] or labels[f+1] >1.5x better than labels[f]
    n_f = sd["n_frames"]
    by_frame = [L["box"][L["frame"] == f] for f in range(n_f)]
    h0s = [_pts_in_boxes(bev[f], by_frame[f]) for f in range(n_f)]
    for sdir, off in (("-1", -1), ("+1", 1)):
        run_start, ratios = None, []
        for f in range(n_f):
            nf = f + off
            h_alt = _pts_in_boxes(bev[f], by_frame[nf]) if 0 <= nf < n_f else 0
            ratio = h_alt / max(h0s[f], 1)
            if ratio > 1.5 and h_alt >= 30:
                if run_start is None:
                    run_start = f
                ratios.append(ratio)
            else:
                if run_start is not None and len(ratios) >= 3:
                    add("FRAME_SHIFT", "ALL", f"f{run_start}-{f - 1}",
                        f"labels shifted {sdir} frame vs LiDAR (median hit ratio {np.median(ratios):.1f}x over {len(ratios)} frames)")
                run_start, ratios = None, []
        if run_start is not None and len(ratios) >= 3:
            add("FRAME_SHIFT", "ALL", f"f{run_start}-{n_f - 1}",
                f"labels shifted {sdir} frame vs LiDAR (median hit ratio {np.median(ratios):.1f}x over {len(ratios)} frames)")

    return issues


def run_self_test() -> None:
    """Verify all 6 detectors on minimal synthetic data."""
    n = 6
    ego = [np.eye(3)] * n
    rows = []
    sup = {}
    bev = [np.zeros((0, 2), dtype=np.float32) for _ in range(n)]

    def push(f, tid, x, y, l, w, h, yaw, cls, pts):
        rows.append((f, tid, x, y, l, w, h, yaw, cls))
        sup[(f, tid)] = (pts, math.hypot(x, y))

    # 1. PHANTOM
    for f in range(3):
        push(f, 101, 20.0, 0.0, 4.4, 1.8, 1.6, 0.0, 1, 0)
    # 2. SIZE_JUMP
    for f in range(4):
        push(f, 102, 10.0, 10.0 + f, 4.2 if f < 2 else 6.0, 1.8, 1.5, 1.57, 1, 50)
    # 3. CLASS_MISMATCH
    for f in range(3):
        push(f, 103, -10.0, 5.0 + f, 4.3, 1.8, 1.5, 1.57, 2, 40)
    # 4. YAW_FLIP (moving +y at 5 m/frame, yaw flipped to -pi/2)
    for f in range(4):
        push(f, 104, 5.0, 5.0 + 5.0 * f, 4.4, 1.8, 1.5, -1.57 if f >= 1 else 1.57, 1, 40)
    # 5a. SPLIT
    for f, x in enumerate((0.0, 0.0, 0.0, 12.0)):
        push(f, 105, x, -20.0 + 5.0 * f, 4.4, 1.8, 1.5, 1.57, 1, 40)
    # 5b. MERGE
    push(0, 106, -5.0, 0.0, 4.4, 1.8, 1.5, 1.57, 1, 40)
    push(1, 106, -5.0, 5.0, 4.4, 1.8, 1.5, 1.57, 1, 40)
    push(2, 107, -5.0, 10.0, 4.4, 1.8, 1.5, 1.57, 1, 40)
    push(3, 107, -5.0, 15.0, 4.4, 1.8, 1.5, 1.57, 1, 40)
    # 6. FRAME_SHIFT (pts at f=2,3,4 match box positions of f=3,4,5)
    for f in range(6):
        push(f, 108, 30.0 + 10.0 * f, 30.0, 4.0, 2.0, 1.5, 0.0, 1, 120)
        if f in (2, 3, 4):
            xs = np.linspace(30.0 + 10.0 * (f + 1) - 1.5, 30.0 + 10.0 * (f + 1) + 1.5, 120)
            bev[f] = np.column_stack([xs, np.full(120, 30.0, dtype=np.float32)]).astype(np.float32)

    sd = {
        "name": "synthetic_00",
        "n_frames": n,
        "ego": ego,
        "labels": {
            "frame": np.array([r[0] for r in rows], int),
            "id": np.array([r[1] for r in rows], int),
            "box": np.array([[r[2], r[3], 0.0, r[4], r[5], r[6], r[7]] for r in rows], float),
            "cls": np.array([r[8] for r in rows], int),
        },
        "support": sup,
        "bev": bev,
    }
    found = {i["rule"] for i in lint_sequence(sd)}
    expected = {"PHANTOM", "SIZE_JUMP", "CLASS_MISMATCH", "YAW_FLIP", "TRACK_ID", "FRAME_SHIFT"}
    assert expected <= found, f"Missing rules in self-test: {expected - found}; got {found}"
    print("Self-test PASS: all 6 rules detected ->", sorted(found))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pack", help="path to student_pack/")
    ap.add_argument("--seq", nargs="*", help="sequences to lint (default: all 5)")
    ap.add_argument("--json", action="store_true", help="output JSON")
    ap.add_argument("--self-test", action="store_true", help="run built-in self-test")
    args = ap.parse_args()
    if args.self_test:
        run_self_test()
        return

    pack = find_pack(args.pack)
    seqs = args.seq or SEQS
    t0 = time.perf_counter()
    all_issues: list[dict] = []
    n_boxes = n_tracks = 0
    for s in seqs:
        sd = load_label_only_seq(s, pack)
        n_boxes += len(sd["labels"]["id"])
        n_tracks += len(_track_rows(sd["labels"]))
        all_issues.extend(lint_sequence(sd))
    elapsed = time.perf_counter() - t0

    if args.json:
        print(json.dumps({"elapsed_s": round(elapsed, 3), "n_boxes": n_boxes, "n_tracks": n_tracks, "issues": all_issues}, indent=2, ensure_ascii=False))
        return

    counts: dict[str, int] = {}
    for iss in all_issues:
        counts[iss["rule"]] = counts.get(iss["rule"], 0) + 1
    print(f"Scanned {len(seqs)} sequences ({n_tracks} tracks, {n_boxes} boxes) in {elapsed:.2f}s -> {len(all_issues)} issues")
    print("Summary by rule:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    for iss in all_issues:
        print(f"  [{iss['seq']}] {iss['rule']:14s} track={str(iss['track']):10s} {iss['frames']:8s} | {iss['detail']}")


if __name__ == "__main__":
    main()
