import streamlit as st
from utils.processing import get_dashboard_data
from components.charts import render_insight_card, plot_trend_line

st.set_page_config(page_title="시계열 및 계절성 분석", layout="wide")

st.title("⏳ 시계열 추세 및 계절성 분석")

df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    render_insight_card("시계열 통찰", """
    - **계절성**: 발리는 계절 구분이 적어 사계절 내내 꾸준한 검색량을 유지합니다.
    - **변동성**: 몰디브는 9~10월 결혼 시즌 직전에 검색량이 가장 크게 폭증하는 경향이 있습니다.
    - **장기 추세**: 최근 1년간 발리의 성장세가 가장 뚜렷하며, 하와이는 안정기에 접어들었습니다.
    """)
    
    # 전체 트렌드 다시 확인
    fig = plot_trend_line(df, "목적지별 월간 검색 트렌드 (장기)")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("데이터를 불러올 수 없습니다.")
