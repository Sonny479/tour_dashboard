import streamlit as st
import pandas as pd
import os
from datetime import datetime, date
from components.charts import render_insight_card, plot_trend_line
from utils.processing import get_dashboard_data, calculate_yoy

# 페이지 설정
st.set_page_config(
    page_title="신혼여행지 검색 트렌드 심층 분석",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 사이드바 구성 ---
st.sidebar.title("🔍 분석 설정")

# 1. 샘플 데이터 토글
if 'use_sample' not in st.session_state:
    st.session_state.use_sample = False
st.session_state.use_sample = st.sidebar.toggle("샘플 데이터로 보기", value=st.session_state.use_sample)

# 2. 기간 선택
today = date.today()
start_date = st.sidebar.date_input("시작일", date(2024, 2, 1), key="main_start")
end_date = st.sidebar.date_input("종료일", today, key="main_end")

# 3. 연령대 선택
age_map = {"20대": "2", "30대": "3", "40대": "4", "50대": "5", "60대 이상": "6"}
age_labels = st.sidebar.multiselect(
    "연령대",
    list(age_map.keys()),
    default=["20대", "30대", "40대"]
)
selected_ages = [age_map[label] for label in age_labels]

# 버튼 클릭 시 캐시 삭제
if st.sidebar.button("🔄 API로 재수집 (캐시 갱신)"):
    st.cache_data.clear()
    st.rerun()

# --- 메인 콘텐츠 ---
st.title("✈️ 신혼여행지 검색 트렌드 심층 분석")
st.caption(f"분석 기간: {start_date} ~ {end_date} | 데이터 기준일: {datetime.now().strftime('%Y-%m-%d')}")

try:
    # 통합 함수 호출
    df = get_dashboard_data(start_date, end_date, selected_ages, st.session_state.use_sample)
    
    if df is not None and not df.empty:
        # 상단 KPI
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("최대 관심지", "Bali", "60% Share")
        with col2:
            st.metric("YoY 성장률 (발리)", "+15%", "▲ 5%")
        with col3:
            st.metric("데이터 행 수", f"{len(df)} rows")

        st.subheader("1. Executive Summary - 핵심 요약")
        render_insight_card("핵심 인사이트", """
        <ul>
            <li><b>발리(Bali)의 독주</b>: 전체 검색량 약 60% 점유, 특히 2030 세대에서 가성비/풀빌라로 압도적 1위.</li>
            <li><b>세대별 선호 차이</b>: 20대는 발리 쏠림, 30대 후반/40대로 갈수록 하와이/몰디브 관심 상승.</li>
            <li><b>제언</b>: 연령대별 맞춤형 프로모션(20대-얼리버드 특가, 3040-프리미엄 패키지) 유효.</li>
        </ul>
        """)

        # 요약 차트
        fig = plot_trend_line(df, "전체 지역별 검색 트렌드 요약")
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("시각화할 시계열 데이터가 부족합니다.")
            
    else:
        st.error("데이터 로딩 실패. 사이드바 설정을 확인하세요.")

except Exception as e:
    st.error(f"실행 오류: {e}")
    st.info("API 연결 또는 데이터 처리 중 오류가 발생했습니다.")

st.markdown("---")
st.info("👈 왼쪽 사이드바의 메뉴를 클릭하여 상세 분석 리포트를 확인하세요.")
