import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import pandas as pd
import os

def render_insight_card(title, contents):
    """표준 카드 템플릿"""
    st.markdown(f"""
    <div style="background-color: #f1f3f6; padding: 20px; border-left: 5px solid #007bff; border-radius: 5px; margin: 10px 0;">
        <h4 style="margin-top: 0; color: #007bff;">💡 {title}</h4>
        <div style="color: #333; line-height: 1.6;">
            {contents}
        </div>
    </div>
    """, unsafe_allow_html=True)

def plot_trend_line(df, title="검색 트렌드 추이"):
    """시계열 라인 차트"""
    if df is None or df.empty or 'period' not in df.columns: return None
    
    fig = px.line(df, x='period', y='ratio', color='group', 
                  title=title,
                  labels={'ratio': '검색량', 'period': '기간'},
                  template="plotly_white")
    return fig

def plot_age_share_bar(df, title="연령대별 점유율"):
    """간이 바 차트 (상세 분석용)"""
    if df is None or df.empty: return None
    
    # 평균 지표로 요약
    summary = df.groupby('group')['ratio'].mean().reset_index()
    fig = px.bar(summary, x='group', y='ratio', color='group', 
                 title=title, template="plotly_white",
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    return fig

def plot_price_range_chart(df, title="가격 민감도 분석"):
    """레이더 차트 시뮬레이션"""
    categories = ['Economy', 'Value', 'Premium', 'Luxury']
    fig = go.Figure()
    
    destinations = ['Bali', 'Hawaii', 'Maldives']
    for d in destinations:
        # 가상 데이터
        r_vals = np.random.randint(40, 100, size=4) if 'np' in globals() else [50, 60, 70, 80]
        fig.add_trace(go.Scatterpolar(r=list(r_vals)+[r_vals[0]], theta=categories+[categories[0]], fill='toself', name=d))

    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), showlegend=True, title=title)
    return fig

def plot_market_share_bar(df, title="시장 점유율"):
    """파이 차트"""
    if df is None or df.empty: return None
    share = df.groupby('group')['ratio'].mean().reset_index()
    fig = px.pie(share, values='ratio', names='group', title=title, hole=0.3)
    return fig

def plot_positioning_map(df, title="포지셔닝 맵"):
    """버블 차트"""
    data = {'Region': ['Bali', 'Hawaii', 'Maldives'], 'Activity': [85, 65, 25], 'Price': [45, 75, 95], 'Pop': [100, 80, 60]}
    pdf = pd.DataFrame(data)
    fig = px.scatter(pdf, x='Activity', y='Price', size='Pop', color='Region', text='Region', title=title)
    fig.update_traces(textposition='top center')
    return fig

def plot_sentiment_chart(sentiment_data):
    """감성 바 차트"""
    pdata = []
    for reg, vals in sentiment_data.items():
        for i, s in enumerate(["Positive", "Neutral", "Negative"]):
            pdata.append({"Region": reg, "Sentiment": s, "Value": vals[i]})
    sdf = pd.DataFrame(pdata)
    return px.bar(sdf, x='Region', y='Value', color='Sentiment', barmode='group')

import numpy as np # 레이더 차트용
