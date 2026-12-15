# Báo cáo gửi đội mô hình — Nhóm <tên>

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

…

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = … (TP / số hộp nhãn), v2 = … (TP / số hộp nhãn). Chênh lệch = … điểm phần trăm.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | | |
| LBL | | |
| SNS | | |
| PRC | | |

Nếu ước lượng phần chênh lệch recall theo nguyên nhân, ghi cách so cùng hộp và frame giữa hai bản, cách xử lý mẫu ưu tiên loại lỗi và giả định còn lại. Ghi “chưa đủ chứng cứ để quy phần chênh lệch” khi dữ liệu chỉ hỗ trợ mô tả mẫu v2.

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
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Recall có trọng số theo class

Ghi trọng số dương của từng class nhãn và lý do chọn. Dùng cùng bộ trọng số cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | | | |
| v2 | | | |

So với recall thường, mức chênh lệch v1 → v2 thay đổi thế nào? Báo IDSW riêng theo số lần đổi ID.

## Quyết định: Release / Hold / Rework — điều kiện: …

Chi tiết trong `ket-qua/decision.md`.
