<<<<<<< HEAD
# tour_dashboard
tour_dashboard
=======
# ✈️ 신혼여행지 트렌드 분석 프리미엄 대시보드

네이버 데이터랩 API를 활용하여 하와이, 몰디브, 발리의 검색 트렌드를 분석하는 Streamlit 기반 멀티페이지 애플리케이션입니다.

## 🌟 주요 기능
- **멀티페이지 리포트**: 8개의 테마별 상세 분석 페이지 제공.
- **실시간 API 연동**: 네이버 데이터랩 검색어 트렌드 API를 통한 최신 데이터 수집.
- **샘플 데이터 모드**: API 연동 없이도 대시보드 기능을 확인할 수 있는 토글 제공.
- **고급 시각화**: Plotly를 활용한 인터랙티브 차트 및 인사이트 카드.
- **데이터 필터링**: 기간, 지역, 연령대별 맞춤형 분석 가능.

## 🛠️ 설치 및 실행 방법

### 1. 가상환경 생성 및 패키지 설치
```bash
# uv 사용 시
uv venv
source .venv/Scripts/activate # Windows
uv pip install -r requirements.txt
```

### 2. 환경 변수 설정
`.env` 파일에 네이버 API 클라이언트 정보를 입력합니다.
```env
NAVER_CLIENT_ID=your_id
NAVER_CLIENT_SECRET=your_secret
```

### 3. 대시보드 실행
```bash
streamlit run app.py
```

## 📂 프로젝트 구조
- `app.py`: 메인 엔트리 및 개요 페이지
- `pages/`: 01~08 상세 분석 리포트 페이지
- `services/`: 네이버 API 통신 모듈
- `utils/`: 데이터 전처리 및 통계 계산 로직
- `components/`: 재사용 가능한 시각화 컴포넌트
- `data/`: 수집된 데이터 저장소
- `images/`: 정적 리포트 이미지
>>>>>>> a27296f (Remove embedded repo folder)
