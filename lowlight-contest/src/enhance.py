"""Moi ham o day nhan 1 anh BGR uint8, tra ve 1 anh BGR uint8.
Day chinh la "chuong trinh xu ly" - duoc goi lai cho tung anh bang vong lap.
"""
import cv2
import numpy as np


# [THEM] Baseline 1: CLAHE tren kenh sang L cua LAB, giu lai kenh mau A/B.
# clipLimit=2.0, tile 8x8 la gia tri khoi dau; se thay doi o buoc cai tien.
def clahe_lab(img_bgr, clip_limit=2.0, tile=(8, 8)):
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l2 = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile).apply(l)
    return cv2.cvtColor(cv2.merge([l2, a, b]), cv2.COLOR_LAB2BGR)


# [THEM] Baseline 2: gamma don gian - de giai thich nhat khi phan bien.
def gamma(img_bgr, gamma_value=0.6):
    table = np.array([((i / 255.0) ** gamma_value) * 255 for i in range(256)]).astype("uint8")
    return cv2.LUT(img_bgr, table)
