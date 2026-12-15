# Project charter, methodology and delivery controls

## 1. Business question and decision context

How did revenue and operating income evolve across Microsoft's reported business segments in FY2023–FY2025, and which segments contributed most to the FY2025 change in consolidated revenue? The intended audience is an executive or analyst reviewing publicly disclosed performance. This charter is an illustrative project assumption, not a client-approved mandate.

## 2. Scope and traceability

| ID | Origin and status | Requirement | Implementation | Acceptance evidence |
|---|---|---|---|---|
| REQ-01 | User request / interpreted | Use real data from a recognised company | `data/raw/`, `docs/SOURCE.md` | Nine segment-year observations and reported totals traceable to Microsoft |
| REQ-02 | User request / interpreted | Provide an observable Python dashboard | `app.py` | Streamlit starts; year and segment filters operate |
| REQ-03 | User request / interpreted | Deliver code, data and documentation | Repository and README | Installation, ETL and test instructions provided |
| REQ-04 | Framework / selectively applied | Validate and reconcile source data | `src/pipeline.py` | Segment totals match both reported metrics by year |
| REQ-05 | Framework / selectively applied | Define financial measures transparently | Transformation and dashboard | Metric formulas and known limitations documented |
| MEC-01 | Governance / design control | Avoid sensitive data | Public aggregated disclosures only | Source and scope review; no personal data is collected |
| MEC-02 | Quality / implemented | Fail closed on data-quality errors | Validation gate and dashboard stop | Automated negative and reconciliation tests |

No stakeholder acceptance or formal Microsoft approval is implied. The uploaded framework is used selectively; this example does not implement every framework module or all 30 templates.

## 3. Data model and KPI definitions

Grain: one reportable segment × fiscal year. Fiscal year ends June 30. Raw monetary units: USD millions. Presentation may convert to USD billions (1,000 million = 1 billion). The core measures are reported revenue and operating income. The separately transcribed reported totals serve as arithmetic reconciliation controls.

- **Operating margin:** operating income ÷ revenue × 100. This is not net margin or cash conversion.
- **Revenue growth:** (current-year revenue ÷ prior-year revenue − 1) × 100. FY2023 growth is unavailable in this snapshot because FY2022 is excluded.
- **Absolute contribution:** segment revenue change ÷ total revenue change. This is an arithmetic attribution of reported change, not an explanation of its underlying causes.
- When filtering segments, growth uses the same selected segments in both periods; margin is the ratio of their aggregate operating income to aggregate revenue, not the simple average of segment margins.

## 4. Delivery lifecycle and evidence

| Stage | Actual status in this case study |
|---|---|
| S0 — Problem definition | Illustrative scope documented; no real stakeholder approval |
| S1 — Requirements and source | Requirements and source recorded; no private company data |
| S2 — Design and planning | Lightweight CSV → validation → analytics → Streamlit design |
| S3 — Ingestion and quality | Manual transcription, programmatic validation and totals reconciliation |
| S4 — Security and privacy | Public data only; production security assessment not executed |
| S5 — Financial model | Revenue, operating income, growth and margin; arithmetic reconciliation |
| S6 — Data layer | Local CSV files; no warehouse, live API or automated refresh |
| S7 — Analysis | Descriptive segment comparison; detailed PVM not supported |
| S8 — Statistics | Forecasting and experimentation not executed: insufficient data |
| S9 — Dashboard | Streamlit dashboard with filters and downloadable selection |
| S10 — Decision support | Descriptive observations only; no claimed operational decision |
| S11 — Quality assurance | Automated unit tests and application smoke check; no human UAT |
| S12 — Delivery | Source, datasets, documentation and runnable application packaged |
| S13 — Post-implementation review | Not executed; no actual adoption or benefit measurement |

## 5. Principal risks and mitigations

1. **Manual transcription:** compare every cell to the source during refresh; totals checks alone cannot detect offsetting errors.
2. **Limited analytical depth:** three annual periods and aggregated segments do not support robust forecasting, customer metrics, PVM or causal attribution.
3. **Comparability:** Microsoft recast certain prior-period figures; refer to source definitions when comparing or refreshing.
4. **Currency and timing:** nominal USD, fiscal years ending June 30; no constant-currency adjustments or inflation normalisation.
5. **Operational maturity:** dependencies are bounded rather than locked; no CI/CD, production security testing, backup/recovery drill, access control, load testing or human UAT has been completed.
6. **Governance:** no company endorsement, stakeholder sign-off, legal review or evidence of realised benefits.

**Release position:** a reproducible demonstration suitable for review, not an enterprise production release. Production adoption would require source-owner verification, security and privacy assessment, deployment architecture, operational runbooks, independent testing, stakeholder UAT and formal approvals.
