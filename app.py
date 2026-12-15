from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from src.pipeline import run, RAW, PROCESSED

st.set_page_config(page_title='Microsoft | Decision Analytics',page_icon='◈',layout='wide')
st.markdown('''<style>
.stApp{background:#091321;color:#ecf3ff} [data-testid="stSidebar"]{background:#101e30}
.block-container{padding-top:2rem;max-width:1440px} h1,h2,h3{color:#f2f7ff} [data-testid="stMetric"]{background:#132238;border:1px solid #243b57;padding:18px;border-radius:14px}
.badge{color:#79e7c0;font-size:13px;letter-spacing:.1em;font-weight:700}.sub{color:#a7bdd4;font-size:15px;line-height:1.8}
</style>''',unsafe_allow_html=True)
st.markdown('<div class="badge">◈ &nbsp; DECISION INTELLIGENCE / PUBLIC DATA CASE STUDY</div>',unsafe_allow_html=True)
st.title('Microsoft | Business Performance')
st.markdown('<div class="sub">An independent, public-data case study · Fiscal years 2023–2025 · USD millions</div>',unsafe_allow_html=True)
try:
    report=run()
    df=pd.read_csv(PROCESSED/'segment_metrics.csv')
    totals=pd.read_csv(RAW/'reported_totals.csv').set_index('fiscal_year')
except Exception as e:
    st.error(f'Data quality gate failed; dashboard execution stopped: {e}'); st.stop()
segments=list(df.segment.unique())
with st.sidebar:
    st.markdown('### Analysis scope')
    year=st.selectbox('Fiscal year',sorted(df.fiscal_year.unique(),reverse=True))
    selected=st.multiselect('Business segments',segments,default=segments)
    st.markdown('---')
    st.success('Data quality and reconciliation: PASS')
    st.caption('Independent analysis, not affiliated with Microsoft. Historical snapshot; FY2026 is not included.')
    st.markdown('[Source: Microsoft Investor Relations](https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/segment-revenues)')
if not selected:
    st.warning('Select at least one business segment.'); st.stop()
cur=df[(df.fiscal_year==year)&(df.segment.isin(selected))]
prev=df[(df.fiscal_year==year-1)&(df.segment.isin(selected))]
rev=cur.revenue_usd_m.sum(); op=cur.operating_income_usd_m.sum()
growth=(rev/prev.revenue_usd_m.sum()-1)*100 if not prev.empty and prev.revenue_usd_m.sum()!=0 else None
coverage='consolidated company' if len(selected)==3 else 'selected segments'
st.markdown(f'#### Performance overview · {coverage} · FY{year}')
c1,c2,c3,c4=st.columns(4)
c1.metric('Revenue',f'${rev/1000:,.2f}B')
c2.metric('Year-over-year revenue growth',f'{growth:+.1f}%' if growth is not None else 'N/A',help='FY2022 is not included; FY2023 growth is unavailable.')
c3.metric('Operating income',f'${op/1000:,.2f}B')
c4.metric('Operating margin',f'{op/rev*100:.1f}%' if rev else 'N/A')
st.markdown('---')
left,right=st.columns([1.15,1])
color={'Productivity and Business Processes':'#49c6b0','Intelligent Cloud':'#699cff','More Personal Computing':'#e9b95c'}
layout=dict(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font_color='#cbd9eb',legend_title_text='',margin=dict(l=8,r=8,t=35,b=8))
with left:
 st.subheader('Revenue by segment')
 trend=df[df.segment.isin(selected)]
 fig=px.bar(trend,x='fiscal_year',y='revenue_usd_m',color='segment',barmode='stack',color_discrete_map=color,labels={'fiscal_year':'Fiscal year','revenue_usd_m':'USD millions','segment':'Segment'})
 fig.update_layout(**layout); fig.update_xaxes(dtick=1); st.plotly_chart(fig,use_container_width=True)
with right:
 st.subheader('Revenue and operating margin')
 fig=px.scatter(cur,x='revenue_usd_m',y='operating_margin_pct',size='operating_income_usd_m',color='segment',hover_name='segment',size_max=55,color_discrete_map=color,labels={'revenue_usd_m':'Revenue · USD millions','operating_margin_pct':'Operating margin %'})
 fig.update_layout(**layout); st.plotly_chart(fig,use_container_width=True)
st.subheader('Segment performance detail')
show=cur[['segment','revenue_usd_m','operating_income_usd_m','operating_margin_pct','revenue_yoy_pct']].copy()
show.columns=['Segment','Revenue · USD millions','Operating income · USD millions','Operating margin %','Revenue growth YoY %']
st.dataframe(show,hide_index=True,use_container_width=True,column_config={'Operating margin %':st.column_config.NumberColumn(format='%.2f%%'),'Revenue growth YoY %':st.column_config.NumberColumn(format='%.2f%%')})
st.download_button('Download selection as CSV',show.to_csv(index=False).encode('utf-8-sig'),f'microsoft_fy{year}_selection.csv','text/csv')
with st.expander('Methodology, controls and limitations'):
 st.markdown('''- Source: Microsoft FY25 Q4 segment results. Raw figures are reported in USD millions; fiscal years end June 30. Certain prior-period figures were recast by Microsoft.
- Segment sums are reconciled to Microsoft’s published revenue and operating-income totals for each year. The quality gate stops the dashboard if validation fails.
- Revenue growth = (current-year revenue / prior-year revenue − 1) × 100. Operating margin = operating income / revenue × 100. Selected segments are compared on a consistent basis.
- The dataset consists of nine aggregated segment-year observations. It does not contain customer transactions, standalone Azure revenue, product-level costs or causal evidence. Forecasting, PVM and A/B tests are excluded because the available data cannot support them.
- This is an independent historical case study, not investment advice, a Microsoft-endorsed report or a production-ready enterprise system.''')
