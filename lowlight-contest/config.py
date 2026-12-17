"""Đường dẫn dùng chung cho đồ án cuộc thi. Chưa có thuật toán ở file này."""
from pathlib import Path

DATA_ROOT = Path(r"C:\Users\haru\Desktop\WORK\Image Processing\LOL-v2\Real_captured")
TEST_LOW = DATA_ROOT / "Test" / "Low"
TEST_NORMAL = DATA_ROOT / "Test" / "Normal"
TRAIN_LOW = DATA_ROOT / "Train" / "Low"
TRAIN_NORMAL = DATA_ROOT / "Train" / "Normal"

WORKSPACE = Path(__file__).resolve().parent
SRC = WORKSPACE / "src"
OUTPUT = WORKSPACE / "output"
NOTES = WORKSPACE / "notes"
RESULTS_CSV = WORKSPACE / "results.csv"

CONTEST_PDF = Path(r"C:\Users\haru\.workbuddy\skills\xla-lowlight-contest\assets\CuocThi_XLA_1.pdf")

if __name__ == "__main__":
    for name in ("TEST_LOW", "TEST_NORMAL", "TRAIN_LOW", "TRAIN_NORMAL", "CONTEST_PDF"):
        path = globals()[name]
        print(f"{name}: {'OK' if path.exists() else 'THIEU'}  {path}")
