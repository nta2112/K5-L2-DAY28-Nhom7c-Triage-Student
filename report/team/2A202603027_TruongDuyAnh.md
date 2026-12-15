# Báo cáo cá nhân · Day 28

- MSSV: `2A202603027`
- Họ và tên: Trương Duy Anh
- Mã nhóm và vai trò: `NHOM7C` — P2 Trưởng phân loại (dẫn chặng T4)

## Việc đã thực hiện

- **T1 & chuẩn bị môi trường:** Cập nhật họ tên và MSSV trong [TEAM.md](../../TEAM.md), giải nén gói `student_pack` vào thư mục cục bộ (được bỏ qua bởi `.gitignore`) và kiểm tra [check_setup.py](../../check_setup.py) đạt trạng thái `Sẵn sàng.`.
- **T4 — Phân loại mẫu `sequence_05` (10/10 episode):**
  - Phân tích độc lập từng episode trong 10 episode được phân công ở `sequence_05` trên cả hai phiên bản `v1` và `v2`, đối chiếu số điểm LiDAR trong hộp, mật độ điểm BEV theo cung góc, động học liên frame theo ego-motion và khoảng đứt dữ liệu (`f3, f20, f26, f29, f36`).
  - Kết quả 10 episode `sequence_05`: **7 `MDL`** (2 lỗi lật hướng ~180° class 4 trên `v2`, 2 lỗi co ngắn chiều dài ~1,6× class 3 trên `v2`, 2 lỗi hoán đổi ID song phương của tracker `v2`, 1 lỗi bỏ sót nhấp nháy ở 2/3 frame có 125–141 điểm LiDAR), **2 `LBL`** (trùng lặp hộp nhãn chồng khít `BEV IoU = 0,9953` tại `f33` và ghép nhầm 2 xe kèm trùng lặp hộp `IoU = 0,94–0,97` tại `f39–40`) và **1 `SNS`** (mất điểm LiDAR toàn cung góc `90°–180°` ở `f45–47`).
  - Xuất kết quả đúng định dạng mảng tại [ket-qua/triage_duyanh_seq05.json](../../ket-qua/triage_duyanh_seq05.json) và cập nhật bảng bằng chứng số tại [report/team/t4_assignment.md](t4_assignment.md) (đồng thời đính chính ghi chú cũ: 10 episode mẫu của `sequence_05` gồm class 1, 2, 3, 4 chứ không phải toàn bộ class 5).
- **T4 — Phản biện chéo `sequence_01` của Phong (7/7 episode, vượt mức tối thiểu ≥ 5):**
  - Kiểm chứng độc lập toàn bộ 7/7 episode của Phong trên `sequence_01` (`5 MDL`, `1 SNS`, `1 LBL`) bằng số đo LiDAR, cung góc BEV và đối chiếu `v1` vs `v2`: đồng thuận 7/7 và ghi bảng kiểm chứng tại [report/team/t4_assignment.md](t4_assignment.md).
- **T4 — Vai trò P2 hợp nhất hồ sơ nhóm (`ket-qua/triage.json` & `ket-qua/sample40.json`):**
  - Kiểm tra khớp danh sách 40 episode mã `NHOM7C` trong [ket-qua/sample40.json](../../ket-qua/sample40.json).
  - Kiểm chứng độc lập đề xuất phản biện chéo của Phong đối với đoạn `f22–30` sau khoảng đứt `f21` ở `sequence_03` (`match(f) = 0–2` hộp/frame so với `match(f+1) = 5–30` hộp/frame, 100% nhãn khớp `f+1` trong suốt `f24–30` rồi khớp lại bình thường `11/11` ở `f31`) để chốt cập nhật 2 mục `03-miss-L1297-23` và `03-fp-P20131-27` sang `PRC`.
  - Chuẩn hóa định dạng bài của An (`cause` → `root_cause`), hợp nhất cùng bài của Phong (`sequence_01`) và Duy Anh (`sequence_05`) theo đúng thứ tự `sample40.json` vào [ket-qua/triage.json](../../ket-qua/triage.json) (hiện đạt **31/40** episode: `17 MDL`, `6 PRC`, `5 SNS`, `3 LBL`; còn chờ 9 episode `sequence_02 + sequence_04` của Việt Anh để chốt 40/40).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Chạy kiểm định tự động cấu trúc JSON của [ket-qua/triage_duyanh_seq05.json](../../ket-qua/triage_duyanh_seq05.json) (10/10 mục) và bản hợp nhất [ket-qua/triage.json](../../ket-qua/triage.json) (31/31 mục) theo đúng quy tắc nhập của `error_triage.html`: 100% mã episode nằm trong `sample40.json`, 0 trùng lặp, 100% `root_cause ∈ {LBL, MDL, SNS, PRC}` và 100% trường `evidence` đều có số liệu định lượng.
  - Đối chiếu đồng thời giữa chỉ số tổng hợp của episode và dữ liệu từng frame (`v1` vs `v2`, hướng vận tốc ego-motion, độ chồng lặp BEV giữa các hộp nhãn lân cận và phân bố điểm LiDAR theo cung góc) để loại trừ các bẫy đọc chỉ số bề mặt.
- **Điều đã học:**
  - Không thể dựa vào một chỉ số tóm tắt duy nhất của episode hay gắn nhãn hàng loạt theo loại lỗi: ví dụ trong `sequence_05`, cùng là lỗi `id` nhưng `05-id-P20081-16` và `05-id-L1370-27` là hoán đổi ID của tracker `v2` (**MDL**, `v1` không đổi ID), còn `05-id-P20327-33` và `05-id-L1471-39` lại là lỗi **LBL** do hộp nhãn trùng lặp (`BEV IoU = 0,94–0,995`) và ghép nhầm 2 xe khác chiều cao (`1,42 m` → `2,33 m`), khiến cả `v1` lẫn `v2` đổi ID giống hệt nhau.
  - Tương tự, cờ `near_gap = true` hay `lab_yaw_jump = 173°` chỉ là tín hiệu định hướng chứ không phải kết luận: `05-yaw-L1227-11` có `lab_yaw_jump = 173°` nhưng cú nhảy nằm ở `f17` ngoài episode trong khi `f11–15` nhãn khớp hướng chuyển động (`0,8°–6,6°`) và riêng `v2` lật 180° (**MDL**); còn `05-size-L1325-22` và `05-size-L1350-24` có `near_gap = true` nhưng `v1` dự đoán chuẩn (`IoU = 0,86–0,97`) trong khi riêng `v2` co ngắn chiều dài ~1,6× (**MDL**).
