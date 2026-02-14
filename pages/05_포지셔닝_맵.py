import streamlit as st
from utils.processing import get_dashboard_data
from components.charts import render_insight_card, plot_positioning_map

st.set_page_config(page_title="포지셔닝 맵", layout="wide")

st.title("🎯 브랜드 포지셔닝 맵")

df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    render_insight_card("포지셔닝 전략", """
    - **발리 (High Popularity, Mid Price)**: 대중적 선호도가 가장 높으며, 접근성 좋은 럭셔리를 표방.
    - **몰디브 (High Price, Mid Popularity)**: '꿈의 여행지'로서의 확고한 프리미엄 위치 고수.
    - **하와이 (High Popularity, High Activity)**: 휴양과 쇼핑/관광을 모두 잡은 다재다능한 포지션.
    """)
    
    fig = plot_positioning_map(df, "주요 목적지 포지셔닝 분석")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("데이터를 불러올 수 없습니다.")
