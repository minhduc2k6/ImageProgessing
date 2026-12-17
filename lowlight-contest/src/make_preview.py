"""Ghep luot 3 anh: Input / CLAHE / Gamma de so sanh bang mat."""
import glob
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
import config

names = ["low00690.png", "low00720.png", "low00750.png"]
cols = [
    ("Input", config.TEST_LOW),
    ("CLAHE", config.OUTPUT / "clahe"),
    ("Gamma", config.OUTPUT / "gamma"),
]
w, h = 300, 200
rows = []
for n in names:
    line = []
    for label, folder in cols:
        img = cv2.imread(str(folder / n))
        if img is None:
            raise RuntimeError(f"Thieu anh: {folder / n}")
        img = cv2.resize(img, (w, h))
        cv2.rectangle(img, (0, 0), (w, 26), (0, 0, 0), -1)
        cv2.putText(img, label, (8, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
        line.append(img)
    rows.append(np.hstack(line))

preview = np.vstack(rows)
out = config.OUTPUT / "preview_compare.png"
cv2.imwrite(str(out), preview)
print(out)
