import streamlit as st
from utils.processing import get_dashboard_data
from components.charts import render_insight_card, plot_price_range_chart

st.set_page_config(page_title="가격 민감도 분석", layout="wide")

st.title("💰 가격 민감도 및 가성비 분석")

df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    render_insight_card("가격 인사이트", """
    - **발리**: '가성비' 키워드와 결합도가 높으며, 저가 플랫폼 및 저가 숙소에 대한 검색 비중이 높음.
    - **몰디브**: 가격보다는 '리조트 등급', '올인클루시브' 등 품질 중심 검색.
    - **하와이**: 달러 환율 변동에 따른 검색량 민감도가 가장 높게 나타남.
    """)
    
    fig = plot_price_range_chart(df, "목적지별 가격 민감도 분포")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("데이터를 불러올 수 없습니다.")
