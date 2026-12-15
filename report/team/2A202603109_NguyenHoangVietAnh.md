# Báo cáo cá nhân · Day 28

- MSSV: `2A202603109`
- Họ và tên: Nguyễn Hoàng Việt Anh
- Mã nhóm và vai trò: `NHOM7C` — P4 Trưởng báo cáo (dẫn chặng T6), kiêm phân loại T4 `sequence_02 + sequence_04`

## Việc đã thực hiện

- **T4 — Phân loại `sequence_02 + sequence_04` (9/9 episode):** đối chiếu từng episode trên cả v1 và v2: số điểm LiDAR trong hộp, khoảng cách, khoảng đứt dữ liệu lấy từ `ego.json` (seq02: f28, f49, f52; seq04: f4, f7) và mật độ điểm BEV theo cung góc. Kết quả: **7 MDL** (2 lần v2 hoán đổi ID giữa 2 vật đi cạnh nhau, 1 lần v2 co chiều dài class 3 khoảng 1,6×, 1 lần v2 lật hướng 177°, 1 lần v2 mất bám track, 2 lần v2 bỏ sót mà v1 khớp được) và **2 SNS** (1 episode cung 10°–110° của seq04 có 0/3000 điểm BEV suốt f17–24, 1 episode nhấp nháy ở tầm ~68 m mà v1 và v2 trượt y hệt nhau). Tệp: [ket-qua/triage_vietanh_seq02_04.json](../../ket-qua/triage_vietanh_seq02_04.json).
- **Hợp nhất T4 lên 40/40:** đưa 9 episode vào [ket-qua/triage.json](../../ket-qua/triage.json) theo đúng thứ tự `sample40.json`. Kết quả: 40/40 episode có bằng chứng bằng số (MDL 24 · SNS 7 · PRC 6 · LBL 3).
- **Phản biện chéo `sequence_03` của An (8 episode, theo vòng VIET_ANH → AN):** phủ 8 episode mà Phong chưa phản biện, nên seq03 được phủ 14/14. Đồng ý cả 8 mã và bổ sung bằng chứng: cung −115°..−65° có 0 điểm suốt f38–50 (giải thích L1259 và L1329); kiểm chiều lệch frame cho thấy nhãn f khớp dự đoán f+1 ở 100% số hộp trong f22–30; ghi thêm thành phần MDL class 5 ở f21 của `03-miss-L1250-21`. Chi tiết trong [report/team/t4_assignment.md](t4_assignment.md).
- **T6 — Báo cáo và quyết định:** viết [report/team/group_report.md](group_report.md) (kết luận, quy phần suy giảm recall, 5 phát hiện, recall có trọng số, quyết định); [ket-qua/decision.md](../../ket-qua/decision.md) (Rework v2, giữ v1, Rework đồng bộ nhãn seq03, Hold các frame mất cung LiDAR, kèm điều kiện bằng số); [ket-qua/present.pdf](../../ket-qua/present.pdf) (5 slide chính + 1 slide phần nâng cao).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** khoản −3,6 điểm recall có thực sự do mô hình không, hay một phần do nhãn, cảm biến hoặc khoảng đứt?
- **Cách kiểm:** so **cùng hộp nhãn, cùng frame** giữa v1 và v2 thay vì so hai con số gộp. Có 245 hộp v1 khớp mà v2 trượt và 0 hộp theo chiều ngược lại. Trong đó 243/245 hộp có ≥ 8 điểm LiDAR; 47/245 hộp (19,2%) gần khoảng đứt, xấp xỉ tỉ lệ nền 1274/6816 (18,7%). Như vậy gần như toàn bộ phần suy giảm là MDL, và 210/245 hộp thuộc class 5.
- **Điều đã học:** các episode SNS, LBL, PRC vẫn có thật (cung LiDAR mất điểm, nhãn trễ 1 frame) nhưng làm **cả hai bản** cùng trượt. Chúng kéo recall tuyệt đối xuống mà không giải thích được chênh lệch giữa hai bản. Vì vậy, "phân loại episode của v2" và "quy phần chênh lệch v1 → v2" là hai câu hỏi khác nhau. Ngoài ra, recall có trọng số theo class (class 5 ×3) cho mức suy giảm −7,4 điểm, gấp khoảng 2 lần con số −3,6 điểm công bố, nên một chỉ số gộp duy nhất che mất mức độ nghiêm trọng về an toàn.
