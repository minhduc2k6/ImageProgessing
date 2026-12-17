"""Bo do tam thoi. CHUA khop bang chuan cua thay - can doi chieu cong thuc.

PDF de bai (trang 3) chi ghi ten 4 chi so, KHONG ghi cong thuc.
Cac ham duoi day la [GIA DINH] thong dung, duoc viet de co diem bat dau thuc nghiem.
Khi thay gui cong thuc/code, chi sua cac dong danh dau [GIA DINH].
"""
import cv2
import numpy as np


# [GIA DINH] gray = cvtColor(BGR->GRAY), chia 255 -> thang [0,1]
def gray01(img_bgr):
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY).astype(np.float64) / 255.0


# [GIA DINH] MLI = trung binh cua anh gray
def mli(img_bgr):
    return float(gray01(img_bgr).mean())


# [GIA DINH] CI = do lech chuan cua anh gray
def ci(img_bgr):
    return float(gray01(img_bgr).std())


# [GIA DINH] E = entropy histogram 256 bin cua anh gray
def entropy(img_bgr):
    g = gray01(img_bgr)
    h = np.bincount((g * 255).astype(np.uint8).ravel(), minlength=256) / g.size
    p = h[h > 0]
    return float(-(p * np.log2(p)).sum())


# [GIA DINH] AG = trung binh |dx| va |dy| tren anh gray
def ag(img_bgr):
    g = gray01(img_bgr)
    return float((np.abs(np.diff(g, axis=1)).mean() + np.abs(np.diff(g, axis=0)).mean()) / 2)


def measure(img_bgr):
    return {"MLI": mli(img_bgr), "CI": ci(img_bgr), "E": entropy(img_bgr), "AG": ag(img_bgr)}


# [THÊM] Công thức THẬT của thầy, lấy từ Math/Bai_02.pdf:
#   - trang 13 (slide 10): mu = 1/(MN) * sum f(x,y), f trong [0, L-1]
#   - trang 15 (slide 12): sigma^2 = 1/(MN) * sum f^2 - mu^2 (chia MN, khong chia MN-1)
#   - trang 17 (slide 14): H = -sum pk log2 pk, pk = nk/(MN), L=256
#   - trang 20 (slide 17): Gx = f(x,y+1)-f(x,y), Gy = f(x+1,y)-f(x,y),
#     cot/hang cuoi = 0, G = mean(sqrt(Gx^2+Gy^2)) tren TOAN BO M*N diem
# Quy uoc thang do: anh grayscale 8 bit / 255 -> [0,1] de so voi Bang 1 cua thay.
def measure_teacher(img_bgr):
    g = gray01(img_bgr)
    mu = float(g.mean())
    sigma = float(np.sqrt((g * g).mean() - mu * mu))
    h = np.bincount((g * 255).astype(np.uint8).ravel(), minlength=256) / g.size
    p = h[h > 0]
    H = float(-(p * np.log2(p)).sum())
    gx = np.zeros_like(g)
    gy = np.zeros_like(g)
    gx[:, :-1] = g[:, 1:] - g[:, :-1]
    gy[:-1, :] = g[1:, :] - g[:-1, :]
    G = float(np.hypot(gx, gy).mean())
    return {"MLI": mu, "CI": sigma, "E": H, "AG": G}
