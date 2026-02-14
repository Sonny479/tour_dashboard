import os
import requests
import json
import pandas as pd
import streamlit as st

# dotenv 관련 유연한 처리
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class NaverDataLabAPI:
    def __init__(self):
        # 환경변수 우선, 없으면 streamlit secrets (배포용)
        self.client_id = os.getenv("NAVER_CLIENT_ID") or st.secrets.get("NAVER_CLIENT_ID", None)
        self.client_secret = os.getenv("NAVER_CLIENT_SECRET") or st.secrets.get("NAVER_CLIENT_SECRET", None)
        self.url = "https://openapi.naver.com/v1/datalab/search"

    def get_search_trend(self, keyword_groups, start_date, end_date, time_unit='month', device='', gender='', ages=None):
        """네이버 데이터랩 통합 검색어 트렌드 API 호출"""
        if not self.client_id or not self.client_secret:
            return None

        headers = {
            "X-Naver-Client-Id": self.client_id,
            "X-Naver-Client-Secret": self.client_secret,
            "Content-Type": "application/json"
        }

        body = {
            "startDate": start_date,
            "endDate": end_date,
            "timeUnit": time_unit,
            "keywordGroups": keyword_groups,
            "device": device,
            "gender": gender,
            "ages": ages if ages else []
        }

        try:
            response = requests.post(self.url, headers=headers, data=json.dumps(body))
            if response.status_code == 200:
                return response.json()
            return None
        except Exception:
            return None

    def json_to_dataframe(self, json_data):
        """API 응답 JSON을 DataFrame으로 변환"""
        if not json_data or 'results' not in json_data:
            return None

        all_data = []
        for result in json_data['results']:
            title = result['title']
            for entry in result['data']:
                entry['group'] = title
                all_data.append(entry)

        df = pd.DataFrame(all_data)
        if not df.empty:
            df['period'] = pd.to_datetime(df['period'])
            # 대시보드 표준 컬럼명 'ratio' 유지 (네이버 API 기본값)
        return df
