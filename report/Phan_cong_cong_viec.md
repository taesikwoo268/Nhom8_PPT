# Phân công công việc nhóm

**Đề tài:** Ứng dụng phương pháp lũy thừa và bài toán trị riêng trong thuật toán PageRank  
**Lớp / nhóm:** ........................................................  
**Giảng viên:** ........................................................

## 1. Mục tiêu và nguyên tắc phân công

Chia dự án thành bốn mảng có ranh giới module rõ ràng: dữ liệu đồ thị; thuật toán và hiệu năng; lý thuyết và kiểm chứng; bộ giải, tích hợp và tổng hợp báo cáo. Mỗi thành viên chịu trách nhiệm mã nguồn, kiểm thử, kết quả thực nghiệm và phần viết tương ứng.

Các số liệu trong đề cương chỉ là mục tiêu cần tái lập. Chỉ đưa số đo vào báo cáo sau khi chạy thực tế và ghi cấu hình môi trường.

## 2. Bảng phân công tổng quan

| Thành viên | Module / tệp chính | Thí nghiệm | Phần báo cáo và đầu ra |
|---|---|---|---|
| **TV1 — Đồ thị và dữ liệu** | `src/pagerank/graph.py`, `generators.py`, `datasets.py`, `data/` | E6, E7, E8 | Mô hình đồ thị, nút treo, bộ dữ liệu, PA/Bow-tie; bảng thống kê dữ liệu và kiểm thử đọc cạnh. |
| **TV2 — Thuật toán và hiệu năng** | `src/pagerank/google.py`, `power.py`, `experiments/e3_sparse_dense.py`, `e5_precision.py` | E3, E5 | Phép nhân Google dạng thưa, Power Iteration, độ phức tạp, dense/CSR, float32/float64. |
| **TV3 — Lý thuyết và kiểm chứng** | `src/pagerank/theory_checks.py`, `metrics.py`, `experiments/e1_reference.py`, `e2_convergence.py` | E1, E2 | Perron–Frobenius, trị riêng tham chiếu, tiêu chuẩn/cận sai số, khảo sát damping và khởi tạo. |
| **TV4 — Bộ giải, tích hợp, tổng hợp** | `src/pagerank/solvers.py`, `run_all.py`, `experiments/e4_solvers.py`, `e9_ranking_metrics.py`, `report/` | E4, E9 | Jacobi/GS/GMRES, tích hợp E1–E9, chạy kiểm thử toàn dự án, bảng/hình, biên tập và kết luận. |

## 3. Nhiệm vụ và tiêu chí bàn giao

### Thành viên 1 — Đồ thị và dữ liệu

- Dựng đồ thị có hướng thành ma trận hyperlink `H` dạng CSR theo quy ước cột nguồn, hàng đích; khử cạnh lặp và đánh dấu nút treo.
- Viết bộ đọc CSV và SNAP cục bộ; không tự tải dữ liệu trong `run_all.py`. Tạo đồ thị PA, Bow-tie và đồ thị biên có seed để tái lập.
- **E6:** minh họa nút treo, bẫy nhện và tính tuần hoàn khi `d = 1`.
- **E7:** đo khả năng mở rộng từ 500 đến 50.000 nút.
- **E8:** thống kê SNAP nếu tệp đã có.
- Bàn giao API `CSRGraph`, bộ dữ liệu xác định được bằng seed, kiểm thử định dạng/edge case và mô tả nguồn dữ liệu.

### Thành viên 2 — Thuật toán và hiệu năng

- Cài phép nhân Google dạng thưa bằng `H @ x` cộng hiệu chỉnh hạng một; không dựng ma trận Google đặc cho bài toán quy mô lớn.
- Cài Power Iteration, vector khởi tạo, sai số L1 giữa hai bước, giới hạn vòng lặp và thông báo trạng thái hội tụ.
- **E3:** đo thời gian/bộ nhớ dense và CSR trên cùng đồ thị/kết quả.
- **E5:** so sánh float32/float64, tổng xác suất và sai lệch so với mốc float64.
- Bàn giao công thức, API, kiểm thử bảo toàn khối lượng xác suất và bảng đo kèm môi trường chạy.

### Thành viên 3 — Lý thuyết và kiểm chứng

- Cài kiểm tra trị riêng cho đồ thị nhỏ, số dư phương trình, cận hậu nghiệm và các metrics xếp hạng dùng chung.
- **E1:** so sánh nghiệm Power Iteration với eigen-reference trên đồ thị 6 nút.
- **E2:** khảo sát `d`, tolerance, số vòng lặp và điểm khởi tạo.
- Viết phần mô hình Markov, ma trận Google, Perron–Frobenius, cận phổ/hội tụ; phân biệt cận lý thuyết với sai số dừng thực tế.
- Bàn giao công thức có quy ước ma trận nhất quán, kiểm thử so với nghiệm tham chiếu và bảng/hình E1–E2.

### Thành viên 4 — Bộ giải, tích hợp và báo cáo

- Cài Jacobi, Gauss–Seidel và GMRES trên hệ sparse; thống nhất tiêu chí hội tụ và chuẩn hóa vector khi so sánh với PageRank.
- **E4:** chạy các bộ giải trên đồ thị PA và Bow-tie.
- **E9:** dùng metrics chung để so sánh thứ hạng theo damping với mốc `d = 0.85`.
- Duy trì `run_all.py` chạy lần lượt E1–E9; chạy test; kiểm tra tệp CSV/hình, tên cột, đơn vị và thông tin cấu hình.
- Biên tập kết quả, thảo luận hạn chế/kết luận/tài liệu tham khảo; không nhận số liệu chưa chạy từ đề cương làm kết quả.

## 4. Ánh xạ E1–E9 và sản phẩm

| Mã | Nội dung | Chủ trì | Đầu ra |
|---|---|---|---|
| E1 | Nghiệm Power Iteration so với eigen-reference | TV3 | `results/tables/e1_reference.csv` |
| E2 | Damping, tolerance, khởi tạo và hội tụ | TV3 | `results/tables/e2_convergence.csv`, `results/figures/e2_convergence.png` |
| E3 | Dense so với CSR: thời gian, bộ nhớ, sai lệch | TV2 | `results/tables/e3_sparse_dense.csv` |
| E4 | Jacobi, Gauss–Seidel, GMRES trên các cấu trúc đồ thị | TV4 | `results/tables/e4_solvers.csv` |
| E5 | Độ chính xác float32/float64 | TV2 | `results/tables/e5_precision.csv` |
| E6 | Nút treo, spider trap, tính tuần hoàn tại `d = 1` | TV1 | `results/tables/e6_d1_periodicity.csv` |
| E7 | Đồ thị PA từ 500 tới 50.000 nút | TV1 | `results/tables/e7_scaling.csv` |
| E8 | SNAP nếu có tệp dữ liệu cục bộ; nếu thiếu ghi trạng thái chưa tải | TV1 | `results/tables/e8_snap.csv` |
| E9 | Spearman, Kendall, Top-10 và L1 theo damping | TV4, dùng metrics TV3 | `results/tables/e9_ranking_metrics.csv` |

## 5. Quy ước phối hợp và tích hợp

- Trước khi làm song song, TV1 công bố cấu trúc `CSRGraph` và quy ước `H[target, source]`; các thành viên khác dùng cùng API, không tạo ma trận theo quy ước riêng.
- Dùng seed cố định cho đồ thị tổng hợp; ghi damping, tolerance, `max_iterations`, phiên bản Python/thư viện và cấu hình máy cùng mỗi phép đo.
- TV3 thống nhất cách tính sai số/correlation với TV2 và TV4 trước khi chạy bảng cuối. TV4 tích hợp sau khi các API bàn giao được kiểm thử.
- Tệp SNAP lớn đặt trong `data/` và không commit. E8 không tải dữ liệu tự động; báo rõ bộ nào còn thiếu.
- Không đưa số liệu minh họa/ước tính trong bản thảo thành kết quả đo. Đối chiếu đơn vị, công thức, sai số và thời gian trước khi nộp.
- Mỗi thành viên bàn giao mã nguồn và kiểm thử, CSV/hình đầu ra, đoạn giải thích kết quả, cùng ghi chú vấn đề chưa giải quyết.

## 6. Thành viên nhóm

| Vai trò | Họ và tên | MSSV | Xác nhận |
|---|---|---|---|
| Thành viên 1 |  |  |  |
| Thành viên 2 |  |  |  |
| Thành viên 3 |  |  |  |
| Thành viên 4 |  |  |  |
