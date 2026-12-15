# Phân công T4 · Mẫu 40 episode · Mã NHOM7C

Mẫu cố định theo mã nhóm (đã khớp `python -m evalkit --sample NHOM7C`, tổng 1009 episode).
**Mỗi người nắm trọn một sequence** (Việt Anh nắm hai seq nhỏ) — không lẫn lộn, tiện phản biện.
Mỗi người gán nguyên nhân gốc (MDL / LBL / SNS / PRC) + bằng chứng có ít nhất một con số
cho episode của mình, nhập vào `error_triage.html` (tab 3, cột **Gán**), rồi Duy Anh
hợp nhất và xuất `ket-qua/triage.json`.

**Phản biện chéo theo vòng (mỗi người ≥ 5 episode của người sau):**
AN (03) → DUY_ANH (05) → PHONG (01) → VIET_ANH (02+04) → AN (03)

| Người | Sequence | Số episode |
| --- | --- | --- |
| An | sequence_03 | 14 |
| Duy Anh | sequence_05 | 10 |
| Phong | sequence_01 | 7 |
| Việt Anh | sequence_02 + sequence_04 | 4 + 5 = 9 |

## AN — sequence_03 (14)

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 03-id-L1353-47 | id | |
| 2 | 03-size-L1363-50 | size | |
| 3 | 03-id-L1261-49 | id | |
| 4 | 03-id-L1111-5 | id | |
| 5 | 03-id-P20227-47 | id | |
| 6 | 03-fp-P20131-27 | fp | |
| 7 | 03-miss-L1297-23 | miss | |
| 8 | 03-fp-P20125-22 | fp | |
| 9 | 03-fp-P20160-22 | fp | 3 fp — kiểm có cùng khu vực/vật không (fp cụm → LBL nhãn thiếu) |
| 10 | 03-miss-L1166-18 | miss | |
| 11 | 03-miss-L1329-38 | miss | |
| 12 | 03-miss-L1259-48 | miss | |
| 13 | 03-miss-L1194-18 | miss | |
| 14 | 03-miss-L1250-21 | miss | |

## DUY_ANH — sequence_05 (10, toàn bộ class 5)

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 05-yaw-L1227-11 | yaw | |
| 2 | 05-size-L1350-24 | size | |
| 3 | 05-id-P20081-16 | id | |
| 4 | 05-yaw-L1184-6 | yaw | |
| 5 | 05-size-L1325-22 | size | |
| 6 | 05-id-P20327-33 | id | |
| 7 | 05-id-L1370-27 | id | |
| 8 | 05-id-L1471-39 | id | |
| 9 | 05-miss-L1516-45 | miss | class 5 — đối chiếu "suy giảm tập trung ở class 5" trong slices.md |
| 10 | 05-miss-L1500-41 | miss | class 5 |

## PHONG — sequence_01 (7)

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 01-id-L1106-55 | id | cùng track L1106 với #3 — xử lý nhất quán |
| 2 | 01-id-P20007-26 | id | |
| 3 | 01-id-L1106-26 | id | cùng track L1106 với #1 |
| 4 | 01-cls-L1355-40 | cls | episode cls duy nhất trong mẫu |
| 5 | 01-yaw-L1401-55 | yaw | |
| 6 | 01-size-L1101-0 | size | |
| 7 | 01-miss-L1414-50 | miss | |

## VIET_ANH — sequence_02 + sequence_04 (9)

| # | Episode | Loại | Ghi chú |
| --- | --- | --- | --- |
| 1 | 02-id-P20021-6 | id | |
| 2 | 02-size-L1133-3 | size | |
| 3 | 02-yaw-L1142-6 | yaw | |
| 4 | 02-id-L1298-37 | id | |
| 5 | 04-id-P20108-16 | id | |
| 6 | 04-miss-L1130-1 | miss | frame 1 — đầu sequence, kiểm đầu vào |
| 7 | 04-miss-L1337-29 | miss | |
| 8 | 04-miss-L1370-42 | miss | |
| 9 | 04-miss-L1288-21 | miss | |

## Phân bổ loại lỗi trong mẫu

cls 1 · fp 3 · id 14 · miss 13 · size 5 · yaw 4.

## Manh mối từ T3 (đọc `ket-qua/slices.md` trước khi gán)

- **sequence_05 = class 5 suy giảm mạnh** (84,5% → 44,3%): nghiêng MDL (mô hình bỏ class) nhưng phải kiểm từng episode: nhãn có nhảy class giữa frame không → LBL; hộp có đủ điểm LiDAR không → thưa thì SNS.
- **< 8 điểm LiDAR recall ~8% cả hai bản**: episode có `điểm` (median) thấp → SNS hoặc LBL (nhãn rỗng), không phải MDL.
- **Gần khoảng đứt recall cao hơn mặt bằng** → PRC cần bằng chứng mạnh mới gán (sát khoảng đứt mới tính); sequence 02–04 có khoảng đứt dữ liệu — Việt Anh kiểm kỹ các miss có dồn quanh đó không.
- fp cụm trên một vật có thật → LBL (nhãn thiếu); miss nơi điểm mỏng dần → SNS; miss nhấp nháy / đổi ID chỗ bị che → MDL.

## Mẫu format bằng chứng (copy vào ô Evidence)

`trung vị X điểm LiDAR trong hộp ở N frame, cách ego Y m, [sát/giữa] khoảng đứt, [các số đo khác] → MÃ vì [lý do]`
