"""Chay 1 thuat toan cho TOAN BO 100 anh test.

Cach dung:
    python src/run_batch.py clahe
    python src/run_batch.py gamma

Anh ket qua luu vao output/<ten_thuat_toan>/, KHONG ghi de anh goc.
Dong ket qua moi duoc them vao results.csv.
"""
import csv
import glob
import sys
from pathlib import Path

import cv2
import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
import config
import enhance
from metrics import measure_teacher

ALGOS = {
    "clahe": lambda im: enhance.clahe_lab(im),
    "gamma": lambda im: enhance.gamma(im),
}


def main(name):
    if name not in ALGOS:
        raise SystemExit(f"Thuat toan hop le: {', '.join(ALGOS)}")
    algo = ALGOS[name]
    out_dir = config.OUTPUT / name
    out_dir.mkdir(parents=True, exist_ok=True)

    lows = sorted(glob.glob(str(config.TEST_LOW / "*.png")))
    normals = sorted(glob.glob(str(config.TEST_NORMAL / "*.png")))
    if len(lows) != len(normals):
        raise RuntimeError("So anh Low va Normal khong bang nhau")

    rows = []
    for low_path, normal_path in zip(lows, normals):
        img = cv2.imread(low_path)
        gt = cv2.imread(normal_path)
        result = algo(img)
        cv2.imwrite(str(out_dir / Path(low_path).name), result)

        m = measure_teacher(result)
        gt_gray = cv2.cvtColor(gt, cv2.COLOR_BGR2GRAY)
        res_gray = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
        psnr = peak_signal_noise_ratio(gt_gray, res_gray, data_range=255)
        ssim = structural_similarity(gt_gray, res_gray, data_range=255)
        rows.append([m["MLI"], m["CI"], m["E"], m["AG"], psnr, ssim])

    a = np.array(rows)
    summary = a.mean(axis=0)
    sd = a.std(axis=0)
    print(f"Da xu ly {len(rows)} anh -> {out_dir}")
    for label, mu, s in zip(["MLI", "CI", "E", "AG", "PSNR", "SSIM"], summary, sd):
        print(f"  {label:5s} = {mu:.4f} +/- {s:.4f}")

    header = ["algorithm", "version", "MLI", "CI", "E", "AG", "PSNR", "SSIM", "seed", "note"]
    write_header = not config.RESULTS_CSV.exists() or config.RESULTS_CSV.stat().st_size == 0
    with config.RESULTS_CSV.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if write_header:
            w.writerow(header)
        w.writerow([name, "v1", *[f"{v:.4f}" for v in summary], "42",
                    "Bang do Bai_02; bo do chua khop hoan toan Bảng 1"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "clahe")
