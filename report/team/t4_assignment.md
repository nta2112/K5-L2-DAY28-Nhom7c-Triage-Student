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

> Lưu ý: `01-id-L1106-55` (**SNS**) và `01-id-L1106-26` (**MDL**) nằm trên cùng track `L1106` nhưng có nguyên nhân gốc **khác nhau**; tệp `ket-qua/triage_phong_seq01.json` đã xuất theo định dạng mảng (`root_cause`) để P2 (Duy Anh) nhập thẳng vào `error_triage.html`, còn `ket-qua/triage_an_seq03.json` đang ở dạng dict (`cause`) nên cần chuyển đổi trước khi nhập.

| # | Episode | Loại | Mã | Bằng chứng |
| --- | --- | --- | --- | --- |
| 1 | 01-id-L1106-55 | id | **SNS** | trung vị 1448 điểm ở f55 (d=6.81 m), nhưng ngay trước đó suốt 15 frame f40–54 toàn bộ cung góc LiDAR phía sau xe (60°–120°) mất điểm hoàn toàn (tổng điểm cung rơi từ 290–366 xuống 0–7, 3–6 hộp nhãn cùng cung cùng về 0 điểm gồm L1106); cả v1 (P20007→P20312) và v2 (P20122→P20311) đều mất dấu rồi cấp ID mới ở f55 → SNS do mất điểm cảm biến theo cung góc, không phải lỗi riêng v2 |
| 2 | 01-id-P20007-26 | id | **MDL** | 62 điểm LiDAR ở f26 (d=41.02 m, score=0.961, IoU=0.937, seq01 không có khoảng đứt); P20007 đang khớp L1106 ở f0–25 (71–106 điểm) bỗng nhảy ~6 m sang xe làn cạnh L1228 ở f26–28, đồng thời P20122 nhảy ngược L1228→L1106; v1 không hoán đổi (giữ P20007 trên L1106 và P20121 trên L1228) → MDL do lỗi gán track của tracker v2 |
| 3 | 01-id-L1106-26 | id | **MDL** | 89 điểm LiDAR ở f26 (d=35.77 m, IoU=0.81, lab_size_jump=0.82 m², lab_yaw_jump=3.3°, không khoảng đứt); cùng sự kiện hoán đổi ID với 01-id-P20007-26: v2 đổi P20007→P20122 trên L1106 trong khi v1 giữ nguyên P20007 suốt f0–30 → MDL do tracker v2 |
| 4 | 01-cls-L1355-40 | cls | **MDL** | trung vị 25 điểm LiDAR (min 13) trên 19/20 frame f40–59 (d=36.91 m, speed=0.03 m/s, IoU=0.798); kích thước nhãn ổn định 4.53×1.76×1.61 m đúng chuẩn xe con class 1 (trung vị toàn tập class 1 là 4.42×1.80×1.55 m vs class 2 là 5.99×2.36×2.43 m); v1 dự đoán đúng class 1 cả 19/19 frame, riêng v2 gán nhầm class 2 (score=0.634) → MDL do bộ phân lớp v2 |
| 5 | 01-yaw-L1401-55 | yaw | **MDL** | trung vị 19 điểm LiDAR trên 3 frame lỗi f55, 56, 58 (d=40.87 m, speed=1.95 m/s, IoU=0.705, class 4); hướng nhãn ổn định quanh 4.48–4.76 rad (~−1.55 rad) suốt f48–59 và v1 dự đoán đúng −1.55/−1.49/−1.85 rad (0 lỗi yaw), riêng v2 lật hướng ~180° sang +1.60/+1.65/+1.29 rad rồi bật lại −1.81 rad ở f59 → MDL do v2 ước lượng sai hướng |
| 6 | 01-size-L1101-0 | size | **MDL** | trung vị 344 điểm LiDAR (215–633 điểm) trên 6 frame f0–5 (d=35.98 m, class 3, IoU=0.576); nhãn l×w×h=12.69×3.21×3.10 m khớp độ trải điểm LiDAR BEV thực đo trong hộp (11.90–12.50 m dài × 2.66–3.82 m rộng ở f0–4) và v1 dự đoán đúng l=11.96–13.28 m, riêng v2 thu ngắn hệ thống còn 7.42–8.24 m (trung bình 7.82 m, lệch 1.62×) → MDL do v2 ước lượng sai kích thước xe dài |
| 7 | 01-miss-L1414-50 | miss | **LBL** | 0 điểm LiDAR suốt cả 5 frame f50–54 (d=21.34 m, lwh=4.31×1.87×1.57 m đông cứng tuyệt đối std=0.0, speed=0.0004 m/s, lab_size_jump=0.0, lab_yaw_jump=0.0); không phải mất điểm cảm biến vì cùng cung góc 150°–210° vẫn có 567–619 điểm LiDAR và các xe lân cận L1347/L1369/L1389/L1393 có 22–492 điểm, còn bán kính 3 m quanh L1414 có 0 điểm suốt f48–56; cả v1 và v2 đều miss 5/5 frame → LBL do hộp nhãn ảo không có vật thể thực |

## Phản biện chéo của Phong (sequence_03 của An — 6 episode)

> Đạt tối thiểu ≥ 5 episode phản biện chéo; Phong sẽ phản biện tiếp phần của Việt Anh (`sequence_02 + sequence_04`) ngay khi Việt Anh nộp bài.

| # | Episode | An gán | Phong phản biện | Kết luận & bằng chứng số |
| --- | --- | --- | --- | --- |
| 1 | 03-miss-L1297-23 | SNS | **Đề xuất sửa → PRC** | Toàn đoạn `f22–30` ngay sau khoảng đứt `f21` của `sequence_03` bị lệch +1 frame giữa nhãn và dữ liệu (`match(f)` chỉ 0–2 hộp/frame trong khi `match(f+1)` đạt 5–31 hộp/frame, 100% nhãn khớp `f+1`); ở `f28–30`, `L1297` cách 9,4–21,8 m có 1612/4717/240 điểm LiDAR nhưng lệch ~13,9 m so với xe buýt thực (đúng 1 frame ở tốc độ ~14 m/s) và khớp ngay với `d=0,1 m` khi hết lệch ở `f31`. |
| 2 | 03-fp-P20131-27 | SNS | **Đề xuất sửa → PRC** | `P20131` ở `f27–29` có 128/118/110 điểm LiDAR (không thưa), nguyên nhân IoU với `L1262` tụt xuống 0,26/0,20/0,29 (< 0,3) là do cùng lỗi lệch +1 frame ở `f22–30` (tâm lệch 1,6–1,7 m) rồi bật lại IoU 0,84–0,89 (`d=0,2 m`) ngay từ `f31`. |
| 3 | 03-id-L1111-5 | PRC | **Đồng ý (PRC)** | v1 và v2 đổi ID giống hệt (`P20009→P20034`) đúng tại khoảng đứt `f5`. |
| 4 | 03-id-L1261-49 | SNS | **Đồng ý (SNS)** | Cung góc −102° ±35° ở `f49` có 13/13 hộp nhãn đều 0 điểm LiDAR; v1 và v2 cùng miss `f44–48`, `f50` và đổi ID ở `f49`. |
| 5 | 03-size-L1363-50 | MDL | **Đồng ý (MDL)** | Nhãn ổn định 11,7–12,7 m (~12,4 m), v1 đo đúng 12,0–12,7 m, riêng v2 đo ngắn 7,65 m suốt 9 frame. |
| 6 | 03-miss-L1166-18 | MDL | **Đồng ý (MDL)** | 37–111 điểm LiDAR ở `f18–20` (class 5), v1 khớp 3/3 frame còn riêng v2 bỏ sót. |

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
