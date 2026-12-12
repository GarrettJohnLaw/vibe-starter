"""Neuron Explorer: an interactive dashboard for the Allen Cell Types data.

Run it from the data-science folder:

    uv run streamlit run neuron_explorer.py

Your browser opens the dashboard. Press Ctrl + C in the terminal to stop it.
"""

import altair as alt
import pandas as pd
import streamlit as st

from neurons import (
    ALLEN_PAGE,
    GROUPS,
    MEASURES,
    MIN_DONORS,
    few_donor_groups,
    group_summary,
    load_neurons,
    percentile,
)

st.set_page_config(page_title="Neuron Explorer", page_icon="🧠", layout="wide")


@st.cache_data(show_spinner="Loading 2,333 neurons from the Allen Institute…")
def get_data() -> pd.DataFrame:
    return load_neurons()


def label(measure: str) -> str:
    return MEASURES[measure][1]


neurons = get_data()

st.title("🧠 Neuron Explorer")
st.markdown(
    "Real neurons from the **Allen Cell Types Database**: human cells from epilepsy and "
    "tumor surgery, and mouse cells, each measured for shape and electrical behaviour. "
    "Filter on the left, then compare groups, look for relationships, or inspect one "
    "neuron."
)

# ── Filters ──────────────────────────────────────────────────────────────────


def multiselect_filter(column: str, label_text: str) -> list[str]:
    options = neurons[column].dropna().value_counts().index.tolist()
    return st.sidebar.multiselect(
        label_text, options, default=options, help="Remove a value to exclude it."
    )


st.sidebar.header("Filters")
picked = {column: multiselect_filter(column, text) for column, text in GROUPS.items()}

mask = pd.Series(True, index=neurons.index)
for column, values in picked.items():
    mask &= neurons[column].isin(values)
view = neurons[mask]

st.sidebar.markdown(f"**{len(view):,}** of {len(neurons):,} neurons match.")

if view.empty:
    st.warning("No neurons match these filters. Add some values back on the left.")
    st.stop()

humans = view[view["species"] == "human"]
mice = view[view["species"] == "mouse"]
cols = st.columns(4)
cols[0].metric("Neurons", f"{len(view):,}")
cols[1].metric("Human patients", humans["donor"].nunique())
cols[2].metric("Mice", mice["donor"].nunique())
cols[3].metric("Brain areas", view["area"].nunique())

compare_tab, explore_tab, neuron_tab, about_tab = st.tabs(
    ["📊 Compare groups", "🔬 Explore relationships", "🧬 One neuron", "ℹ️ About"]
)

# ── Compare groups ───────────────────────────────────────────────────────────

with compare_tab:
    left, right = st.columns(2)
    measure = left.selectbox(
        "Measurement", list(MEASURES), format_func=label, key="compare_measure"
    )
    by = right.selectbox(
        "Group by", list(GROUPS), format_func=GROUPS.get, key="compare_by"
    )
    st.caption(MEASURES[measure][2])

    summary = group_summary(view, measure, by)
    if summary.empty:
        st.info("None of the selected neurons have this measurement.")
    else:
        top_groups = summary.index[:12].tolist()
        plot_data = view[view[by].isin(top_groups)].dropna(subset=[measure])
        chart = (
            alt.Chart(plot_data)
            .mark_boxplot(size=40, outliers={"opacity": 0.4})
            .encode(
                x=alt.X(
                    f"{by}:N",
                    title=GROUPS[by],
                    sort=top_groups,
                    axis=alt.Axis(labelAngle=0),
                ),
                y=alt.Y(f"{measure}:Q", title=label(measure)),
                color=alt.Color(f"{by}:N", legend=None, sort=top_groups),
            )
            .properties(height=380)
        )
        st.altair_chart(chart, width="stretch")
        if len(summary) > len(top_groups):
            st.caption(f"Chart shows the {len(top_groups)} largest groups.")

        st.dataframe(
            summary.round(1).rename(
                columns={
                    "cells": "Cells",
                    "donors": "Donors",
                    "median": "Median",
                    "q1": "25th percentile",
                    "q3": "75th percentile",
                }
            ),
            width="stretch",
        )

        thin = few_donor_groups(summary)
        if thin:
            st.warning(
                f"**Few donors:** {', '.join(thin)} "
                f"({'has' if len(thin) == 1 else 'have'} fewer than {MIN_DONORS}). "
                "Cells from the same person or mouse resemble each other, so a "
                "difference here is a lead to investigate, not a finding."
            )
        st.caption(
            "Box: the middle half of cells; line: the median. Cells missing this "
            "measurement are left out, so 'Cells' can be smaller than the group. "
            "Differences between groups show association, not cause."
        )

# ── Explore relationships ────────────────────────────────────────────────────

with explore_tab:
    c1, c2, c3 = st.columns(3)
    x = c1.selectbox("X axis", list(MEASURES), index=0, format_func=label)
    y = c2.selectbox("Y axis", list(MEASURES), index=1, format_func=label)
    color = c3.selectbox(
        "Colour by", list(GROUPS), index=2, format_func=GROUPS.get, key="color_by"
    )
    log_scale = st.toggle(
        "Log scale", help="Spreads out values that are bunched near zero."
    )

    pair = view.dropna(subset=[x, y])
    scale = alt.Scale(type="log") if log_scale else alt.Scale(zero=False)
    scatter = (
        alt.Chart(pair)
        .mark_circle(size=40, opacity=0.6)
        .encode(
            x=alt.X(f"{x}:Q", title=label(x), scale=scale),
            y=alt.Y(f"{y}:Q", title=label(y), scale=scale),
            color=alt.Color(f"{color}:N", title=GROUPS[color]),
            tooltip=["specimen_id", "species", "condition", "area", "layer", x, y],
        )
        .properties(height=480)
        .interactive()
    )
    st.altair_chart(scatter, width="stretch")

    if len(pair) >= 3 and x != y:
        # Spearman correlation = ordinary correlation of the ranks.
        rho = pair[x].rank().corr(pair[y].rank())
        strength = (
            "strong"
            if abs(rho) >= 0.6
            else "moderate"
            if abs(rho) >= 0.3
            else "weak or no"
        )
        direction = "positive" if rho > 0 else "negative"
        st.markdown(
            f"**{strength.capitalize()} {direction if strength != 'weak or no' else ''} "
            f"association** (Spearman ρ = {rho:.2f}, n = {len(pair):,} cells). "
            "Scroll to zoom; drag to pan; hover over a dot for details."
        )
        st.caption(
            "ρ runs from −1 to 1. It measures how consistently one value rises or falls "
            "with the other. It says nothing about cause."
        )

# ── One neuron ───────────────────────────────────────────────────────────────

with neuron_tab:
    ids = view["specimen_id"].tolist()

    def describe(specimen_id: int) -> str:
        row = view.loc[view["specimen_id"] == specimen_id].iloc[0]
        return (
            f"{specimen_id} · {row['species']} · {row['condition']} · "
            f"{row['area']} layer {row['layer']} · {row['dendrite_type']}"
        )

    chosen = st.selectbox(
        "Neuron", ids, format_func=describe, help="Type to search by ID or area."
    )
    cell = view.loc[view["specimen_id"] == chosen].iloc[0]
    page = ALLEN_PAGE.format(chosen)

    pictures, facts = st.columns([1, 2])
    with pictures:
        st.image(
            cell["ephys_image"],
            caption="Electrical response to a current step",
            width=300,
            link=page,
        )
        if pd.notna(cell["morphology_image"]):
            st.image(cell["morphology_image"], caption="Shape", width=180, link=page)
        else:
            st.caption("No 3D shape reconstruction for this cell.")
        st.link_button("Open on the Allen Institute site ↗", page)

    with facts:
        st.markdown(
            f"**Region:** {cell['region']}  \n"
            f"**Donor:** {cell['species']}, {cell['condition']}"
            + (
                f", {int(cell['age_years'])} years, {cell['sex']}"
                if pd.notna(cell["age_years"])
                else ""
            )
        )
        same_species = neurons[neurons["species"] == cell["species"]]
        rows = []
        for name, (_column, text, help_text) in MEASURES.items():
            pct = percentile(same_species[name], cell[name])
            rows.append(
                {
                    "Measurement": text,
                    "Value": round(float(cell[name]), 1),
                    f"Higher than … of {cell['species']} neurons": (
                        float("nan") if pct is None else pct
                    ),
                    "What it means": help_text,
                }
            )
        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            width="stretch",
            column_config={
                f"Higher than … of {cell['species']} neurons": st.column_config.ProgressColumn(
                    format="%.0f%%", min_value=0, max_value=100
                )
            },
        )

# ── About ────────────────────────────────────────────────────────────────────

with about_tab:
    st.markdown(
        f"""
**The data.** {len(neurons):,} neurons from the
[Allen Cell Types Database](https://celltypes.brain-map.org): {(neurons.species == "human").sum()}
human cells from {neurons.loc[neurons.species == "human", "donor"].nunique()} patients
whose brain tissue was removed during surgery for epilepsy or a tumor, and
{(neurons.species == "mouse").sum()} cells from healthy lab mice. Each cell was recorded
electrically and some were reconstructed in 3D.

**Why it matters for drug development.** Many anti-seizure medicines work by making
neurons harder to fire. Measurements like firing threshold and input resistance are the
properties such drugs act on.

**Read results carefully.**
- Patients' cells come from tissue removed for surgery, not from a random sample of brains.
- Most epilepsy-surgery patients have taken anti-seizure medicines for years, which could
  affect their cells.
- Cells from the same donor resemble each other: always check the **Donors** column.
- Every chart shows association, not cause. This is for learning, not medical advice.

**Citation.** Allen Institute for Brain Science. *Allen Cell Types Database.*
celltypes.brain-map.org. Used under the
[Allen Institute terms of use](https://alleninstitute.org/terms-of-use/).
"""
    )
    st.subheader("What the measurements mean")
    st.dataframe(
        pd.DataFrame(
            [(text, help_text) for _c, text, help_text in MEASURES.values()],
            columns=["Measurement", "Meaning"],
        ),
        hide_index=True,
        width="stretch",
    )
