"""Buoc 2: so bo do tam voi dong Input trong Bang 1 cua thay.

Cach chay: python src/check_input.py
Chua khop la binh thuong - can hoi thay cong thuc that.
"""
import glob
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
import config
from metrics import measure_teacher

TEACHER_INPUT = {"MLI": 0.0500, "CI": 0.0443, "E": 4.5533, "AG": 0.0129}

files = sorted(glob.glob(str(config.TEST_LOW / "*.png")))
rows = []
for p in files:
    img = __import__("cv2").imread(p)
    if img is None:
        raise RuntimeError(f"Khong doc duoc: {p}")
    rows.append(list(measure_teacher(img).values()))

a = np.array(rows)
keys = list(TEACHER_INPUT)
print(f"So anh Input: {len(files)}")
for i, k in enumerate(keys):
    print(f"{k:4s} cong thuc Bai_02 = {a[:, i].mean():.4f} +/- {a[:, i].std():.4f}"
          f"   |  thay = {TEACHER_INPUT[k]:.4f}")
print("Chu y: day la ket qua cua LAN CHAY THAT voi cac cong thuc GIA DINH, khong phai so cua thay.")
