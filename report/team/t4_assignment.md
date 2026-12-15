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

## DUY_ANH — sequence_05 (10)

> Lưu ý: Kiểm tra thực tế cho thấy 10 episode mẫu của `sequence_05` không phải toàn bộ class 5 mà gồm class 1 (4), class 2 (2), class 3 (2) và class 4 (2). Tệp riêng đã xuất theo định dạng mảng tại `ket-qua/triage_duyanh_seq05.json` và bản hợp nhất P2 hiện có **31/40** episode (An `seq03` + Phong `seq01` + Duy Anh `seq05`, đã chốt đồng thuận phản biện chéo chuyển `03-miss-L1297-23` và `03-fp-P20131-27` sang `PRC` sau khi P2 kiểm chứng `match(f)=0–2` vs `match(f+1)=5–30`, 100% nhãn `f24–30` khớp `f+1`) tại `ket-qua/triage.json` → **đã chốt 40/40** sau khi Việt Anh nộp 9 episode `sequence_02 + sequence_04`.

| # | Episode | Loại | Mã | Bằng chứng |
| --- | --- | --- | --- | --- |
| 1 | 05-yaw-L1227-11 | yaw | **MDL** | trung vị 104 điểm LiDAR trong hộp (98–193 điểm) trên 5 frame `f11–15` (d=14,7–24,4 m, IoU=0,75–0,89, score=0,961, class 4, không gần khoảng đứt, tốc độ 4,25 m/s); hướng nhãn `yaw=4,60–4,75 rad` khớp hướng vận tốc thực `vyaw` lệch chỉ 0,8°–6,6° (`lab_yaw_jump=173,0°` chỉ xảy ra ở `f17` ngoài episode) và v1 dự đoán đúng hướng cả 5/5 frame (lệch −1,2° đến +0,4°), riêng v2 lật hướng ~180° (178,8°–179,9°) suốt `f11–15` rồi bật lại đúng ở `f16` → MDL |
| 2 | 05-size-L1350-24 | size | **MDL** | trung vị 97 điểm LiDAR (83 và 111 điểm) trên 2 frame `f24–25` (d=65,2–69,5 m, class 3, score=0,88–0,97, IoU=0,60); dù gần khoảng đứt `f26` và nhãn dài 8,72→12,00 m (TB 10,36×2,99×3,66 m), v1 vẫn khớp chuẩn 2/2 frame (`l=8,71/11,94 m`, IoU=0,97/0,95, 0 lỗi size), riêng v2 co ngắn chiều dài có hệ thống đúng 1,62× ở cả 2 frame (`l=5,40/7,40 m`, TB 6,40 m) → MDL |
| 3 | 05-id-P20081-16 | id | **MDL** | 122 điểm LiDAR ở `f16` (`L1142` 129 điểm, `L1186` 100 điểm, d=32,58 m, score=0,99, IoU=0,788, class 1, không gần khoảng đứt); tracker v2 hoán đổi ID song phương giữa 2 xe con chạy song song tại `f16`: `P20081` rời `L1186` (`f07–15`) nhảy ngang ~4,2 m sang `L1142` (`f16–19`), đồng thời `P20038` rời `L1142` (`f03–15`) nhảy ngược sang `L1186` (`f16–19`); v1 không hoán đổi (giữ `P20081` trên `L1186` và `P20038` trên `L1142` suốt `f07–19`) → MDL |
| 4 | 05-yaw-L1184-6 | yaw | **MDL** | trung vị 11,5 điểm LiDAR (7, 10, 13, 22 điểm) trên 4 frame `f6–9` (d=51,0–75,5 m, IoU=0,64–0,86, score=0,577, class 4, không gần khoảng đứt, vật tĩnh tốc độ 0,07 m/s); nhãn ổn định suốt 8 frame `f06–13` (`yaw=1,41–1,63 rad`, `lab_yaw_jump=10,0°`, `lab_size_jump=0,32 m²`) và v1 dự đoán đúng hướng cả 4/4 frame `f06–09` (lệch −0,3° đến +1,7°), riêng v2 lật hướng ~180° (178,3°–179,9°) rồi quay lại đúng hướng ở `f11–13` → MDL |
| 5 | 05-size-L1325-22 | size | **MDL** | trung vị 181 điểm LiDAR (95, 164, 198, 219 điểm) trên 4 frame `f22–25` (d=45,0–69,5 m, class 3, score=0,88–0,99, IoU=0,56–0,62); nhãn xe lớn class 3 (`l=9,84–11,48 m`, TB 10,47×2,87×3,49 m) được v1 dự đoán khớp cả 4/4 frame (`l=10,18–11,43 m`, IoU=0,86–0,96, 0 lỗi size), còn riêng v2 thu ngắn hệ thống còn 6,31–7,09 m (TB 6,60 m, ngắn hơn 1,59×); dù gần gap `f20`/`f26`, v1 không lỗi nên không phải PRC → MDL |
| 6 | 05-id-P20327-33 | id | **LBL** | trung vị 38 điểm LiDAR (`L1447` và `L1459` đều 62 điểm ở `f33`, d=56,5–62,7 m, IoU=0,71–0,83); tại `f33` tồn tại **2 hộp nhãn trùng lặp chồng khít** trên cùng 1 xe tại `(−4,82; −62,61)`: `L1447` (`cls=2`, 4,60×2,27×2,28 m) và `L1459` (`cls=1`, 4,59×2,27×2,30 m, chỉ tồn tại đúng 1 frame `f33`) với BEV IoU=0,9953; cả v1 (`P20329`) và v2 (`P20327`) đều chuyển khớp giống hệt nhau `L1447 (f31) → L1459 (f33) → L1447 (f34–35)`, đồng thời `L1447` tự đổi `cls 2→1` ở `f35` → LBL |
| 7 | 05-id-L1370-27 | id | **MDL** | 573 điểm LiDAR ở `f27` (314 điểm ở `f26`, 77 điểm ở `f28`, d=28,91 m, class 2, score=0,99, IoU=0,893); dù `near_gap=true` do gap `f26`, bước `f26→f27` có `dt=1000 ms` bình thường và v1 giữ nguyên ID ổn định suốt 3 frame (`P20283` trên `L1370`, `P20266` trên `L1368`, 0 IDSW); riêng tracker v2 hoán đổi ID song phương giữa 2 xe tải gần nhau (~3,5 m) tại `f27`: `P20280` rời `L1370→L1368` và `P20265` nhảy `L1368→L1370` → MDL |
| 8 | 05-id-L1471-39 | id | **LBL** | trung vị 446 điểm LiDAR ở `f39–40` (387 và 505 điểm, d=23,1–25,4 m, IoU=0,71–0,94, không gần khoảng đứt); track nhãn `L1471` bị **ghép nhầm 2 xe khác nhau và trùng lặp hộp nhãn**: ở `f36–38` `L1471` là xe con thấp (`x≈−5,4 m`, `h=1,39–1,42 m`, sang `f39–40` bị đổi thành `L1489`), đến `f39` `L1471` nhảy làn `+2,63 m` và lùi `y −8,42 m` (`step=18,47 m`, chiều cao nhảy `+0,91 m` lên 2,33 m) sang xe van `L1472` ở làn cạnh, đồng thời chồng khít với hộp nhãn trùng lặp `L1490` ở `f39–40` (tâm cách 0,092 m và 0,030 m, BEV IoU=0,9429 và 0,9696); cả v1 (`P20360→P20371→P20360`) và v2 (`P20358→P20369→P20358`) đổi ID y hệt nhau → LBL |
| 9 | 05-miss-L1516-45 | miss | **SNS** | 0 điểm LiDAR suốt 3/3 frame `f45–47` (d=28,4–51,4 m, class 1, không gần khoảng đứt, xe đỗ tốc độ 0,06–0,22 m/s); trước đó ở `f41–44` xe có 46→83→150→183 điểm LiDAR và cả v1 lẫn v2 đều bắt tốt (IoU=0,59–0,88), nhưng khi xe đi vào cung góc sau-trái 90°–180° (`az=166°→138°→123°`) toàn bộ cung góc này mất điểm LiDAR (cung 90°–150° có 0 điểm BEV, 15/15 hộp nhãn trong cung 90°–180° ở `f45–46` và 7/8 hộp ở `f47` cùng về 0 điểm); cả v1 và v2 đều miss 3/3 frame → SNS |
| 10 | 05-miss-L1500-41 | miss | **MDL** | trung vị 104 điểm LiDAR trên 3 frame lỗi `f41`, `f42`, `f44` (125 điểm ở `f41` d=45,9 m, 141 điểm ở `f42` d=41,0 m, 0 điểm ở `f44` d=51,9 m; class 1, tốc độ 8,18 m/s, cách gap `f36` 5 frame); nhãn ổn định (4,11–4,70×1,75–1,94 m, yaw khớp hướng vận tốc trong 1,2°–2,8°, không bị vật lớn che khuất); cả v1 và v2 bắt tốt ở `f40` (chỉ 59 điểm, IoU=0,80) và bật lại ở `f43` (83 điểm, IoU=0,71) nhưng bỏ sót nhấp nháy ở 2/3 frame cốt lõi `f41–42` dù có tới 125–141 điểm LiDAR (riêng frame cuối `f44` về 0 điểm khi vào cung góc mù `az=171,6°` mang yếu tố phụ SNS) → MDL |

## Phản biện chéo của Duy Anh (sequence_01 của Phong — 7/7 episode)

> Vượt mức tối thiểu ≥ 5 episode phản biện chéo (theo vòng `DUY_ANH → PHONG`); đồng thời P2 đã kiểm chứng độc lập đề xuất phản biện của Phong trên `sequence_03` (`f22–30` lệch +1 frame: `match(f)=0–2` vs `match(f+1)=5–30`, 100% nhãn `f24–30` khớp `f+1`) và chốt cập nhật 2 mục đó sang `PRC` trong `ket-qua/triage.json`.

| # | Episode | Phong gán | Duy Anh phản biện | Kết luận & bằng chứng kiểm chứng |
| --- | --- | --- | --- | --- |
| 1 | 01-id-L1106-55 | SNS | **Đồng ý (SNS)** | Kiểm chứng `L1106` rơi từ 74 điểm (`f39`) về 0 điểm suốt 15 frame liên tiếp `f40–54` trong khi tổng điểm BEV cung ±30° quanh xe rơi từ 292–477 xuống còn 3–26 điểm rồi bật lại 432 điểm ở `f55` (1448 điểm trong hộp, d=6,8 m); cả v1 (`P20007→P20312`) và v2 (`P20122→P20311`) đều miss `f40–54` và cấp ID mới ở `f55`. |
| 2 | 01-id-P20007-26 | MDL | **Đồng ý (MDL)** | `sequence_01` có 0 khoảng đứt (`dt=999–1002 ms`); `P20007` bám `L1106` suốt 26 frame `f00–25` rồi nhảy ngang ~6,2 m sang `L1228` ở `f26–28` (62 điểm, IoU=0,94), đồng thời `P20122` nhảy ngược `L1228→L1106`; v1 giữ nguyên `P20007` trên `L1106` và `P20121` trên `L1228` (0 IDSW). |
| 3 | 01-id-L1106-26 | MDL | **Đồng ý (MDL)** | Tại `f26`, `L1106` có 89 điểm LiDAR (d=35,8 m, IoU=0,81, `lab_size_jump=0,82`, `lab_yaw_jump=3,3°`); cùng sự kiện hoán đổi ID của tracker v2 (`P20007→P20122`) với `01-id-P20007-26`, trong khi v1 giữ nguyên `P20007` đến hết `f39`. |
| 4 | 01-cls-L1355-40 | MDL | **Đồng ý (MDL)** | Xe con đỗ tĩnh (`speed=0,03 m/s`, `lwh=4,53×1,76×1,61 m`, 13–26 điểm LiDAR, trung vị 25); v1 phân lớp đúng class 1 cả 19/19 frame khớp `f40–59`, riêng v2 dự đoán sai class 2 suốt 19/19 frame. |
| 5 | 01-yaw-L1401-55 | MDL | **Đồng ý (MDL)** | Class 4 có 16–27 điểm LiDAR ở 3 frame lỗi `f55`, `f56`, `f58` (d=39,7–41,8 m), nhãn ổn định `yaw=4,48–4,74 rad` (~−1,55 rad); v1 dự đoán đúng (`dyaw=−2,7°..+4,1°`), riêng v2 lật ~180° (`dyaw=175,9°–177,3°`) rồi bật lại `−1,81 rad` ở `f59`. |
| 6 | 01-size-L1101-0 | MDL | **Đồng ý (MDL)** | Xe lớn class 3 có 215–633 điểm LiDAR (trung vị 344) ở `f0–5`; độ trải điểm BEV thực đo đạt 10,71–12,40 m dài ở `f0–4` khớp nhãn 12,30–13,20 m và khớp v1 (11,96–13,28 m, IoU=0,81–0,95), riêng v2 thu ngắn hệ thống còn 7,42–8,23 m (1,62× ngắn hơn, IoU=0,56–0,61). |
| 7 | 01-miss-L1414-50 | LBL | **Đồng ý (LBL)** | 0 điểm LiDAR suốt 5/5 frame `f50–54`, tọa độ `(−21,34; −0,11)` và kích thước `4,31×1,87×1,57 m` đông cứng hoàn toàn (`step ≤ 0,001 m`, `lab_size_jump=0,0`, `lab_yaw_jump=0,0`), trong khi cùng cung góc ±30° vẫn có 569–621 điểm BEV → hộp nhãn ảo không có vật thể thực. |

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

> Đạt tối thiểu ≥ 5 episode phản biện chéo; Phong sẽ phản biện tiếp phần của Việt Anh (`sequence_02 + sequence_04`) — bài đã nộp tại `ket-qua/triage_vietanh_seq02_04.json`.

| # | Episode | An gán | Phong phản biện | Kết luận & bằng chứng số |
| --- | --- | --- | --- | --- |
| 1 | 03-miss-L1297-23 | SNS | **Đề xuất sửa → PRC** | Toàn đoạn `f22–30` ngay sau khoảng đứt `f21` của `sequence_03` bị lệch +1 frame giữa nhãn và dữ liệu (`match(f)` chỉ 0–2 hộp/frame trong khi `match(f+1)` đạt 5–31 hộp/frame, 100% nhãn khớp `f+1`); ở `f28–30`, `L1297` cách 9,4–21,8 m có 1612/4717/240 điểm LiDAR nhưng lệch ~13,9 m so với xe buýt thực (đúng 1 frame ở tốc độ ~14 m/s) và khớp ngay với `d=0,1 m` khi hết lệch ở `f31`. |
| 2 | 03-fp-P20131-27 | SNS | **Đề xuất sửa → PRC** | `P20131` ở `f27–29` có 128/118/110 điểm LiDAR (không thưa), nguyên nhân IoU với `L1262` tụt xuống 0,26/0,20/0,29 (< 0,3) là do cùng lỗi lệch +1 frame ở `f22–30` (tâm lệch 1,6–1,7 m) rồi bật lại IoU 0,84–0,89 (`d=0,2 m`) ngay từ `f31`. |
| 3 | 03-id-L1111-5 | PRC | **Đồng ý (PRC)** | v1 và v2 đổi ID giống hệt (`P20009→P20034`) đúng tại khoảng đứt `f5`. |
| 4 | 03-id-L1261-49 | SNS | **Đồng ý (SNS)** | Cung góc −102° ±35° ở `f49` có 13/13 hộp nhãn đều 0 điểm LiDAR; v1 và v2 cùng miss `f44–48`, `f50` và đổi ID ở `f49`. |
| 5 | 03-size-L1363-50 | MDL | **Đồng ý (MDL)** | Nhãn ổn định 11,7–12,7 m (~12,4 m), v1 đo đúng 12,0–12,7 m, riêng v2 đo ngắn 7,65 m suốt 9 frame. |
| 6 | 03-miss-L1166-18 | MDL | **Đồng ý (MDL)** | 37–111 điểm LiDAR ở `f18–20` (class 5), v1 khớp 3/3 frame còn riêng v2 bỏ sót. |

## VIET_ANH — sequence_02 + sequence_04 (9)

> Tệp riêng: `ket-qua/triage_vietanh_seq02_04.json` (định dạng mảng, `root_cause`). Đã hợp nhất vào `ket-qua/triage.json` theo đúng thứ tự `sample40.json` → **40/40 episode, 40/40 có số** (MDL 24 · SNS 7 · PRC 6 · LBL 3). Khoảng đứt kiểm từ `ego.json`: seq02 tại f28, f49, f52; seq04 tại f4, f7 — không episode nào của seq02/04 rơi vào lỗi dồn quanh khoảng đứt (chỉ `04-miss-L1130-1` có f3 kề gap f4 và v1 cũng trượt đúng f3 đó).

| # | Episode | Loại | Mã | Bằng chứng |
| --- | --- | --- | --- | --- |
| 1 | 02-id-P20021-6 | id | **MDL** | 37 điểm LiDAR trong hộp ở f6 (d=35,25 m, IoU=0,68, score=0,74, class 4, không gần khoảng đứt — gap seq02 ở f28/f49/f52); 2 vật class 4 đi cạnh nhau L1120 và L1139 (cách ~4,6 m, 27–50 điểm ở f5–6) — tracker v2 hoán đổi ID song phương đúng f6: P20021 rời L1120 (f1–5) nhảy sang L1139 (f6–11), P20042 rời L1139 (f4–5) sang L1120 (f6–12); v1 giữ nguyên P20021 trên L1120 và P20042 trên L1139 suốt f1–12 với hộp dự đoán trùng khít v2 (cùng IoU 0,68–0,95) → MDL do bộ liên kết track của v2, không phải nhãn hay cảm biến |
| 2 | 02-size-L1133-3 | size | **MDL** | trung vị 460,5 điểm LiDAR (80–4871 điểm) trên 10 frame f3–12 (d=14,1–69,4 m, class 3, score=0,88–0,99, không gần khoảng đứt); nhãn ổn định l=10,24–11,07 m (TB 10,75×2,86×3,25 m, lab_yaw_jump=3,6°); v1 khớp 10/10 frame với l=10,51–11,29 m (IoU=0,85–0,94, 0 lỗi size) còn riêng v2 thu ngắn hệ thống còn l=6,52–7,00 m (TB 6,72 m, ngắn 1,60×, IoU=0,55–0,62) ở cả 10/10 frame, kể cả f7–8 có 4765–4871 điểm ở 14 m → MDL do v2 ước lượng sai chiều dài xe lớn class 3 |
| 3 | 02-yaw-L1142-6 | yaw | **MDL** | 37 điểm LiDAR trong hộp ở f6 (d=30,85 m, IoU=0,80, score=0,81, class 4, vật gần như đứng yên 0,28 m/s, không gần khoảng đứt); nhãn yaw ổn định 3,10–3,33 rad suốt 4 frame f4–7 (lab_yaw_jump=8,7°, kích thước 2,30×0,69–0,83 m); cùng hộp dự đoán (cùng vị trí, l=2,38, w=0,79), v1 lệch yaw chỉ −3° còn riêng v2 lật 177° → MDL do v2 lật hướng; giả thuyết còn lại LBL (vật tĩnh không có hướng vận tốc để kiểm) bị loại vì v1 đồng ý với nhãn |
| 4 | 02-id-L1298-37 | id | **MDL** | 443 điểm LiDAR ở f37 (d=8,27 m, IoU=0,84, score=0,91, class 4, không gần khoảng đứt); trước đó v2 bỏ sót L1298 ở f35–36 dù có 112 và 224 điểm ở d=15–21 m (v1 khớp cả 2 frame, IoU=0,78), rồi cấp ID mới P20195 từ f37 (trước đó P20182 ở f32–34); v1 giữ một ID P20191 suốt f32–40 (0 IDSW) → MDL do v2 mất bám track trên vật gần, nhiều điểm |
| 5 | 04-id-P20108-16 | id | **MDL** | 81 điểm LiDAR ở f16 (d=37,79 m, IoU=0,66, score=0,94, class 1, cách khoảng đứt f7 tới 9 frame); 2 xe con L1190 (92 điểm) và L1226 (66 điểm) cách nhau ~5,9 m ở f16 — tracker v2 hoán đổi ID song phương: P20108 rời L1226 (f14–15) sang L1190 (f16–22), P20072 rời L1190 (f9–15) sang L1226 (f16–20); v1 giữ nguyên P20082 trên L1190 và P20118 trên L1226 suốt f9–22 với cùng hộp dự đoán → MDL do bộ liên kết track của v2 |
| 6 | 04-miss-L1130-1 | miss | **MDL** | trung vị 83 điểm LiDAR (136, 83, 19 điểm) trên 3 frame f1–3 (d=15,4–25,8 m, class 5 — hộp 0,8×0,8×1,7 m, nhãn ổn định lab_size_jump=0,24, lab_yaw_jump=7,0°); frame 1 đầu sequence không phải khoảng đứt (dt f0→f1=1000 ms, ego T có), gap gần nhất ở f4 chỉ kề f3; v1 khớp f1–2 (IoU=0,85, score=0,89–0,95) và chỉ trượt f3 (19 điểm, kề gap), còn riêng v2 bỏ sót cả 3/3 frame — khớp lát T3 class 5 (recall 84,5%→44,3%) → MDL vì v2 bỏ sót class 5 dù đủ điểm; f3 có thể thêm yếu tố PRC/SNS phụ |
| 7 | 04-miss-L1337-29 | miss | **MDL** | trung vị 15 điểm LiDAR (15, 14, 29 điểm) trên 3 frame f29–31 (d=42,5–44,5 m, class 1, không gần khoảng đứt, nhãn ổn định 4,41–4,51×1,66–1,78 m); v1 khớp cả 3/3 frame (IoU=0,67–0,84, score=0,58–0,67) với cùng mật độ điểm như f26–28 (20–30 điểm) mà v2 vẫn khớp, còn riêng v2 bỏ sót f29–31 rồi cấp ID mới P20221 từ f32 (trước là P20206) → MDL do v2 bỏ sót/đứt track xe con ở tầm trung; giả thuyết SNS bị loại vì v1 bắt được với cùng số điểm |
| 8 | 04-miss-L1370-42 | miss | **SNS** | trung vị 24 điểm LiDAR (17–31 điểm) ở 4 frame lỗi f42/45/47/49 (d=64,4–69,7 m, class 1, không gần khoảng đứt); kiểu nhấp nháy xen kẽ trên vật xa: cả v1 và v2 bỏ sót đúng y hệt 4 frame này (không có dự đoán nào trong bán kính 3 m, gần nhất 3,2–14,1 m) và khớp y hệt ở các frame xen kẽ f40/41/43/44/46/48/50 với score thấp 0,58–0,78 sát ngưỡng → lỗi không riêng v2, do dữ liệu thưa ở tầm ~68 m → SNS; giả thuyết còn lại MDL chung cho cả hai bản (lát class 1, 60–75 m, 10–35 điểm có recall 345/376 ở cả v1 lẫn v2) — phép đo phân biệt: đếm điểm LiDAR thô (không lấy mẫu) trong hộp ở frame trượt so với frame khớp |
| 9 | 04-miss-L1288-21 | miss | **SNS** | 0 điểm LiDAR trong hộp ở cả 3/3 frame f21–23 (d=30,8–75,6 m, class 1, tốc độ 11,4 m/s, không gần khoảng đứt; bán kính 3 m quanh tâm hộp có 0 điểm BEV); L1288 nằm trọn trong cung phương vị 66°–81°, mà cung 10°–110° của seq04 có 0/3000 điểm BEV suốt f17–24 (cung đối diện −110°..−10° vẫn có 813–1055 điểm) rồi hồi lại 356–773 điểm từ f25; ở f21 cả 21/21 hộp nhãn trong cung này đều 0 điểm (kể cả L1226 chỉ cách 9,9 m); v1 và v2 cùng bỏ sót 3/3 → SNS do mất điểm cảm biến theo cung góc |

## Phản biện chéo của Việt Anh (sequence_03 của An — 8 episode)

> Theo vòng `VIET_ANH → AN`. Phong đã phản biện 6 episode seq03, Việt Anh phản biện **8 episode còn lại** để seq03 được phủ 14/14. Kiểm độc lập bằng evalkit + `bev_points.json`.

| # | Episode | An gán (bản hợp nhất) | Việt Anh phản biện | Kết luận & bằng chứng kiểm chứng |
| --- | --- | --- | --- | --- |
| 1 | 03-id-L1353-47 | MDL | **Đồng ý (MDL)** | 2 xe con đỗ tĩnh L1353 (17–24 điểm, d=35,6 m) và L1346 (32–41 điểm, d=32,1 m), tâm cách ~6,7 m; v2 hoán đổi P20230↔P20227 đúng f47 rồi giữ nguyên đến f52, v1 giữ P20233 trên L1353 và P20230 trên L1346 suốt f43–52 với IoU trùng khít v2 (0,64–0,93); seq03 gap chỉ ở f5, f21. |
| 2 | 03-id-P20227-47 | MDL | **Đồng ý (MDL)** | Cùng sự kiện hoán đổi với #1: P20227 khớp L1346 f43–46 (IoU 0,82–0,93) rồi sang L1353 f47–52 (IoU 0,64–0,89); v1 không đổi. |
| 3 | 03-miss-L1194-18 | MDL | **Đồng ý (MDL)** | Class 5 có 59/17/92 điểm ở f18–20 (d=17,2–21,7 m); v1 khớp 3/3 frame (P20099, IoU 0,74–0,92), riêng v2 trượt 3/3. Dù f20 kề gap f21, v1 vẫn khớp nên không phải PRC. |
| 4 | 03-miss-L1259-48 | SNS | **Đồng ý (SNS)** — bổ sung bằng chứng cung góc | L1259 có 206→740→2587→1010 điểm ở f44–47 rồi 0 điểm ở f48–50 (d=13,9–24,2 m), hồi lại 148 điểm ở f51; cung phương vị −115°..−65° chứa hộp có **0 điểm BEV suốt f38–50** (161–182 điểm ở f36–37, 309 điểm ở f51), cung đối diện vẫn 280–379 điểm → mất điểm theo cung; v1 và v2 cùng trượt 3/3. |
| 5 | 03-miss-L1329-38 | SNS | **Đồng ý (SNS)** | Cùng cung mất điểm với #4: L1329 có 25–33 điểm ở f36–37 rồi 0 điểm suốt f38–50 dù chỉ cách 22–49 m, hồi lại 78 điểm ở f51 và cả v1, v2 khớp lại (IoU 0,91); hai bản trượt giống hệt nhau. |
| 6 | 03-fp-P20125-22 | PRC | **Đồng ý (PRC)** | Kiểm chiều lệch: ở f22–30 nhãn frame f khớp dự đoán frame f+1 ở 100% hộp (f22: 30/35, f24: 16/16, f30: 11/11) còn khớp cùng frame chỉ 0–2; P20125 (279–526 điểm, score 0,96–0,99) ở f23–26 khớp L1266 của frame f−1 với IoU 0,80–0,94 → fp do nhãn trễ 1 frame, không phải nhãn thiếu. |
| 7 | 03-fp-P20160-22 | PRC | **Đồng ý (PRC)** | P20160 (class 4, 21–69 điểm) ở f23–24 khớp L1277 của frame f−1 với IoU 0,70–0,71, cùng đoạn lệch +1 frame f22–30; v1 có cùng hành vi (lab(f)~pred(f+1) 31/35 ở f22). |
| 8 | 03-miss-L1250-21 | PRC | **Đồng ý (PRC)**, ghi thêm thành phần MDL ở f21 | Ở f22–24 hộp nhãn L1250 khớp dự đoán frame f+1 với IoU 0,72/0,79/0,43 (cùng frame IoU=0) ở cả v1 và v2 → PRC chiếm 3/4 frame. Riêng f21 (trước đoạn lệch, 92 điểm, d=18,9 m, class 5) v1 khớp IoU 0,80 còn v2 trượt → thành phần MDL class 5; giữ PRC vì là nguyên nhân của đa số frame. Bằng chứng gốc của An ("teleport +21 m/frame") thực chất là nhãn trễ 1 frame. |

## Phân bổ loại lỗi trong mẫu

cls 1 · fp 3 · id 14 · miss 13 · size 5 · yaw 4.

## Manh mối từ T3 (đọc `ket-qua/slices.md` trước khi gán)

- **sequence_05 = class 5 suy giảm mạnh** (84,5% → 44,3%): nghiêng MDL (mô hình bỏ class) nhưng phải kiểm từng episode: nhãn có nhảy class giữa frame không → LBL; hộp có đủ điểm LiDAR không → thưa thì SNS.
- **< 8 điểm LiDAR recall ~8% cả hai bản**: episode có `điểm` (median) thấp → SNS hoặc LBL (nhãn rỗng), không phải MDL.
- **Gần khoảng đứt recall cao hơn mặt bằng** → PRC cần bằng chứng mạnh mới gán (sát khoảng đứt mới tính); sequence 02–04 có khoảng đứt dữ liệu — Việt Anh kiểm kỹ các miss có dồn quanh đó không.
- fp cụm trên một vật có thật → LBL (nhãn thiếu); miss nơi điểm mỏng dần → SNS; miss nhấp nháy / đổi ID chỗ bị che → MDL.

## Mẫu format bằng chứng (copy vào ô Evidence)

`trung vị X điểm LiDAR trong hộp ở N frame, cách ego Y m, [sát/giữa] khoảng đứt, [các số đo khác] → MÃ vì [lý do]`
