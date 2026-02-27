"""EcoWaste Insight App - Singapore Waste Management Dashboard."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(page_title="EcoWaste Insight App", layout="wide")
st.title("EcoWaste Insight App")

DATA_DIR = Path(__file__).parent.parent / "data"


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------
@st.cache_data
def load_waste_management_data():
    """Load overall waste management data (2012-2023)."""
    df = pd.read_csv(DATA_DIR / "WasteManagementAndOverallRecyclingRatesAnnual.csv")
    df["DataSeries"] = df["DataSeries"].str.strip()
    targets = ["Total Generated", "Total Recycled", "Total Disposed"]
    df = df[df["DataSeries"].isin(targets)]
    year_cols = [c for c in df.columns if c != "DataSeries"]
    df = df.melt(id_vars="DataSeries", var_name="Year", value_name="Waste (Tonnes)")
    df["Year"] = df["Year"].astype(int)
    df["Waste (Tonnes)"] = pd.to_numeric(df["Waste (Tonnes)"], errors="coerce")
    return df


@st.cache_data
def load_disposal_data():
    """Load domestic / non-domestic disposal data (2015-2023)."""
    df = pd.read_csv(DATA_DIR / "WasteDisposedOfAndRecycledAnnual.csv")
    df["DataSeries"] = df["DataSeries"].str.strip()
    targets = ["Domestic", "Non-Domestic"]
    df = df[df["DataSeries"].isin(targets)]
    year_cols = [c for c in df.columns if c != "DataSeries"]
    df = df.melt(id_vars="DataSeries", var_name="Year",
                 value_name="Waste (Million Tonnes)")
    df["Year"] = df["Year"].astype(int)
    df["Waste (Million Tonnes)"] = pd.to_numeric(
        df["Waste (Million Tonnes)"], errors="coerce"
    )
    return df


# ---------------------------------------------------------------------------
# Dashboard page
# ---------------------------------------------------------------------------
def render_dashboard():
    """Render the Dashboard / Overall Trend page."""
    st.header("Overall Trend")

    waste_df = load_waste_management_data()
    disposal_df = load_disposal_data()

    all_years = sorted(waste_df["Year"].unique())

    # -- Controls row --
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        show_generated = st.checkbox("Total Generated", value=True)
    with c2:
        show_recycled = st.checkbox("Total Recycled", value=True)
    with c3:
        show_disposed = st.checkbox("Total Disposed", value=True)
    with c4:
        from_year = st.selectbox("From year", all_years, index=0)
    with c5:
        to_year = st.selectbox("To year", all_years, index=len(all_years) - 1)

    selected_series = []
    if show_generated:
        selected_series.append("Total Generated")
    if show_recycled:
        selected_series.append("Total Recycled")
    if show_disposed:
        selected_series.append("Total Disposed")

    # -- Charts side by side --
    left, right = st.columns(2)

    # --- Left chart: line chart ---
    with left:
        filtered = waste_df[
            (waste_df["DataSeries"].isin(selected_series))
            & (waste_df["Year"] >= from_year)
            & (waste_df["Year"] <= to_year)
        ]
        fig_line = px.line(
            filtered,
            x="Year",
            y="Waste (Tonnes)",
            color="DataSeries",
            title="Yearly Trends of Waste Generated, Recycled and Disposed",
        )
        fig_line.update_xaxes(dtick=1)
        st.plotly_chart(fig_line, use_container_width=True)
        line_png = fig_line.to_image(format="png")
        st.download_button(
            "Export PNG",
            data=line_png,
            file_name="waste_trends.png",
            mime="image/png",
            key="dl_line",
        )

    # --- Right chart: grouped bar chart ---
    with right:
        disp_min = int(disposal_df["Year"].min())
        disp_max = int(disposal_df["Year"].max())
        eff_from = max(from_year, disp_min)
        eff_to = min(to_year, disp_max)

        disp_filtered = disposal_df[
            (disposal_df["Year"] >= eff_from)
            & (disposal_df["Year"] <= eff_to)
        ]
        color_map = {"Domestic": "#636EFA", "Non-Domestic": "#EF553B"}
        fig_bar = px.bar(
            disp_filtered,
            x="Year",
            y="Waste (Million Tonnes)",
            color="DataSeries",
            barmode="group",
            title=(
                f"Domestic vs Non-Domestic Waste Disposed "
                f"({eff_from}\u2013{eff_to})"
            ),
            color_discrete_map=color_map,
        )
        fig_bar.update_xaxes(dtick=1)
        st.plotly_chart(fig_bar, use_container_width=True)
        bar_png = fig_bar.to_image(format="png")
        st.download_button(
            "Export PNG",
            data=bar_png,
            file_name="disposal_comparison.png",
            mime="image/png",
            key="dl_bar",
        )

    # -- Navigation arrows (placeholder) --
    _, nav_left, nav_right, _ = st.columns([3, 1, 1, 3])
    with nav_left:
        st.button("\u2190")
    with nav_right:
        st.button("\u2192")


# ---------------------------------------------------------------------------
# Main app body
# ---------------------------------------------------------------------------
tab_dashboard, tab_search, tab_admin = st.tabs(
    ["Dashboard", "Data Search", "Admin"]
)

with tab_dashboard:
    render_dashboard()

with tab_search:
    st.info("Data Search page coming soon.")

with tab_admin:
    st.info("Admin page coming soon.")
