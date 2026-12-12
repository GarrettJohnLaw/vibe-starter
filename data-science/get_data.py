"""Download the datasets for the data science projects into data-science/data/.

Run it from the data-science folder:

    uv run python get_data.py

Files land in data/ (ignored by git), so anyone can re-create them.
Each project adds its own download function below when it's built.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).parent / "data"

# Allen Cell Types Database: one row per neuron (human and mouse).
# Citation: Allen Institute for Brain Science. Allen Cell Types Database.
# celltypes.brain-map.org
ALLEN_URL = (
    "https://api.brain-map.org/api/v2/data/query.csv"
    "?criteria=model::ApiCellTypesSpecimenDetail,rma::options%5Bnum_rows$eqall%5D"
)


def get_allen_cell_types() -> Path:
    """Project 1: download the Allen Cell Types table."""
    target = DATA_DIR / "allen_cell_types.csv"
    df = pd.read_csv(ALLEN_URL)
    DATA_DIR.mkdir(exist_ok=True)
    df.to_csv(target, index=False)
    print(f"Saved {len(df):,} neurons to {target.relative_to(Path.cwd())}")
    return target


if __name__ == "__main__":
    get_allen_cell_types()
