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

| # | Episode | Loại | Mã | Bằng chứng |
| --- | --- | --- | --- | --- |
| 1 | 03-id-L1353-47 | id | **MDL** | vật tĩnh 7 frame (d=35,6–35,8 m, yaw 159–164°, trung vị 20–23 điểm) mà v2 hoán đổi ID giữa 2 vật đỗ cạnh nhau: P20230 rời L1353→L1346, P20227 nhảy L1346→L1353 đúng f47; v1 giữ nguyên P20233/P20234 suốt track → MDL |
| 2 | 03-size-L1363-50 | size | **MDL** | nhãn ổn định l=11,7–12,7 m suốt track (không nhảy); v2 đo l=7,65 m (sai 1,62×) ở 9/10 frame (f50–58, IoU ~0,56) trong khi v1 đo đúng 12,0–12,7 m cùng các frame → MDL vì lỗi kích thước hệ thống của riêng v2 |
| 3 | 03-id-L1261-49 | id | **SNS** | hộp nhãn 0 điểm LiDAR ở f44–50 (chỉ có 701 điểm từ f51 khi vật đến gần); pred chỉ khớp nhát f49 giữa chuỗi miss f44–48; v1 hành xử y hệt (P20241 f49 giữa chuỗi miss) → SNS vì không thấy được vật |
| 4 | 03-id-L1111-5 | id | **PRC** | v2 đổi P20009→P20034 đúng f5, v1 đổi **y hệt** P20009→P20034 cùng f5; f5 là khoảng đứt dữ liệu, điểm LiDAL rơi 28→12 đúng frame đó; lỗi xuất hiện ở cả 2 bản → PRC vì xử lý khoảng đứt, không phải lỗi riêng v2 |
| 5 | 03-id-P20227-47 | id | **MDL** | P20227 khớp L1346 f43–46 rồi nhảy sang L1353 f47–50 (2 vật tĩnh đỗ cách nhau 7 m); cùng sự kiện hoán đổi ID với `03-id-L1353-47`; v1 không hoán đổi → MDL |
| 6 | 03-fp-P20131-27 | fp | **SNS** | L1262 có nhãn f27–29 (không thiếu nhãn, nhãn không trôi: yaw 266–271°, l ổn); điểm LiDAR trong hộp rơi còn 15–20 điểm đúng f27–29 (từ 102 ở f31); cả v1 (P20134) và v2 (P20131) cùng mất khớp f27–29 → SNS vì LiDAR thưa tạm thời |
| 7 | 03-miss-L1297-23 | miss | **SNS** | 0 điểm LiDAR ở f23–25 khi vật ở xa 48–73 m, điểm về dần (72→1612→4717) khi tiến gần; nhãn ổn định l=10,1–12,8 m; v1 cũng miss 8/8 frame → SNS vì dữ liệu thưa theo khoảng cách |
| 8 | 03-fp-P20125-22 | fp | **PRC** | sát khoảng đứt f21; số dòng nhãn rơi 53→35 đúng sau gap (nhiều track nhãn biến mất); cụm fp xuất hiện ở cả v1 lẫn v2 cùng khu vực → PRC vì xử lý khoảng đứt làm mất nhãn |
| 9 | 03-fp-P20160-22 | fp | **PRC** | cùng cụm fp sau khoảng đứt f21 với #8 (P20160 f21–24, v1 cũng có P20163 c4 cùng khu vực f22–24) → PRC |
| 10 | 03-miss-L1166-18 | miss | **MDL** | điểm LiDAR tăng đều 12→111 khi tiến gần (d 52→15 m), nhãn ổn định; v1 bắt được cả 3 frame (miss 0/3), riêng v2 bỏ sót f18–20 → MDL vì bỏ sót class 5 dù đủ điểm |
| 11 | 03-miss-L1329-38 | miss | **SNS** | 0 điểm LiDAR suốt 12 frame (f38–50) dù d=22 m; cả cụm phía trước (L1262, L1334–1337) cùng 0 điểm ở f40 — mất điểm theo cả cung; v1 cũng miss → SNS |
| 12 | 03-miss-L1259-48 | miss | **SNS** | 2587 điểm ở f46 rồi 0 điểm f48–50 (mất đột ngột khi ra xa 14→24 m); v1 cũng miss 3/3 → SNS |
| 13 | 03-miss-L1194-18 | miss | **MDL** | 59/17/92 điểm ở 3 frame, d=17–22 m, nhãn ổn định; v1 bắt được cả 3 frame (miss 0/3), riêng v2 bỏ sót → MDL |
| 14 | 03-miss-L1250-21 | miss | **PRC** | sau khoảng đứt f21, cả cụm track (L1248, L1250, L1253, L1258, L1287…) cùng "teleport" +21 m/frame (14,5→35,3→46,0→56,8 m — phi vật lý) và 0 điểm; lệch frame giữa nhãn và dữ liệu quanh gap; v1 cũng miss 3/4 → PRC, không phải SNS từng hộp riêng lẻ |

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
