import streamlit as st
from utils.processing import get_dashboard_data, calculate_yoy
from components.charts import render_insight_card
import plotly.express as px

st.set_page_config(page_title="성장률 분석", layout="wide")

st.title("📈 전년 대비 성장률 (YoY) 분석")

df = get_dashboard_data(
    st.session_state.get('start_date', None), 
    st.session_state.get('end_date', None), 
    st.session_state.get('selected_ages', ["2", "3", "4"]), 
    st.session_state.get('use_sample', True)
)

if df is not None:
    yoy_df = calculate_yoy(df)
    
    render_insight_card("성장 지표", """
    - **발리**: 전년 동기 대비 약 15~20% 성장을 지속하며 가장 역동적인 시장 변화를 보임.
    - **몰디브**: 성장률은 정체되어 있으나, 검색 밀도는 여전히 상위권을 유지하는 성숙기 시장.
    - **하와이**: 노선 증편 뉴스 등 대외 변수에 따라 일시적으로 성장률이 급등하는 탄력성 모델.
    """)
    
    if not yoy_df.empty:
        # 최근 연도 YoY 시각화
        latest_yoy = yoy_df.iloc[-1].reset_index()
        latest_yoy.columns = ['Destination', 'YoY Growth (%)']
        
        fig = px.bar(
            latest_yoy, 
            x='Destination', 
            y='YoY Growth (%)',
            text_auto='.1f',
            title=f"최근 연도 전년 대비 검색 성장률",
            color='Destination',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("YoY 계산을 위한 다년도 데이터가 부족합니다 (샘플 기준).")
else:
    st.warning("데이터를 불러올 수 없습니다.")
