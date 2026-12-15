"""Offline reproducible ETL and quality gate for published Microsoft segment figures."""
from pathlib import Path
import json
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw'
PROCESSED = ROOT / 'data/processed'
SEGMENTS = {'Productivity and Business Processes','Intelligent Cloud','More Personal Computing'}
YEARS = {2023,2024,2025}

def validate(df, totals):
    errors = []
    cols = {'fiscal_year','segment','revenue_usd_m','operating_income_usd_m'}
    if not cols.issubset(df.columns): return ['missing columns in segment data']
    if not {'fiscal_year','revenue_usd_m','operating_income_usd_m'}.issubset(totals.columns): return ['missing columns in totals']
    if df[list(cols)].isna().any().any() or totals.isna().any().any(): errors.append('missing value')
    if df.duplicated(['fiscal_year','segment']).any(): errors.append('duplicate fiscal_year/segment')
    if totals.fiscal_year.duplicated().any(): errors.append('duplicate fiscal_year in totals')
    if set(df.fiscal_year) != YEARS or set(totals.fiscal_year) != YEARS: errors.append('unexpected years')
    if set(df.segment) != SEGMENTS or len(df)!=9: errors.append('unexpected segment set or row count')
    if any(set(g.segment)!=SEGMENTS for _,g in df.groupby('fiscal_year')): errors.append('missing segment in year')
    for c in ['revenue_usd_m','operating_income_usd_m']:
        if not pd.api.types.is_numeric_dtype(df[c]) or not pd.api.types.is_numeric_dtype(totals[c]):
            errors.append(f'non-numeric {c}'); continue
        if (df[c]<0).any() or (totals[c]<0).any(): errors.append(f'negative {c}')
        grouped = df.groupby('fiscal_year')[c].sum().sort_index()
        reported = totals.set_index('fiscal_year')[c].sort_index()
        if not grouped.equals(reported): errors.append(f'reconciliation failed: {c}')
    return errors

def transform(df):
    d = df.sort_values(['segment','fiscal_year']).copy()
    d['operating_margin_pct'] = (d.operating_income_usd_m / d.revenue_usd_m.where(d.revenue_usd_m != 0) * 100)
    d['revenue_yoy_pct'] = d.groupby('segment').revenue_usd_m.pct_change(fill_method=None) * 100
    d['operating_income_yoy_pct'] = d.groupby('segment').operating_income_usd_m.pct_change(fill_method=None) * 100
    return d.sort_values(['fiscal_year','segment']).reset_index(drop=True)

def run():
    df = pd.read_csv(RAW/'segment_results.csv')
    totals = pd.read_csv(RAW/'reported_totals.csv')
    errors = validate(df,totals)
    PROCESSED.mkdir(parents=True,exist_ok=True)
    report = {'status':'FAIL' if errors else 'PASS','errors':errors,'rows':len(df),'years':sorted(int(y) for y in df.fiscal_year.unique()),'checks':['schema','nulls','uniqueness','coverage','numeric_nonnegative','reported_totals_reconciliation']}
    (PROCESSED/'quality_report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    if errors:
        (PROCESSED/'segment_metrics.csv').unlink(missing_ok=True)
        raise ValueError('; '.join(errors))
    result=transform(df)
    result.to_csv(PROCESSED/'segment_metrics.csv',index=False)
    return report
if __name__=='__main__': print(json.dumps(run(),indent=2))
