# Báo cáo cá nhân · Day 28

- MSSV: 2A202603110
- Họ và tên: Nguyễn Trường An
- Mã nhóm và vai trò: `NHOM7C` — P1 Trưởng đánh giá (dẫn T2–T3)

## Việc đã thực hiện

- **T1 (Khởi tạo nhóm):** Khởi tạo phân công nhóm tại [TEAM.md](../../TEAM.md) với mã `NHOM7C` và viết script tự động hóa T2–T3 tại [tools/run_t2_t3.py](../../tools/run_t2_t3.py).
- **T2 (Tái lập số liệu v1 và v2):** Chạy `evalkit` cho cả v1 và v2 (gộp 5 sequence và từng sequence, kèm phép thử độ nhạy IoU 0,5) và hoàn thiện [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md).
- **T3 (Cắt lát và phân tích theo thời gian):** Cắt recall v1/v2 theo khoảng cách, class (1–5), số điểm LiDAR (`< 8` vs `≥ 8`), khoảng đứt (±2 frame) và vị trí đầu/giữa/cuối sequence tại [ket-qua/slices.md](../../ket-qua/slices.md).
- **T4 (Lấy mẫu & phân loại `sequence_03`):** Xuất mẫu 40 episode tại [ket-qua/sample40.json](../../ket-qua/sample40.json), chia bảng phân công theo từng sequence trong [report/team/t4_assignment.md](t4_assignment.md), và phân loại 14 episode `sequence_03` tại [ket-qua/triage_an_seq03.json](../../ket-qua/triage_an_seq03.json).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Tái lập số liệu qua `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`: khớp **100%** với số đội mô hình công bố trên cả 8 chỉ số gộp (Recall v1 `83,4%` → v2 `79,8%`, mất `245 TP` trên `6.816` hộp nhãn; Precision `96,8%` → `95,9%`; IDSW `49` → `94`; Frag `207` → `225`) và cả 30 ô theo sequence. Khi siết ngưỡng IoU `0,3 → 0,5`, cả hai bản cùng giảm ~1,2 điểm phần trăm nên kết luận v1 → v2 không đổi.
  - Cắt lát có tử số và mẫu số cho thấy: riêng **class 5** giảm từ `84,5% (441/522)` xuống `44,3% (231/522)` (mất `210/245` hộp, ≈ 86% tổng suy giảm recall), còn lát `< 8 điểm LiDAR` thấp đều ở cả hai bản (`8,2%` v1 vs `8,0%` v2 trên `888` hộp).
- **Điều đã học:**
  - Không thể kết luận nguyên nhân từ một chỉ số gộp duy nhất: cắt lát theo class và số điểm LiDAR tách bạch ngay phần suy giảm do mô hình (class 5 đủ điểm) khỏi phần trần dữ liệu/cảm biến (`< 8` điểm).
  - Phản biện chéo bằng kiểm tra đối chiếu liên frame giúp phát hiện lỗi quy trình ẩn sau biểu hiện giống lỗi cảm biến (hai episode `03-miss-L1297-23` và `03-fp-P20131-27` được cập nhật từ `SNS → PRC` trong bản hợp nhất `ket-qua/triage.json` sau khi kiểm chéo đoạn lệch +1 frame `f22–30`).
