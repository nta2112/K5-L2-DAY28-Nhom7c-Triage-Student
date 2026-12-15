# Tái lập số liệu — Nhóm 7c (NHOM7C)

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python tools/run_t2_t3.py
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83.4% | 83.4% (5683/6816) | 0 | 5683/6816 | Khớp hoàn toàn |
| Recall | v2 | 79.8% | 79.8% (5438/6816) | 0 | 5438/6816 | Khớp hoàn toàn |
| Precision | v1 | 96.8% | 96.8% (5683/5869) | 0 | 5683/5869 | Khớp hoàn toàn |
| Precision | v2 | 95.9% | 95.9% (5438/5673) | 0 | 5438/5673 | Khớp hoàn toàn |
| IDSW | v1 | 49 | 49 | 0 | số đếm sự kiện | Khớp hoàn toàn |
| IDSW | v2 | 94 | 94 | 0 | số đếm sự kiện | Khớp hoàn toàn |
| Frag | v1 | 207 | 207 | 0 | số đếm sự kiện | Khớp hoàn toàn |
| Frag | v2 | 225 | 225 | 0 | số đếm sự kiện | Khớp hoàn toàn |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.

### Độ nhạy ngưỡng IoU (recall gộp)

| Bản | IoU 0.3 | IoU 0.5 | Chênh |
| --- | --- | --- | --- |
| v1 | 83.4% | 82.1% | -1.2% |
| v2 | 79.8% | 78.6% | -1.2% |

Kết luận v1 → v2 **không đổi** khi đổi ngưỡng: cả hai bản mất ~1,2 điểm recall khi siết IoU 0,3 → 0,5, khoảng cách v1 − v2 giữ ~3,6 điểm. Kết luận "v2 kém hơn v1" không nhạy với ngưỡng khớp, không phải artifact của IoU 0,3.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86.1% (1431/1662) | 98.7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91.5% (987/1079) | 100.0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75.2% (869/1155) | 86.4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78.1% (1110/1422) | 98.7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85.8% (1286/1498) | 98.8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81.2% (1350/1662) | 98.0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86.3% (931/1079) | 98.9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71.4% (825/1155) | 85.1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75.3% (1071/1422) | 97.5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84.2% (1261/1498) | 98.1% (1261/1286) | 16 | 43 |

## Giao thức đã kiểm

- Ngưỡng IoU: **0,3** (BEV), thử thêm 0,5 ở bảng độ nhạy.
- Cách khớp: tham lam theo IoU (cặp cao nhất nhận trước), không xét class.
- Có xét class không: **không** (class-agnostic, đúng giao thức đội mô hình công bố).
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia.
- IDSW: trên mỗi track nhãn, đếm lần pred ID đổi so với lần khớp gần nhất trước; Frag: số đoạn khớp liên tiếp trừ 1 mỗi track.

## Kết luận tái lập

- Số của nhóm **khớp 100%** với số công bố ở cả 8 chỉ số gộp và cả 30 ô theo sequence (v1, v2), khi dùng đúng giao thức đã công bố (BEV IoU ≥ 0,3, greedy, class-agnostic, gộp cộng tử số/mẫu số).
- Không cần phép thử điều chỉnh (`--iou 0.5`, `--consecutive-idsw`) để giải thích chênh lệch vì không có chênh lệch; hai phép thử vẫn chạy để kiểm độ nhạy kết luận (bảng IoU 0,5 ở trên).
- Recall gộp giảm 3,6 điểm (5683 → 5438 TP trên cùng 6816 hộp nhãn = mất 245 cặp khớp), IDSW tăng 45, Frag tăng 18 — hướng các lát cắt ở `slices.md` xác định phần suy giảm tập trung ở đâu.
