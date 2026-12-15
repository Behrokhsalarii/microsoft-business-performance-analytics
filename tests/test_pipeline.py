import pandas as pd
import pytest
from src.pipeline import RAW, validate, transform
@pytest.fixture
def data(): return pd.read_csv(RAW/'segment_results.csv'),pd.read_csv(RAW/'reported_totals.csv')
def test_valid(data): assert validate(*data)==[]
def test_duplicate(data):
 d,t=data; assert validate(pd.concat([d,d.iloc[[0]]]),t)
def test_reconcile(data):
 d,t=data; d.loc[0,'revenue_usd_m']+=1; assert any('reconciliation' in x for x in validate(d,t))
def test_missing(data):
 d,t=data; d.loc[0,'segment']=None; assert validate(d,t)
def test_negative(data):
 d,t=data; d.loc[0,'operating_income_usd_m']=-1; assert validate(d,t)
def test_metric(data):
 d,_=data; a=transform(d); row=a[(a.fiscal_year==2025)&(a.segment=='Intelligent Cloud')].iloc[0]
 assert row.operating_margin_pct==pytest.approx(44589/106265*100)
 assert row.revenue_yoy_pct==pytest.approx((106265/87464-1)*100)
def test_first_year_no_yoy(data):
 d,_=data; assert transform(d).query('fiscal_year == 2023').revenue_yoy_pct.isna().all()
