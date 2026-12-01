# PageRank: phương pháp lũy thừa và bài toán trị riêng

Project thực nghiệm cho môn Phương pháp tính. Mã nguồn chuyển đồ thị có hướng thành ma trận hyperlink thưa CSR, xử lý nút treo không cần dựng Google matrix đặc, và chạy các thí nghiệm E1–E9.

## Cấu trúc

```text
pagerank-project/
├── README.md
├── requirements.txt
├── pyproject.toml
├── run_all.py
├── src/pagerank/
│   ├── graph.py
│   ├── google.py
│   ├── power.py
│   ├── theory_checks.py
│   ├── solvers.py
│   ├── generators.py
│   ├── datasets.py
│   └── metrics.py
├── experiments/             # e1_*.py ... e9_*.py
├── tests/
├── data/                    # dữ liệu lớn không commit
├── results/tables/
├── results/figures/
└── report/                  # báo cáo và phân công nhóm
```

## Cài đặt

Yêu cầu Python 3.10 trở lên. Tạo môi trường ảo rồi cài các phiên bản đã pin:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e . --no-deps
```

Các phiên bản phụ thuộc chính: NumPy 2.2.6, SciPy 1.15.3 và Matplotlib 3.10.3.

## Chạy

```powershell
python run_all.py
```

`run_all.py` chạy E1–E9 theo thứ tự và lưu bảng CSV trong `results/tables/`, hình trong `results/figures/`. Các bộ dữ liệu SNAP là tùy chọn; E8 báo rõ bộ nào chưa có trong `data/` và không tự tải dữ liệu.

| Thí nghiệm | Nội dung |
|---|---|
| E1 | Đối chiếu Power Iteration với nghiệm trị riêng trên đồ thị 6 nút |
| E2 | Damping factor và tốc độ hội tụ |
| E3 | Dense so với CSR: thời gian, bộ nhớ, sai lệch |
| E4 | Jacobi, Gauss–Seidel và GMRES |
| E5 | Ảnh hưởng độ chính xác float32/float64 |
| E6 | Nút treo, bẫy nhện và tính tuần hoàn khi tắt teleportation |
| E7 | Khả năng mở rộng đồ thị PA đến 50.000 nút |
| E8 | Thống kê và chạy tùy chọn trên SNAP |
| E9 | Spearman, Kendall, Top-k và sai lệch PageRank theo damping |

## Dữ liệu SNAP

Tải thủ công từ trang SNAP và đặt đúng tên tệp vào `data/`:

- `Wiki-Vote.txt.gz`
- `web-Stanford.txt.gz`
- `web-NotreDame.txt.gz`
- `web-Google.txt.gz`

Tệp cạnh SNAP dạng văn bản, mỗi dòng chứa ít nhất hai cột nguồn/đích; các dòng bắt đầu bằng `#` được bỏ qua. Có thể dùng CSV với tiêu đề `source,target` cho đồ thị tự tạo.

## Kiểm thử

```powershell
python -m unittest discover -s tests -v
```

## Phân công thành viên

Phân công theo module, thí nghiệm, phần báo cáo và điểm bàn giao được ghi trong [report/Phan_cong_cong_viec.md](report/Phan_cong_cong_viec.md).

## Diễn giải số liệu

Thời gian và bộ nhớ được ghi từ môi trường đang chạy, không phải số liệu đảm bảo trước. Báo cáo cần ghi phiên bản Python/thư viện và cấu hình máy; không chép số liệu ước tính trong đề cương thành kết quả đo thực nghiệm.
# Nhom8_PPT
