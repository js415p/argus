# Argus - Autonomous Research Intelligence System

자율 연구 지능 시스템 Argus는 사용자가 Goal을 제시하면, 시스템이 스스로 조사 전략을 수립하고 여러 출처에서 Evidence를 수집하여 신뢰도 높은 결론을 도출합니다.

## Features

- **Goal-Explicit**: Goal이 모호하면 명확화 질문 생성
- **Autonomous Strategy**: 조사 전략을 자율적으로 수립
- **Evidence First**: 모든 결론은 Evidence에서 시작
- **Multiple Sources**: 다양한 소스에서 Evidence 수집
- **Evidence Hierarchy**: 출처 유형별 신뢰도 가중치
- **Opposition Required**: 반대 의견 적극적 탐색
- **Confidence Gate**: 신뢰도 미달 시 결론 보류

## Installation

```bash
# 가상 환경 생성
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 의존성 설치
pip install -r requirements.txt
```

## Usage

```bash
# 기본 사용법
python -m argus.cli goal --title "2026년 한국 AI 규제 현황" --description "한국의 AI 규제 현황과 전망을 조사해주세요"

# 전체 파이프라인 실행
python -m argus.cli full --title "AI 규제 현황" --description "AI 규제에 대해 조사해줘"

# 소스 선호도 지정
python -m argus.cli full --title "AI 규제" --description "조사해줘" --prefer-sources government --exclude-sources reddit
```

## Project Structure

```
src/argus/
├── __init__.py
├── cli.py              # CLI 진입점
├── config.py           # 설정 관리
├── database.py         # SQLite 데이터베이스
├── errors.py           # 에러 클래스
├── logger.py           # 로깅
├── core/
│   ├── engine.py       # 연구 엔진
│   ├── goal.py         # Goal 처리
│   └── planner.py      # 조사 전략
├── evidence/
│   ├── collector.py    # Evidence 수집
│   ├── evaluator.py    # Evidence 평가
│   └── sources/
│       ├── web.py      # 웹 스크래핑
│       ├── api.py      # API 통합
│       └── registry.py # 소스 레지스트리
├── analysis/
│   ├── conflict.py     # 충돌 감지
│   ├── confidence.py   # 신뢰도 평가
│   └── gap.py          # Knowledge Gap 탐지
├── experts/
│   └── registry.py     # 전문가 레지스트리
├── report/
│   └── generator.py    # 보고서 생성
└── models/
    ├── goal.py
    ├── evidence.py
    ├── report.py
    └── expert.py
```

## Configuration

`.env` 파일을 생성하여 설정:

```
OPENAI_API_KEY=your-api-key-here
DB_PATH=data/argus.db
LOG_LEVEL=INFO
```

## License

MIT
