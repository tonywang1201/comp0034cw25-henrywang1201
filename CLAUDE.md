# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

COMP0034 coursework: a Streamlit dashboard app visualising Singapore waste management data. Uses Plotly for interactive charts and Pandas for data wrangling.

## Common Commands

```bash
# Install (editable mode into the existing venv)
.venv\Scripts\pip install -e .

# Run the app
.venv\Scripts\streamlit run src\streamlit_app\app.py

# Lint
.venv\Scripts\pylint src\streamlit_app

# Run tests
.venv\Scripts\pytest

# Run a single test
.venv\Scripts\pytest tests/test_file.py::test_name -v
```

## Architecture

- **`src/streamlit_app/app.py`** — Single-file Streamlit app. Page config and title at top, then `@st.cache_data` data-loading functions, then per-page render functions, then main body using `st.tabs()` for navigation (Dashboard, Data Search, Admin).
- **`src/data/`** — Two CSV files with waste statistics. Both have years as columns and need melting to long format. `WasteManagementAndOverallRecyclingRatesAnnual.csv` covers 2012–2023; `WasteDisposedOfAndRecycledAnnual.csv` covers 2015–2023 only.
- **`wireframe/`** — PNG mockups (wireframe1–4) specifying the intended UI for each page.

## Key Conventions

- Python ≥ 3.12, dependencies managed in `pyproject.toml` with setuptools
- Data paths use `Path(__file__).parent.parent / "data"` relative to app.py
- Chart images exported via `fig.to_image(format="png")` (requires `kaleido`)
- `submission.yml` defines app entry point and test directory for automated grading — keep it in sync with actual paths
