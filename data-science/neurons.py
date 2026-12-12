"""Load and tidy the Allen Cell Types data, and summarize it honestly.

Used by the Neuron Explorer dashboard (neuron_explorer.py). Kept separate from the
dashboard so the logic can be tested (tests/test_neurons.py).

Data: Allen Institute for Brain Science. Allen Cell Types Database.
celltypes.brain-map.org
"""

from pathlib import Path

import pandas as pd

from get_data import DATA_DIR, get_allen_cell_types

ALLEN_API = "https://api.brain-map.org"
ALLEN_PAGE = "https://celltypes.brain-map.org/experiment/electrophysiology/{}"

# Measurements a person can compare: tidy column -> (raw column, label, plain-English help)
MEASURES: dict[str, tuple[str, str, str]] = {
    "threshold_pA": (
        "ef__threshold_i_long_square",
        "Firing threshold (pA)",
        "Current needed to make the cell fire. Lower = easier to switch on.",
    ),
    "firing_rate_hz": (
        "ef__avg_firing_rate",
        "Firing rate (Hz)",
        "Spikes per second once the cell is firing.",
    ),
    "resting_mV": (
        "ef__vrest",
        "Resting voltage (mV)",
        "The cell's voltage when quiet. Around -70 mV is typical.",
    ),
    "input_resistance_MOhm": (
        "ef__ri",
        "Input resistance (MΩ)",
        "How much the voltage changes for a given current. Higher = more sensitive.",
    ),
    "time_constant_ms": (
        "ef__tau",
        "Time constant (ms)",
        "How quickly the cell's voltage responds. Higher = slower.",
    ),
    "adaptation": (
        "ef__adaptation",
        "Adaptation",
        "How much the cell slows down during a long burst of firing.",
    ),
    "spike_shape_ratio": (
        "ef__upstroke_downstroke_ratio_long_square",
        "Spike upstroke/downstroke ratio",
        "Spike shape. Fast-spiking inhibitory cells have low, symmetric ratios.",
    ),
    "branch_points": (
        "nr__number_bifurcations",
        "Branch points",
        "How many times the cell's branches split (only for reconstructed cells).",
    ),
    "max_reach_um": (
        "nr__max_euclidean_distance",
        "Maximum reach (µm)",
        "How far the cell's branches extend (only for reconstructed cells).",
    ),
}

# Categories a person can group or filter by: tidy column -> label
GROUPS: dict[str, str] = {
    "condition": "Condition",
    "species": "Species",
    "dendrite_type": "Cell type (dendrites)",
    "area": "Brain area",
    "layer": "Cortical layer",
}

# Fewer donors than this in a group and we flag it: cells from one donor are alike.
MIN_DONORS = 10


def tidy(raw: pd.DataFrame) -> pd.DataFrame:
    """Turn the raw Allen table into friendly columns (one row per neuron)."""
    df = pd.DataFrame(
        {
            "specimen_id": raw["specimen__id"],
            "species": raw["donor__species"].replace(
                {"Homo Sapiens": "human", "Mus musculus": "mouse"}
            ),
            "condition": raw["donor__disease_state"].fillna("healthy (mouse)"),
            "donor": raw["donor__name"],
            "age_years": pd.to_numeric(
                raw["donor__age"].astype("string").str.extract(r"(\d+) yrs")[0]
            ),
            "sex": raw["donor__sex"],
            "region": raw["structure__name"].astype("string").str.strip('"'),
            "area": raw["structure_parent__acronym"],
            "layer": raw["structure__layer"].astype("string"),
            "dendrite_type": raw["tag__dendrite_type"],
            "ephys_image": ALLEN_API + raw["ephys_thumb_path"].astype("string"),
            "morphology_image": ALLEN_API + raw["morph_thumb_path"].astype("string"),
        }
    )
    for name, (column, _label, _help) in MEASURES.items():
        df[name] = pd.to_numeric(raw[column], errors="coerce")
    return df


def load_neurons(data_file: Path | None = None) -> pd.DataFrame:
    """Load the tidy table, downloading the data the first time."""
    data_file = data_file or DATA_DIR / "allen_cell_types.csv"
    if not data_file.exists():
        get_allen_cell_types()
    return tidy(pd.read_csv(data_file))


def group_summary(df: pd.DataFrame, measure: str, by: str) -> pd.DataFrame:
    """Per group: cells with this measurement, donors, median and middle-half range."""
    has_value = df.dropna(subset=[measure])
    summary = (
        has_value.groupby(by, observed=True)
        .agg(
            cells=(measure, "size"),
            donors=("donor", "nunique"),
            median=(measure, "median"),
            q1=(measure, lambda s: s.quantile(0.25)),
            q3=(measure, lambda s: s.quantile(0.75)),
        )
        .sort_values("cells", ascending=False)
    )
    return summary


def few_donor_groups(summary: pd.DataFrame, min_donors: int = MIN_DONORS) -> list[str]:
    """Groups with too few donors to draw firm conclusions from."""
    return [str(g) for g in summary.index[summary["donors"] < min_donors]]


def percentile(values: pd.Series, value: float) -> float | None:
    """What percent of `values` are below `value` (ignoring missing values)."""
    values = values.dropna()
    if pd.isna(value) or values.empty:
        return None
    return float((values < value).mean() * 100)
