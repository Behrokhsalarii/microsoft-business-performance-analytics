# Microsoft Business Performance | Decision Analytics Case Study

**An independent, reproducible public-data case study** examining revenue and operating income across Microsoft's three reportable segments for fiscal years 2023–2025. Built with Python, pandas, Plotly and Streamlit.

> **Scope and independence.** This is not a Microsoft engagement, an endorsed report or investment advice. It is a historical snapshot, not the latest available reporting period. The project is a controlled demonstration; production readiness, human acceptance and realised business value have not been established.

## Executive view

FY2025 revenue was $281.724bn, up 14.9% from FY2024. Operating income was $128.528bn and operating margin was 45.6%. Intelligent Cloud contributed $18.801bn of the $36.602bn year-on-year increase in total revenue (51.4%). These are descriptive comparisons—not causal attribution.

## Run locally

Requires Python 3.10+ and internet access to install dependencies. The application uses the included static data files and does not require a live connection after installation.

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.pipeline
python -m pytest -q
streamlit run app.py
```

Follow the local URL printed by Streamlit. The app validates the raw files and stops if reconciliation fails. Raw files and the source-reported totals are separate; update and independently review both when refreshing. Dependencies are version-bounded but not locked to exact versions.

## Repository guide

| Path | Purpose |
|---|---|
| `app.py` | Interactive dashboard, filters and CSV export |
| `src/pipeline.py` | Offline ingestion, validation, reconciliation and metric calculations |
| `data/raw/` | Manually transcribed segment data and source-reported totals |
| `data/processed/` | Generated analytical dataset and quality report |
| `tests/` | Automated pipeline and calculation tests |
| `docs/` | Business requirements, methodology, data provenance and delivery controls |
| `output/` | Recorded test results and executive briefing |

## Source and limitations

[Microsoft Investor Relations — FY25 Q4 segment revenue and operating income](https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/segment-revenues). Microsoft reports these figures in USD millions and notes that certain prior periods were recast. The page states that information is unaudited unless otherwise noted; consult the relevant SEC filings for authoritative financial reporting.

The nine segment-year observations are aggregated disclosures, manually transcribed, and cannot support customer-level analysis, causal inference, detailed price-volume-mix decomposition or robust forecasting. Reconciliation is an arithmetic control, not independent verification of every data cell. For additional detail, see `docs/SOURCE.md`, `docs/PROJECT_CHARTER.md`, and the executive briefing in `output/`.
