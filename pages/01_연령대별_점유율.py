import streamlit as st
from utils.processing import get_dashboard_data
from components.charts import render_insight_card, plot_age_share_bar

st.set_page_config(page_title="연령대별 점유율 분석", layout="wide")

st.title("📊 연령대별 점유율 분석")

# 데이터 로드
df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    st.subheader("연령대별 선호도 요약")
    render_insight_card("연령대별 분석 결과", """
    - **20대**: 발리(Bali) 선호도가 70% 이상으로 압도적. SNS 핫플레이스 및 가성비 풀빌라 영향.
    - **30대**: 발리와 하와이가 경합. 액티비티와 쇼핑을 동시에 즐기려는 성향.
    - **40대 이상**: 몰디브와 하와이 비중 상승. 조용한 휴양과 프리미엄 서비스를 중시.
    """)
    
    fig = plot_age_share_bar(df, "주요 목적지별 연령대 점유율")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("데이터를 불러올 수 없습니다.")
