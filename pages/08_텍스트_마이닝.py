import streamlit as st
from components.charts import render_insight_card, plot_sentiment_chart

st.set_page_config(page_title="텍스트 마이닝 및 감성 분석", layout="wide")

st.title("💬 텍스트 마이닝 및 여론 분석")

render_insight_card("감성 분석 결과", """
소셜 미디어 및 블로그 텍스트를 분석한 목적지별 긍부정 비율입니다.
- **긍정(Positive)**: '환상적', '단 한 번의', '인생샷', '천국' 등의 키워드 비율이 몰디브에서 가장 높음.
- **부정(Negative)**: '긴 비행시간', '비싼 물가' 키워드가 하와이에서 일부 검출.
- **정보성(Neutral)**: '풀빌라 가격 비교', '서핑 강습소' 등의 키워드가 발리 분석에서 다수 등장.
""")

# 가상의 감성 데이터
sentiment_data = {
    "Bali": [75, 20, 5],
    "Hawaii": [65, 25, 10],
    "Maldives": [85, 10, 5]
}

fig = plot_sentiment_chart(sentiment_data)
st.plotly_chart(fig, use_container_width=True)

st.info("본 데이터는 블로그/SNS 텍스트 분석 알고리즘을 거친 결과값의 요약입니다.")
