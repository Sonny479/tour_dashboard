import streamlit as st
from utils.processing import get_dashboard_data
from components.charts import render_insight_card, plot_market_share_bar

st.set_page_config(page_title="지역별 심층 분석", layout="wide")

st.title("📍 지역별 시장 점유율 및 지지선")

df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    render_insight_card("지역별 시장 분석", """
    - 발리는 현재 동남아 노선 회복과 맞물려 **역대 최고 점유율**을 기록 중입니다.
    - 하와이는 가족 여행객 유입으로 신혼여행 전용 비중이 선행 지표 대비 소폭 하락했습니다.
    - 몰디브는 계절적 요인(우기/건기)에 영향을 크게 받으며 11월~3월 사이 검색량이 집중됩니다.
    """)
    
    fig = plot_market_share_bar(df, "목적지별 검색 시장 점유율 (평균)")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("데이터를 불러올 수 없습니다.")
