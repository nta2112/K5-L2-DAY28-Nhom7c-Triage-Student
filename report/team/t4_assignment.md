# Phân công T4 · Mẫu 40 episode · Mã NHOM7C

Mẫu cố định theo mã nhóm (đã khớp `python -m evalkit --sample NHOM7C`, tổng 1009 episode).
Mỗi người gán nguyên nhân gốc (MDL / LBL / SNS / PRC) + bằng chứng có ít nhất một con số
cho 10 episode của mình, nhập vào `error_triage.html` (tab 3, cột **Gán**), rồi Duy Anh
hợp nhất và xuất `ket-qua/triage.json`.

**Phản biện chéo:** mỗi người rà ≥ 5 episode của người kế tiếp theo vòng
AN → DUY_ANH → PHONG → VIET_ANH → AN (số thứ tự 1–5 của người trước).

## AN (An) — 10

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 05-yaw-L1227-11 | yaw | |
| 2 | 05-size-L1325-22 | size | |
| 3 | 02-id-P20021-6 | id | |
| 4 | 05-id-L1370-27 | id | |
| 5 | 01-cls-L1355-40 | cls | episode cls duy nhất trong mẫu |
| 6 | 02-id-L1298-37 | id | |
| 7 | 03-fp-P20131-27 | fp | |
| 8 | 03-miss-L1166-18 | miss | |
| 9 | 04-miss-L1337-29 | miss | |
| 10 | 03-miss-L1194-18 | miss | |

## DUY_ANH (Duy Anh) — 10

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 05-size-L1350-24 | size | |
| 2 | 05-id-P20327-33 | id | |
| 3 | 02-size-L1133-3 | size | |
| 4 | 05-id-L1471-39 | id | |
| 5 | 01-yaw-L1401-55 | yaw | |
| 6 | 03-id-L1111-5 | id | |
| 7 | 03-miss-L1297-23 | miss | |
| 8 | 03-miss-L1329-38 | miss | |
| 9 | 05-miss-L1516-45 | miss | class 5 — đối chiếu phát hiện "suy giảm tập trung ở class 5" trong slices.md |
| 10 | 04-miss-L1288-21 | miss | |

## PHONG (Phong) — 10

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 05-id-P20081-16 | id | |
| 2 | 03-id-L1353-47 | id | |
| 3 | 01-id-L1106-55 | id | cùng track L1106 với #4 |
| 4 | 01-id-L1106-26 | id | cùng track L1106 với #3 |
| 5 | 02-yaw-L1142-6 | yaw | |
| 6 | 03-id-P20227-47 | id | |
| 7 | 03-fp-P20125-22 | fp | |
| 8 | 04-miss-L1130-1 | miss | |
| 9 | 04-miss-L1370-42 | miss | |
| 10 | 05-miss-L1500-41 | miss | class 5 |

## VIET_ANH (Việt Anh) — 10

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 05-yaw-L1184-6 | yaw | |
| 2 | 03-size-L1363-50 | size | |
| 3 | 01-id-P20007-26 | id | |
| 4 | 03-id-L1261-49 | id | |
| 5 | 04-id-P20108-16 | id | |
| 6 | 01-size-L1101-0 | size | |
| 7 | 03-fp-P20160-22 | fp | |
| 8 | 01-miss-L1414-50 | miss | |
| 9 | 03-miss-L1259-48 | miss | |
| 10 | 03-miss-L1250-21 | miss | |

## Phân bổ theo sequence trong student_pack (tổng 40)

| Sequence | Mẫu | AN | DUY_ANH | PHONG | VIET_ANH |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | 7 | 1 | 1 | 2 | 3 |
| sequence_02 | 4 | 2 | 1 | 1 | 0 |
| sequence_03 | 14 | 3 | 3 | 3 | 5 |
| sequence_04 | 5 | 1 | 1 | 2 | 1 |
| sequence_05 | 10 | 3 | 4 | 2 | 1 |

Không chia theo sequence (mỗi người làm rải trên 4–5 sequence) mà chia vòng tròn theo thứ tự mẫu — mọi người đều chạm được miss lẫn lỗi cấu trúc để phản biện chéo công bằng. 10 episode `05-*` (class 5) rơi vào cả 4 người: 3 AN, 4 DUY_ANH, 2 PHONG, 1 VIET_ANH.

## Phân bổ loại lỗi trong mẫu

cls 1 · fp 3 · id 14 · miss 13 · size 5 · yaw 4 — mọi người có đủ cả miss lẫn lỗi cấu trúc (id/yaw/size/cls) để phản biện chéo.

## Manh mối từ T3 (đọc `ket-qua/slices.md` trước khi gán)

- **Class 5 suy giảm mạnh** (84,5% → 44,3%): các episode `05-*` nghiêng MDL (mô hình bỏ class) nhưng phải kiểm: nhãn class 5 có nhảy class giữa frame không → LBL; hộp có đủ điểm LiDAR không → nếu thưa thì SNS.
- **< 8 điểm LiDAR recall ~8% cả hai bản**: episode có `điểm` (median) thấp → SNS hoặc LBL (nhãn rỗng), không phải MDL.
- **Gần khoảng đứt recall cao hơn mặt bằng** → PRC cần bằng chứng mạnh mới gán (sát khoảng đứt mới tính).

## Mẫu format bằng chứng (copy vào ô Evidence)

`trung vị X điểm LiDAR trong hộp ở N frame, cách ego Y m, [sát/giữa] khoảng đứt, [các số đo khác] → MÃ vì [lý do]`
