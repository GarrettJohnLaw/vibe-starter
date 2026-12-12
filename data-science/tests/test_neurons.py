"""Tests for neurons.py: small made-up tables, so no download is needed."""

import pandas as pd
import pytest

from neurons import MEASURES, few_donor_groups, group_summary, percentile, tidy


def raw_rows(**overrides):
    """One raw Allen-style row with every column the code reads."""
    row = {
        "specimen__id": 1,
        "donor__species": "Homo Sapiens",
        "donor__disease_state": "epilepsy",
        "donor__name": "H1",
        "donor__age": "25 yrs",
        "donor__sex": "Female",
        "structure__name": '"middle temporal gyrus"',
        "structure_parent__acronym": "MTG",
        "structure__layer": "3",
        "tag__dendrite_type": "spiny",
        "ephys_thumb_path": "/api/v2/well_known_file_download/1",
        "morph_thumb_path": None,
    }
    row.update({column: 1.0 for column, *_ in MEASURES.values()})
    row.update(overrides)
    return row


def test_tidy_cleans_names_ages_and_links():
    raw = pd.DataFrame(
        [
            raw_rows(),
            raw_rows(
                specimen__id=2,
                donor__species="Mus musculus",
                donor__disease_state=None,
                donor__age="P56",
            ),
        ]
    )
    df = tidy(raw)
    assert df["species"].tolist() == ["human", "mouse"]
    assert df["condition"].tolist() == ["epilepsy", "healthy (mouse)"]
    assert df.loc[0, "region"] == "middle temporal gyrus"
    assert df.loc[0, "age_years"] == 25
    assert pd.isna(df.loc[1, "age_years"])
    assert df.loc[0, "ephys_image"].startswith("https://api.brain-map.org/api/")
    assert pd.isna(df.loc[0, "morphology_image"])


def test_group_summary_counts_cells_with_values_and_donors():
    df = pd.DataFrame(
        {
            "condition": ["epilepsy"] * 4 + ["tumor"] * 2,
            "donor": ["A", "A", "B", "C", "D", "D"],
            "threshold_pA": [100, 120, None, 140, 150, 170],
        }
    )
    summary = group_summary(df, "threshold_pA", "condition")
    assert summary.loc["epilepsy", "cells"] == 3  # the missing value is left out
    assert summary.loc["epilepsy", "donors"] == 2  # donor B only had the missing value
    assert summary.loc["tumor", "median"] == 160
    assert few_donor_groups(summary, min_donors=2) == ["tumor"]


@pytest.mark.parametrize(
    ("value", "expected"), [(25, 50.0), (0, 0.0), (100, 100.0), (None, None)]
)
def test_percentile(value, expected):
    assert percentile(pd.Series([10, 20, 30, 40, None]), value) == expected
