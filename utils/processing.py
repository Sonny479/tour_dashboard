import pandas as pd
import numpy as np
import streamlit as st
from services.naver_datalab import NaverDataLabAPI

def process_honeymoon_data(df):
    """검색 데이터 전처리 및 파생 변수 생성"""
    if df is None or df.empty:
        return None
    
    # 컬럼 정리
    if '날짜' in df.columns:
        df['period'] = pd.to_datetime(df['날짜'])
    elif 'period' in df.columns:
        df['period'] = pd.to_datetime(df['period'])
    
    # 'ratio' 컬럼이 없으면 '검색량'에서 복사
    if 'ratio' not in df.columns and '검색량' in df.columns:
        df['ratio'] = df['검색량']
    elif 'ratio' not in df.columns:
        # 둘 다 없으면 기본값 0
        df['ratio'] = 0

    # 파생 변수
    df['year'] = df['period'].dt.year
    df['month'] = df['period'].dt.month
    df['quarter'] = df['period'].dt.quarter.map({1: '1Q', 2: '2Q', 3: '3Q', 4: '4Q'})
    
    def get_season(m):
        if m in [3, 4, 5]: return '봄'
        elif m in [6, 7, 8]: return '여름'
        elif m in [9, 10, 11]: return '가을'
        else: return '겨울'
    df['season'] = df['month'].apply(get_season)
    
    return df

@st.cache_data
def get_dashboard_data(start_date, end_date, selected_ages, use_sample=False):
    """통합 데이터 로딩 함수 (순환 참조 없음)"""
    if use_sample:
        return generate_sample_data()
    else:
        api = NaverDataLabAPI()
        keyword_groups = [
            {"groupName": "Bali", "keywords": ["발리", "발리 신혼여행"]},
            {"groupName": "Hawaii", "keywords": ["하와이", "하와이 신혼여행"]},
            {"groupName": "Maldives", "keywords": ["몰디브", "몰디브 신혼여행"]}
        ]
        
        # 시작/종료일 처리
        s_date = start_date.strftime("%Y-%m-%d") if hasattr(start_date, 'strftime') else "2024-01-01"
        e_date = end_date.strftime("%Y-%m-%d") if hasattr(end_date, 'strftime') else "2024-12-31"
        
        json_res = api.get_search_trend(
            keyword_groups=keyword_groups,
            start_date=s_date,
            end_date=e_date,
            ages=selected_ages
        )
        
        if json_res:
            df = api.json_to_dataframe(json_res)
            return process_honeymoon_data(df)
        else:
            # API 실패 시 샘플 데이터로 폴백
            return generate_sample_data()

def generate_sample_data():
    """시연용 고품질 가상 데이터 생성"""
    date_range = pd.date_range(start='2023-01-01', end='2024-12-31', freq='MS')
    data = []
    for d in date_range:
        for region in ['Bali', 'Hawaii', 'Maldives']:
            # 지역별 차별화된 베이스라인
            base = 40 if region == 'Bali' else (35 if region == 'Hawaii' else 25)
            # 트렌드 요소 추가
            noise = np.random.randint(-5, 10)
            trend = 15 if (region == 'Bali' and d.year >= 2024) else 0
            seasonal = 5 if (region == 'Maldives' and d.month in [11, 12, 1, 2]) else 0
            
            data.append({
                'period': d, 
                'ratio': base + noise + trend + seasonal, 
                'group': region
            })
    df = pd.DataFrame(data)
    return process_honeymoon_data(df)

def calculate_yoy(df):
    """전년 대비 성장률 계산"""
    if df is None or df.empty or 'year' not in df.columns or 'ratio' not in df.columns:
        return pd.DataFrame()
    
    annual_mean = df.groupby(['year', 'group'])['ratio'].mean().unstack()
    yoy = annual_mean.pct_change() * 100
    return yoy
