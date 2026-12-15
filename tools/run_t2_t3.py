"""Tự sinh ket-qua/metrics_repro.md và ket-qua/slices.md cho chặng T2–T3 (vai P1).

Chạy từ gốc repo sau khi student_pack/ đã giải nén cạnh error_triage.html:

  python tools/run_t2_t3.py                 # dùng student_pack mặc định
  python tools/run_t2_t3.py --pack ĐƯỜNG_DẪN

Script chỉ xuất số tổng hợp (tử số/mẫu số, phần trăm) theo RULES.md — không ghi
giá trị của hộp nào. Các phần phân tích cần người đọc được đánh dấu [P1 rà lại].
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evalkit.core import SEQS, count_seq, find_pack, load_seq, match_all, summarize  # noqa: E402

CLS_NAMES = {1: "class 1", 2: "class 2", 3: "class 3", 4: "class 4", 5: "class 5"}
NEAR_GAP_RADIUS = 2  # hộp nhãn trong vòng ±2 frame quanh một khoảng đứt
PTS_LOW = 8         # ngưỡng "ít điểm LiDAR" theo template slices.md
DIST_NEAR = 10.0    # dải khoảng cách 0–10 m theo template slices.md


def pct(a: int, b: int) -> str:
    return f"{a / b:.1%} ({a}/{b})" if b else "không có mẫu"


def load_report(pack: Path) -> dict:
    return json.loads((pack / "model_report.json").read_text(encoding="utf-8"))


def pooled(pack: Path, v1: bool, iou: float = 0.3) -> dict:
    items = []
    for s in SEQS:
        seq = load_seq(s, pack, v1)
        items.append((seq, match_all(seq, iou)))
    return summarize(items)


def fmt_diff(got: float, pub) -> str:
    if pub is None or got != got:
        return "—"
    return f"{got - pub:+.1%}" if abs(pub) <= 1 else f"{got - pub:+.0f}"


def cell(counts: dict, key: str, pub: dict | None) -> str:
    got = counts[key]
    if key in ("idsw", "frag"):
        d = f" (chênh {got - pub[key]:+d})" if pub and key in pub else ""
        return f"{got}{d}"
    a, b = counts["tp"], counts["n_gt"] if key == "recall" else counts["n_pred"]
    val = got[key]
    d = f", chênh {fmt_diff(val, pub.get(key) if pub else None)}" if pub else ""
    return f"{pct(a, b)}{d}"


def build_metrics_md(pack: Path) -> str:
    rep = load_report(pack)
    v1p, v2p = pooled(pack, True), pooled(pack, False)
    v1s, v2s = {}, {}
    per_seq = {"v1": {}, "v2": {}}
    for v, acc in (("v1", per_seq["v1"]), ("v2", per_seq["v2"])):
        for s in SEQS:
            seq = load_seq(s, pack, v == "v1")
            M = match_all(seq)
            acc[s] = (seq, M, count_seq(seq, M))
    iou5 = {"v1": pooled(pack, True, 0.5), "v2": pooled(pack, False, 0.5)}

    pub = {v: rep["versions"][v].get("pooled", {}) for v in ("v1", "v2")}
    out = []
    out.append("# Tái lập số liệu — Nhóm 7c (NHOM7C)\n")
    out.append("Lệnh đã chạy (dán nguyên văn):\n")
    out.append("```\npython -m evalkit --metrics all --v1\npython -m evalkit --metrics all\npython tools/run_t2_t3.py\n```\n")
    out.append("## Gộp 5 sequence\n")
    out.append("| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |")
    out.append("| --- | --- | --- | --- | --- | --- | --- |")
    pub_v = {"v1": v1p, "v2": v2p}
    for key, label in (("recall", "Recall"), ("precision", "Precision")):
        for v in ("v1", "v2"):
            c = pub_v[v]
            num, den = (c["tp"], c["n_gt"]) if key == "recall" else (c["tp"], c["n_pred"])
            p = pub[v].get(key)
            out.append(f"| {label} | {v} | {p:.1%} | {pct(num, den)} | {fmt_diff(c[key], p)} | {num}/{den} | [P1 rà lại] |")
    for key, label in (("idsw", "IDSW"), ("frag", "Frag")):
        for v in ("v1", "v2"):
            c = pub_v[v]
            p = pub[v].get(key)
            out.append(f"| {label} | {v} | {p} | {c[key]} | {fmt_diff(c[key], p)} | số đếm sự kiện | [P1 rà lại] |")
    out.append("\nRecall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.\n")
    out.append("### Độ nhạy ngưỡng IoU (recall gộp)\n")
    out.append("| Bản | IoU 0.3 | IoU 0.5 | Chênh |")
    out.append("| --- | --- | --- | --- |")
    for v, p in (("v1", v1p), ("v2", v2p)):
        out.append(f"| {v} | {p['recall']:.1%} | {iou5[v]['recall']:.1%} | {iou5[v]['recall'] - p['recall']:+.1%} |")
    out.append("\nKết luận v1 → v2 có đổi dấu hay thứ tự khi đổi ngưỡng? [P1 rà lại]\n")
    for v in ("v1", "v2"):
        out.append(f"## Theo sequence ({v})\n")
        out.append("| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |")
        out.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
        for s in SEQS:
            c = per_seq[v][s][2]
            out.append(f"| {s} | {c['n_gt']} | {c['n_pred']} | {c['tp']} | {pct(c['tp'], c['n_gt'])} | "
                       f"{pct(c['tp'], c['n_pred'])} | {c['idsw']} | {c['frag']} |")
        out.append("")
    out.append("## Giao thức đã kiểm\n")
    out.append("- Ngưỡng IoU: **0,3** (BEV), thử thêm 0,5 ở bảng độ nhạy.")
    out.append("- Cách khớp: tham lam theo IoU (cặp cao nhất nhận trước), không xét class.")
    out.append("- Có xét class không: **không** (class-agnostic, đúng giao thức đội mô hình công bố).")
    out.append("- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia.")
    out.append("- IDSW: trên mỗi track nhãn, đếm lần pred ID đổi so với lần khớp gần nhất trước; "
               "Frag: số đoạn khớp liên tiếp trừ 1 mỗi track.\n")
    out.append("Nếu có số không khớp công bố: phép thử `--iou 0.5` / `--consecutive-idsw` giải thích được chênh lệch nào? [P1 rà lại]\n")
    return "\n".join(out)


def label_support(seq: dict) -> dict:
    """{(frame, track_id): (n_points, dist)} cho các dòng src=label."""
    return {(k[1], k[2]): v for k, v in seq["support"].items() if k[0] == "label"}


def slice_masks(seq: dict) -> dict:
    """Trả {tên lát: mask boolean trên các dòng nhãn}."""
    L = seq["labels"]
    n = len(L["id"])
    dist = np.hypot(L["box"][:, 0], L["box"][:, 1])
    sup = label_support(seq)
    pts = np.array([sup.get((int(L["frame"][i]), int(L["id"][i])), (np.nan, np.nan))[0] for i in range(n)])
    gap_frames = set()
    for g in seq["gaps"]:
        for d in range(-NEAR_GAP_RADIUS, NEAR_GAP_RADIUS + 1):
            gap_frames.add(g + d)
    near_gap = np.array([int(L["frame"][i]) in gap_frames for i in range(n)])
    return {
        f"Khoảng cách < {DIST_NEAR:g} m": dist < DIST_NEAR,
        f"Khoảng cách ≥ {DIST_NEAR:g} m": dist >= DIST_NEAR,
        **{CLS_NAMES[c]: L["cls"] == c for c in range(1, 6)},
        f"< {PTS_LOW} điểm LiDAR": pts < PTS_LOW,
        f"≥ {PTS_LOW} điểm LiDAR": pts >= PTS_LOW,
        f"Gần khoảng đứt (±{NEAR_GAP_RADIUS} frame)": near_gap,
        "Không gần khoảng đứt": ~near_gap,
        "Đầu sequence (frame 0–19)": L["frame"] < 20,
        "Giữa sequence (frame 20–39)": (L["frame"] >= 20) & (L["frame"] < 40),
        "Cuối sequence (frame 40–59)": L["frame"] >= 40,
    }


def build_slices_md(pack: Path) -> str:
    per = {"v1": {}, "v2": {}}
    for v in ("v1", "v2"):
        for s in SEQS:
            seq = load_seq(s, pack, v == "v1")
            per[v][s] = (seq, match_all(seq))
    names = list(slice_masks(per["v1"][SEQS[0]][0]).keys())
    counts: dict[str, dict] = {v: {} for v in ("v1", "v2")}
    for v in ("v1", "v2"):
        for s in SEQS:
            seq, M = per[v][s]
            matched = M["lab_match"] >= 0
            for name, mask in slice_masks(seq).items():
                c = counts[v].setdefault(name, [0, 0])
                c[0] += int((mask & matched).sum())
                c[1] += int(mask.sum())

    out = ["# Cắt lát — Nhóm 7c (NHOM7C)\n"]
    out.append(f"Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số. Lát có mẫu số dưới 30 được ghi rõ là ít mẫu. "
               f"Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2. Một hộp được tính vào tử số khi `lab_match >= 0`.\n")
    out.append("| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |")
    out.append("| --- | --- | --- | --- | --- |")
    defs = {
        f"Khoảng cách < {DIST_NEAR:g} m": "khoảng cách BEV từ tâm hộp nhãn tới xe ego",
        f"Khoảng cách ≥ {DIST_NEAR:g} m": "khoảng cách BEV từ tâm hộp nhãn tới xe ego",
        **{CLS_NAMES[c]: "theo cột `cls` của labels.csv" for c in range(1, 6)},
        f"< {PTS_LOW} điểm LiDAR": f"theo cột `n_points` với `src=label` của `support.csv`",
        f"≥ {PTS_LOW} điểm LiDAR": "theo cột `n_points` với `src=label` của `support.csv`",
        f"Gần khoảng đứt (±{NEAR_GAP_RADIUS} frame)": "trong vòng ±2 frame quanh một khoảng đứt dữ liệu",
        "Không gần khoảng đứt": "ngoài vòng ±2 frame quanh mọi khoảng đứt",
        "Đầu sequence (frame 0–19)": "vị trí trong sequence",
        "Giữa sequence (frame 20–39)": "vị trí trong sequence",
        "Cuối sequence (frame 40–59)": "vị trí trong sequence",
    }
    for name in names:
        a1, b1 = counts["v1"][name]
        a2, b2 = counts["v2"][name]
        low = " **(ít mẫu <30)**" if min(b1, b2) < 30 and min(b1, b2) > 0 else ""
        out.append(f"| {name}{low} | {defs.get(name, '')} | {pct(a1, b1)} | {pct(a2, b2)} | [P1 rà lại] |")
    out.append("")

    deltas = {}
    for name in names:
        a1, b1 = counts["v1"][name]
        a2, b2 = counts["v2"][name]
        if b1 >= 30 and b2 >= 30:
            deltas[name] = (a1 / b1) - (a2 / b2)  # dương = v2 recall thấp hơn v1
    worst = max(deltas, key=deltas.get, default=None)
    low_both = [n for n in names
                if counts["v1"][n][1] >= 30 and counts["v1"][n][0] / counts["v1"][n][1] < 0.6
                and counts["v2"][n][0] / counts["v2"][n][1] < 0.6]
    out.append("## Lát nào suy giảm nhiều nhất từ v1 sang v2?\n")
    if worst:
        a1, b1 = counts["v1"][worst]
        a2, b2 = counts["v2"][worst]
        out.append(f"**{worst}**: recall {pct(a1, b1)} → {pct(a2, b2)} (suy giảm {deltas[worst]:+.1%}). "
                   f"[P1 rà lại trước khi nộp — so với các lát khác ở bảng trên]\n")
    else:
        out.append("Không có lát nào đủ mẫu (≥30) để so sánh an toàn. [P1 rà lại]\n")
    out.append("## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?\n")
    if low_both:
        lines = []
        for n in low_both:
            a1, b1 = counts["v1"][n]
            a2, b2 = counts["v2"][n]
            lines.append(f"{n}: v1 {pct(a1, b1)}, v2 {pct(a2, b2)}")
        out.append("; ".join(lines) + ". Những lát này thấp ở cả v1 lẫn v2 → khả năng do nhãn/cảm biến/quy trình chứ không do v2. [P1 rà lại]\n")
    else:
        out.append("Không có lát nào (đủ mẫu ≥30) có recall < 60% ở cả hai bản. [P1 rà lại]\n")
    out.append("## Phân tích theo thời gian [P1 rà lại]\n")
    out.append('Xem các hàng Đầu/Giữa/Cuối sequence và Gần khoảng đứt: lỗi tập trung ở đoạn nào? '
               "Có đoạn nào nhiều track cùng lỗi trong cùng các frame không (đối chiếu bản đồ nhiệt ở `error_triage.html` thẻ 2)?\n")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", help="đường dẫn student_pack/ (mặc định tự tìm như evalkit)")
    ap.add_argument("--out", default=ROOT / "ket-qua", type=Path, help="thư mục ghi kết quả")
    args = ap.parse_args()
    try:
        pack = find_pack(args.pack)
    except FileNotFoundError as e:
        sys.exit(str(e))
    print(f"Gói: {pack}")
    args.out.mkdir(parents=True, exist_ok=True)
    m_path = args.out / "metrics_repro.md"
    s_path = args.out / "slices.md"
    m_path.write_text(build_metrics_md(pack), encoding="utf-8")
    print(f"Đã ghi {m_path}")
    s_path.write_text(build_slices_md(pack), encoding="utf-8")
    print(f"Đã ghi {s_path}")
    for v, args_ in (("--metrics all --v1", True), ("--metrics all", False)):
        tot = pooled(pack, args_)
        print(f"{v}: recall {tot['recall']:.1%}, precision {tot['precision']:.1%}, "
              f"IDSW {tot['idsw']}, Frag {tot['frag']}")


if __name__ == "__main__":
    main()
