"""Download Dreaddit from the authors' official release and rebuild the three CSVs used by the notebook.

Dreaddit (Turcan & McKeown, 2019, doi:10.18653/v1/D19-6213) is distributed by its authors at
https://www.cs.columbia.edu/~eturcan/data/dreaddit.zip. The authors do not state a licence, so the
raw posts are NOT redistributed in this repository. This script downloads the official release and
writes train_data.csv, validation_data.csv and test-data.csv in the exact row order used in
Deliverable 5 (data/dreaddit_split_ids.csv holds only numeric segment ids, no text).

Usage (from 05_Reproducible_Experiment/):  python get_data.py
"""
import io
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

URL = "https://www.cs.columbia.edu/~eturcan/data/dreaddit.zip"
DATA_DIR = Path(__file__).resolve().parent / "data"


def main() -> None:
    with urllib.request.urlopen(URL, timeout=120) as r:
        z = zipfile.ZipFile(io.BytesIO(r.read()))
    sources = [pd.read_csv(z.open(n)).set_index("id", drop=False) for n in ("dreaddit-train.csv", "dreaddit-test.csv")]
    split = pd.read_csv(DATA_DIR / "dreaddit_split_ids.csv")
    for fname, ids in split.groupby("file", sort=False)["id"]:
        src = next(s for s in sources if set(ids).issubset(s.index))  # each file comes from one official CSV
        part = src.loc[ids.to_list()]
        part.to_csv(DATA_DIR / fname, index=False)
        print(f"wrote {fname}: {len(part)} rows")


if __name__ == "__main__":
    main()
