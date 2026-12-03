import unittest
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(
            tinh_diem_trung_binh(8.0, 7.0), 7.5
        )

    def test_tinh_diem_trung_binh_le(self):
        self.assertEqual(
            tinh_diem_trung_binh(8.0, 7.5), 7.75
        )

    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.0), "Giỏi")

    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(7.0), "Khá")

    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.5), "Trung bình")

    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.0), "Yếu")


if __name__ == "__main__":
    unittest.main()
