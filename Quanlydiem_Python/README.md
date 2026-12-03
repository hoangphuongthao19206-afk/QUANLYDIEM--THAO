cat << 'EOF' > README.md
# QuanLyDiem_Python

Chương trình quản lý điểm môn Python và CSDL cho sinh viên, tính điểm trung bình, xếp loại học lực và xuất báo cáo tổng kết.

## Cấu trúc thư mục

- `data/sinhvien.csv`: Dữ liệu điểm sinh viên.
- `src/main.py`: Chương trình chính quản lý điểm và xuất báo cáo.
- `tests/test_main.py`: Bộ kiểm thử đơn vị (`unittest`).
- `result/baocao.txt`: Báo cáo kết quả sau khi chạy chương trình.

## Hướng dẫn chạy

1. Chạy kiểm thử đơn vị:

```bash
python3 -m unittest discover -s tests
