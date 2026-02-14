import streamlit as st
import pandas as pd
from utils.processing import get_dashboard_data
from components.charts import render_insight_card

st.set_page_config(page_title="테마 키워드 분석", layout="wide")

st.title("🏷️ 테마별 키워드 트렌드")

render_insight_card("테마 분석 중점 사항", """
데이터랩 키워드 분석 결과를 기반으로 한 주요 테마 분포입니다.
- **휴양/럭셔리**: 몰디브(85%), 발리(40%)
- **액티비티/서핑**: 발리(65%), 하와이(45%)
- **쇼핑/관광**: 하와이(90%), 발리(20%)
""")

# 워드클라우드나 바 차트로 대체 가능하지만 여기서는 표로 요약
data = {
    "테마": ["휴양", "액티비티", "쇼핑", "가성비", "럭셔리"],
    "발리": ["상", "상", "중", "상", "중"],
    "하와이": ["중", "상", "상", "하", "상"],
    "몰디브": ["최상", "하", "하", "최하", "최상"]
}
st.table(pd.DataFrame(data))

st.info("실제 키워드 세부 트렌드는 네이버 API 연동 시 실시간으로 반영됩니다.")
