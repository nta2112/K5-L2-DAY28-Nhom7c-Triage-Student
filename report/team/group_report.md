# Báo cáo gửi đội mô hình — Nhóm 7c (NHOM7C)

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast. Người giữ: Việt Anh (P4).

## Kết luận ngắn (2 câu)

Suy giảm recall 3,6 điểm của v2 gần như hoàn toàn do mô hình. Trên cùng hộp và cùng frame, v2 trượt 245 hộp mà v1 khớp và không gỡ lại được hộp nào (0 hộp); 210/245 hộp thuộc class 5, và 243/245 hộp có ≥ 8 điểm LiDAR. Nhận định "ổn định hơn ở xe lớn" không đứng vững: episode `size` tăng từ 6 lên 36 (class 3: 0 → 30, v2 co chiều dài khoảng 1,6×) và IDSW tăng từ 49 lên 94. Vì vậy đề xuất **Rework v2, không Release**.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816). Chênh lệch = −3,6 điểm phần trăm (−245 TP trên cùng 6816 hộp nhãn). Số liệu tái lập khớp 100% số công bố (`ket-qua/metrics_repro.md`).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 24 (60%) | 40 |
| LBL | 3 (7,5%) | 40 |
| SNS | 7 (17,5%) | 40 |
| PRC | 6 (15%) | 40 |

Mẫu 40 episode (`ket-qua/triage.json`) do evalkit lấy theo mã nhóm. Mẫu này **ưu tiên loại lỗi cấu trúc** (tối đa 24 episode `id/cls/yaw/size`, ở đây có 24/40) trong khi toàn bộ 1009 episode của v2 chỉ có 191 episode cấu trúc. Vì vậy tỉ lệ ở bảng trên mô tả mẫu, không phải tỉ lệ của tổng thể. Riêng loại `id` (14 episode) được gán vào cả 4 mã: 9 MDL, 2 LBL, 2 SNS, 1 PRC.

**Quy phần chênh lệch recall:** so **cùng hộp nhãn, cùng frame** giữa v1 và v2 (cùng giao thức IoU 0,3, greedy):

- 245 hộp v1 khớp mà v2 trượt, 0 hộp theo chiều ngược lại. Như vậy toàn bộ −245 TP là phần v2 mất thêm, không bị bù trừ.
- 243/245 hộp (99%) có ≥ 8 điểm LiDAR, nên dữ liệu không thưa → không thuộc SNS hay LBL hộp rỗng. Hộp ít điểm (< 8) có recall 8,2% (v1) và 8,0% (v2), gần như bằng nhau ở hai bản.
- 47/245 hộp (19,2%) nằm trong ±2 frame quanh khoảng đứt, xấp xỉ tỉ lệ nền 1274/6816 (18,7%), nên PRC không giải thích phần suy giảm.
- Kết luận: khoảng 99% phần chênh lệch quy cho **MDL**, trong đó class 5 chiếm 210/245 (86%), class 1 chiếm 21 và class 4 chiếm 14. Các episode SNS, LBL, PRC trong mẫu (ví dụ cung LiDAR mất điểm ở seq03 f38–50 và seq04 f17–24, nhãn seq03 lệch +1 frame ở f22–30) làm **cả hai bản** cùng trượt: chúng kéo recall tuyệt đối xuống nhưng không nằm trong khoản −3,6 điểm.
- Giới hạn: phép so chỉ dựa trên hộp đã khớp. Lỗi `id/size/yaw` của v2 không làm giảm recall ở IoU 0,3 nên phải báo riêng (xem bảng Phát hiện). Nhóm chưa kiểm hộp nhãn ảo nằm trong 245 hộp mất, vì điều kiện ≥ 8 điểm đã loại gần hết khả năng này.

## Căn cứ sửa nhãn

`ket-qua/fixes.csv` gồm đúng **30 thao tác** (giới hạn tối đa 30), toàn bộ căn cứ từ điểm LiDAR trong hộp, mật độ điểm BEV xung quanh và động học liên frame theo ego-motion — **không** chỉnh nhãn cho khớp dự đoán v2:

| STT | Thao tác | Phạm vi áp dụng | Tổng hợp bằng chứng LiDAR & động học |
| --- | --- | --- | --- |
| #1–#9 | `delete_label` (9 track, 45 hộp) | `seq01`: L1174 (`f7–11`), L1291 (`f26–30`), L1414 (`f50–54`); `seq04`: L1201 (`f8–12`), L1347 (`f28–32`), L1365 (`f34–38`); `seq05`: L1215 (`f9–13`), L1223 (`f10–14`), L1582 (`f52–56`) | Hộp nhãn ảo: 0 điểm LiDAR ở 44/45 hộp (1 hộp chỉ 1 điểm ngẫu nhiên), đứng im tuyệt đối giữa các frame sau bù ego (`step ≤ 0,001 m`), kích thước đông cứng (`std=0,0`), trong khi các cung LiDAR và xe lân cận vẫn có điểm bình thường. |
| #10–#15 | `set_size` (6 track, 26 hộp) | `seq01`: L1111 (`4.19×1.85×1.60`), L1294 (`4.50×1.80×1.67`); `seq04`: L1348 (`4.26×1.67×1.51`), L1351 (`4.48×1.94×1.54`); `seq05`: L1305 (`4.49×2.02×1.71`), L1420 (`4.17×1.90×1.50`) | Xe con class 1 có kích thước bình thường ở frame đầu (4,17–4,50 m × 1,67–2,02 m × 1,50–1,71 m) nhưng phình đột ngột ~1,35× (lên 5,5–6,36 m dài) ở các frame sau dù độ trải điểm LiDAR BEV thực tế trong hộp chỉ 3,69–4,50 m dài × 1,35–1,84 m rộng. Khôi phục về kích thước frame chuẩn của chính track đó. |
| #16–#18 | `set_class` (3 track, 19 hộp) | `seq01`: L1116 (`→1`), L1196 (`→1`); `seq05`: L1199 (`→1`) | Đang gán nhầm `cls=2` (xe tải/xe lớn, chuẩn trung vị toàn tập 5,99×2,36×2,43 m) trong khi kích thước LiDAR thực của cả 3 track đều thuộc xe con (trung vị 4,19–4,44 m × 1,69–1,80 m × 1,40–1,58 m). |
| #19 | `split` (1 track) | `seq04`: L1330 tại `f28` | Track đang đi xuôi ở `f24–27` (`yaw=1,55–1,57 rad`, `x≈10 m`) bỗng nhảy ngang 13,37 m sang làn khác ở `f28` (`x=−3,69 m`, `vel_res=15,37–21,35 m`) rồi đổi hướng ~180° sang `yaw=4,70–4,74 rad` ở `f29–41`. |
| #20 | `merge` (2 track) | `seq01`: gộp `L1233` (`f20–21`) vào `L1225` (`f18–19`) | Cùng một xe class 1 chạy thẳng tốc độ ~30 m/s (`y: −33,9 → −4,2 → +26,2 → +58,9 m`), cùng làn (`x≈14–16 m`), cùng `yaw≈1,55–1,61 rad` và kích thước tương đồng, bị đứt ID đúng lúc đổi frame `f19→f20`. |
| #21–#30 | `set_yaw` (3 track, 10 hộp) | `seq05`: L1426 (`f32–34 → 4.7163/4.7257/4.7421`); `seq04`: L1378 (`f45–48 → 1.4056/1.4789/1.6201/1.6900`); `seq05`: L1424 (`f31–33 → 4.6718/4.6601/4.6434`) | Xe đang chạy thẳng tốc độ 2,9–14,2 m/s (quỹ đạo nối tiếp các frame cho hướng vận tốc rõ ràng) nhưng nhãn lật hướng đúng 180° (`|yaw − vel_yaw| ≈ 177–179°`), sửa bằng `yaw + π` trên toàn bộ 100% frame lỗi của L1426 (3/3), L1378 (4/4) và 3 frame nhiều điểm LiDAR nhất của L1424 (298–2596 điểm). |

**Khuyến nghị bổ sung ngoài hạn mức 30 thao tác:**
- Sửa nốt các frame lật hướng 180° còn lại chưa đủ chỗ trong 30 dòng: `seq05 L1424` (`f34–35`), `seq01 L1121` (`f0–4`), `seq01 L1244` (`f23–27`).
- Xử lý các lỗi ID nhãn chưa sửa: `seq05 L1423 / L1427` (hoán đổi vị trí tại `f33`), `seq05 L1471` (tách track tại `f39` khi ghép nhầm xe khác kích thước), và các cặp gộp/trùng lặp nhãn ngắn ở `seq01`/`seq05`.
- Sửa quy trình đồng bộ timestamp/frame cho `sequence_03` đoạn `f22–30` ngay sau khoảng đứt `f21` (nhãn đang bị lệch +1 frame so với đám mây điểm LiDAR).

Phần chất lượng nhãn khôi phục sẽ cập nhật sau khi coach chấm `fixes.csv`.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL**: v2 bỏ sót class 5 (vật nhỏ khoảng 0,8×0,8×1,7 m, nhiều khả năng là người đi bộ) | Recall class 5: 84,5% (441/522) → 44,3% (231/522). Ở mức hộp, 210/245 hộp mất thuộc class 5, 208/210 có ≥ 8 điểm và 155/210 cách xe < 30 m. Episode `miss` class 5: 62 (v1) → 129 (v2). Trong mẫu: `03-miss-L1166-18`, `03-miss-L1194-18`, `04-miss-L1130-1` (59–136 điểm, v1 khớp) | Kiểm lại dữ liệu huấn luyện, ngưỡng score và NMS theo class của class 5 ở v2. Thêm cổng chặn: recall class 5 của v2 phải ≥ v1 − 1 điểm trên 522 hộp này | Cao |
| 2 | **MDL**: v2 co chiều dài xe lớn class 3 và lật hướng 180° | Episode `size`: 6 (v1) → 36 (v2), riêng class 3 là 0 → 30. Chiều dài v2 ngắn hơn khoảng 1,6× (ví dụ `02-size-L1133-3`: 6,72 m so với nhãn 10,75 m; v1 đo 10,51–11,29 m ở 10/10 frame). Episode `yaw`: 5 → 13, class 4 là 0 → 7 | Sửa đầu hồi quy kích thước và hướng cho vật dài, có thể do prior anchor hoặc chuẩn hóa log-size thay đổi. Kiểm hồi quy theo lát class 3 và class 4 trước khi phát hành | Cao |
| 3 | **MDL**: tracker v2 hoán đổi ID giữa hai vật đi gần nhau | IDSW: 49 → 94 (+92%); episode `id`: 55 → 124. 9/14 episode `id` trong mẫu là MDL, đều là hoán đổi song phương giữa 2 vật cách nhau 3,5–7 m trong khi v1 giữ nguyên ID với cùng hộp phát hiện (ví dụ `02-id-P20021-6`, `04-id-P20108-16`, `03-id-L1353-47`) | Rà chi phí liên kết và gating của tracker v2. Báo IDSW kèm `--consecutive-idsw` trong thẻ phát hành | Trung bình |
| 4 | **SNS**: mất điểm LiDAR theo cả một cung góc | seq04: cung 10°–110° có 0/3000 điểm BEV suốt f17–24, và 21/21 hộp nhãn trong cung về 0 điểm ở f21. seq03: cung −115°..−65° có 0 điểm suốt f38–50. Cả v1 và v2 cùng trượt (`04-miss-L1288-21`, `03-miss-L1329-38`, `03-miss-L1259-48`) | Báo đội cảm biến. Gắn cờ các frame mất cung để loại khỏi phép đo recall mô hình hoặc báo riêng | Trung bình |
| 5 | **PRC**: nhãn seq03 lệch +1 frame sau khoảng đứt f21 | Ở f22–30, nhãn frame f khớp dự đoán frame f+1 ở 100% số hộp (ví dụ f24: 16/16, f30: 11/11) trong khi khớp cùng frame chỉ 0–2 hộp, giống nhau ở v1 và v2. Có 6/40 episode PRC trong mẫu | Sửa bước đồng bộ timestamp nhãn–LiDAR sau khoảng đứt, rồi chạy lại đánh giá seq03 | Trung bình |

## Recall có trọng số theo class

Trọng số: class 1, 2, 3 (xe con, xe tải, xe lớn) = **1**; class 4 (vật khoảng 2,3×0,8 m, nhiều khả năng là xe hai bánh) = **2**; class 5 (người đi bộ) = **3**. Lý do: người tham gia giao thông dễ tổn thương có mức thiệt hại khi bị bỏ sót cao hơn nhiều, nên một hộp class 5 bị bỏ sót được tính nặng gấp 3 lần một hộp xe. Dùng cùng bộ trọng số cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7672 = 3808 + 202 + 125 + 2·1107 + 3·441 | 9180 = 4597 + 222 + 155 + 2·1320 + 3·522 | **83,6%** (7672/9180) |
| v2 | 6993 = 3787 + 202 + 125 + 2·1093 + 3·231 | 9180 | **76,2%** (6993/9180) |

So với recall thường (83,4% → 79,8%, −3,6 điểm), recall có trọng số giảm **−7,4 điểm**, tức gấp khoảng 2 lần. Phần suy giảm dồn vào class 5 vốn là class quan trọng nhất về an toàn, nên con số gộp thường che mất mức độ nghiêm trọng. **IDSW báo riêng:** v1 = 49, v2 = 94 lần đổi ID (+45), Frag 207 → 225.

## Quyết định: **Rework** v2 — điều kiện: chỉ xét lại phát hành khi recall class 5 ≥ 83,5% (≥ 436/522), episode `size` class 3 ≤ 6, IDSW ≤ 55 trên cùng 5 sequence

Bộ nhãn seq03 (f22–30) và quy trình đồng bộ: Rework. Các frame mất cung LiDAR ở seq03 và seq04: Hold, chờ đội cảm biến xác nhận. Chi tiết trong `ket-qua/decision.md`.
