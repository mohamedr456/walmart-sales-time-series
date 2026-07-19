"""Download the Walmart sales dataset into data/ via kagglehub."""
import shutil
from pathlib import Path

import kagglehub

DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)

src = Path(kagglehub.dataset_download("aslanahmedov/walmart-sales-forecast"))
for name in ["train.csv", "features.csv", "stores.csv"]:
    shutil.copy(src / name, DATA / name)
    print("copied", name)
print("done ->", DATA)
