
import csv
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CSV_PATH = BASE_DIR / "data" / "sinhvien.csv"


def tinh_diem_trung_binh(diem_python: float, diem_csdl: float) -> float:
    """Tính điểm trung bình của 2 môn Python và CSDL, kiểm tra tính hợp lệ của điểm."""
    for diem in (diem_python, diem_csdl):
        if isinstance(diem, bool) or not isinstance(diem, (int, float)):
            raise ValueError("Điểm phải là giá trị số.")
        if diem < 0 or diem > 10:
            raise ValueError(f"Điểm không hợp lệ ({diem}): phải nằm trong khoảng từ 0 đến 10.")
    return (float(diem_python) + float(diem_csdl)) / 2


def xep_loai(diem_tb: float) -> str:
    """Xếp loại học lực theo điểm trung bình."""
    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def doc_du_lieu(duong_dan_csv: Path | str = DEFAULT_CSV_PATH) -> list[dict[str, Any]]:
    """Đọc dữ liệu sinh viên từ tệp CSV và kiểm tra tính hợp lệ."""
    path = Path(duong_dan_csv)
    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {path}")

    danh_sach_sv: list[dict[str, Any]] = []
    with path.open(mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required_cols = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}
        if not reader.fieldnames or not required_cols.issubset(set(reader.fieldnames)):
            raise ValueError("Tệp CSV thiếu cột bắt buộc: ma_sv,ho_ten,diem_python,diem_cSDL")

        for dong_so, row in enumerate(reader, start=2):
            ma_sv = (row.get("ma_sv") or "").strip()
            ho_ten = (row.get("ho_ten") or "").strip()
            raw_python = (row.get("diem_python") or "").strip()
            raw_csdl = (row.get("diem_cSDL") or "").strip()

            if not ma_sv or not ho_ten:
                raise ValueError(f"Dòng {dong_so}: Thiếu mã sinh viên hoặc họ tên.")

            try:
                diem_python = float(raw_python)
                diem_csdl = float(raw_csdl)
            except ValueError as exc:
                raise ValueError(f"Dòng {dong_so} ({ma_sv}): Điểm phải là số hợp lệ.") from exc

            diem_tb = tinh_diem_trung_binh(diem_python, diem_csdl)
            danh_sach_sv.append(
                {
                    "ma_sv": ma_sv,
                    "ho_ten": ho_ten,
                    "diem_python": diem_python,
                    "diem_csdl": diem_csdl,
                    "diem_tb": diem_tb,
                    "xep_loai": xep_loai(diem_tb),
                }
            )

    return danh_sach_sv


def tim_sinh_vien_cao_nhat(danh_sach_sv: list[dict[str, Any]]) -> tuple[float, list[dict[str, Any]]]:
    """Tìm điểm trung bình cao nhất và danh sách sinh viên đạt điểm cao nhất."""
    if not danh_sach_sv:
        return 0.0, []
    diem_cao_nhat = max(sv["diem_tb"] for sv in danh_sach_sv)
    top_sv = [sv for sv in danh_sach_sv if sv["diem_tb"] == diem_cao_nhat]
    return diem_cao_nhat, top_sv


def main(duong_dan_csv: Path | str = DEFAULT_CSV_PATH) -> None:
    """Điều phối việc đọc dữ liệu, hiển thị bảng điểm và sinh viên điểm cao nhất."""
    try:
        danh_sach_sv = doc_du_lieu(duong_dan_csv)
    except FileNotFoundError as exc:
        print(f"Lỗi: {exc}")
        return
    except ValueError as exc:
        print(f"Lỗi dữ liệu: {exc}")
        return

    if not danh_sach_sv:
        print("Tệp dữ liệu không có sinh viên nào.")
        return

    print(f"{'Mã SV':<10} {'Họ tên':<20} {'Điểm Python':<12} {'Điểm CSDL':<12} {'Điểm TB':<10} {'Xếp loại'}")
    print("-" * 78)
    for sv in danh_sach_sv:
        print(
            f"{sv['ma_sv']:<10} {sv['ho_ten']:<20} "
            f"{sv['diem_python']:<12.2f} {sv['diem_csdl']:<12.2f} "
            f"{sv['diem_tb']:<10.2f} {sv['xep_loai']}"
        )

    diem_cao_nhat, top_sv = tim_sinh_vien_cao_nhat(danh_sach_sv)
    print("\nSinh viên có điểm trung bình cao nhất:")
    for sv in top_sv:
        print(f"- {sv['ma_sv']} | {sv['ho_ten']} | Điểm TB: {diem_cao_nhat:.2f} | Xếp loại: {sv['xep_loai']}")


if __name__ == "__main__":
    main()

