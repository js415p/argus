# Implementation Plan: Argus Research Intelligence Agent

**Branch**: `001-argus-research-agent` | **Date**: 2026-07-24 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-argus-research-agent/spec.md`

## Summary

자율 연구 지능 시스템 Argus를 구현한다. 사용자가 Goal을 제시하면, 시스템이 스스로 조사 전략을 수립하고 여러 출처에서 Evidence를 수집하여 신뢰도 높은 결론을 도출한다. 핵심 원칙은 Goal-Explicit, Evidence First, Multiple Sources, Opposition Required, Confidence Gate이다.

## Technical Context

**Language/Version**: Python 3.11+

**Primary Dependencies**: 
- httpx (비동기 HTTP)
- BeautifulSoup4 (웹 스크래핑)
- pandas (데이터 처리)
- pydantic (데이터 검증)
- openai (LLM 통합)

**Storage**: SQLite

**Testing**: pytest

**Target Platform**: CLI 기반 단일 애플리케이션

**Project Type**: CLI/라이브러리 혼합

**Performance Goals**: Goal 입력 후 5분 이내 조사 전략 수립

**Constraints**: 단일 사용자, 인터넷 접근 필요

**Scale/Scope**: MVP - 단일 사용자 연구 에이전트

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| 원칙 | 상태 | 비고 |
|------|------|------|
| Goal-Explicit | ✅ 통과 | Goal 처리 모듈에서 모호성 감지 및 명확화 요청 구현 |
| Autonomous Strategy | ✅ 통과 | Research Planner에서 자율적 전략 수립 |
| Evidence First | ✅ 통과 | 모든 결론에 Evidence 출처 명시 |
| Multiple Sources | ✅ 통과 | 최소 3개 유형 출처 수집 요구 |
| Evidence Hierarchy | ✅ 통과 | 가중치 시스템 구현 |
| Opposition Required | ✅ 통과 | 반대 의견 탐색 모듈 |
| Confidence Gate | ✅ 통과 | Confidence 평가 후 결론 보류 로직 |

**게이트 결과**: 모든 원칙 충족. 위반 사항 없음.

## Project Structure

### Documentation (this feature)

```text
specs/001-argus-research-agent/
├── plan.md              # 이 파일
├── research.md          # Phase 0 출력
├── data-model.md        # Phase 1 출력
├── quickstart.md        # Phase 1 출력
├── contracts/           # Phase 1 출력
└── tasks.md             # Phase 2 출력 (/speckit.tasks 명령)
```

### Source Code (repository root)

```text
src/
├── argus/
│   ├── __init__.py
│   ├── cli.py              # CLI 진입점
│   ├── config.py           # 설정 관리
│   ├── core/
│   │   ├── __init__.py
│   │   ├── engine.py       # 연구 엔진 (메인 오케스트레이터)
│   │   ├── goal.py         # Goal 처리 및 명확화
│   │   └── planner.py      # 조사 전략 수립
│   ├── evidence/
│   │   ├── __init__.py
│   │   ├── collector.py    # Evidence 수집
│   │   ├── evaluator.py    # Evidence 평가 및 가중치
│   │   └── sources/        # 소스별 수집기
│   │       ├── web.py      # 웹 스크래핑
│   │       └── api.py      # API 통합
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── conflict.py     # 충돌 감지
│   │   ├── confidence.py   # 신뢰도 평가
│   │   └── gap.py          # Knowledge Gap 탐지
│   ├── experts/
│   │   ├── __init__.py
│   │   └── registry.py     # 전문가 레지스트리
│   ├── report/
│   │   ├── __init__.py
│   │   └── generator.py    # 보고서 생성
│   └── models/
│       ├── __init__.py
│       ├── goal.py         # Goal 모델
│       ├── evidence.py     # Evidence 모델
│       └── report.py       # Report 모델
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
└── data/
    └── experts.db          # SQLite 전문가 데이터베이스
```

**Structure Decision**: 단일 프로젝트 구조 채택. MVP 단계에서는 복잡한 분산 시스템이 필요하지 않다. 단일 Python 패키지로 모든 기능을 구현하고, 필요시 추후 분리할 수 있다.

## Complexity Tracking

> 위반 사항 없음. 모든 원칙 충족.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| 없음 | - | - |

## 기술 선택 상세 분석

### 왜 Python인가?

**이유**:
- AI/ML 생태계에서 가장 성숙한 언어
- 웹 스크래핑, API 통합, 데이터 처리 라이브러리가 풍부
- 빠른 프로토타이핑 가능
- 유지보수성과 가독성 우수

**왜 다른 언어가 아닌가?**
- JavaScript/TypeScript: AI/ML 생태계가 덜 성숙
- Rust: MVP에서는 과도한 복잡성, 개발 속도 느림
- Java: 보일러플레이트 많음, Python 대비 개발 속도 느림

### 왜 httpx인가?

**이유**:
- 비동기 HTTP 지원으로 동시 Evidence 수집 가능
- 현대적인 API 설계
- requests와 유사한 사용법

**왜 requests가 아닌가?**
- 동기 방식으로 동시 처리 불가
- 대량의 Evidence 수집 시 성능 문제

**왜 aiohttp가 아닌가?**
- 설정이 더 복잡
- MVP에서는 httpx로 충분

### 왜 BeautifulSoup4인가?

**이유**:
- 단순하고 가벼운 웹 스크래핑 라이브러리
- 빠른 개발 속도
- 충분한 기능 제공

**왜 Scrapy가 아닌가?**
- 과도한 기능, MVP에서는 필요하지 않음
- 설정 복잡
- 단일 사용자 환경에서는 과잉

**왜 Selenium이 아닌가?**
- 브라우저 필요, 무거움
- JavaScript 렌더링이 필요한 경우에만 사용

### 왜 SQLite인가?

**이유**:
- 별도 설정 불필요
- 파일 기반으로 간단한 배포
- 단일 사용자 MVP에 충분한 성능

**왜 PostgreSQL이 아닌가?**
- MVP에서는 과도한 인프라
- 설정 및 유지보수 복잡
- 단일 사용자에게는 불필요한 기능

**왜 Redis가 필요한가?**
- 현재 MVP에서는 필요하지 않음
- 캐싱이 필요한 경우 추후 도입 가능

### 왜 OpenAI API인가?

**이유**:
- 가장 성숙하고 잘 문서화된 LLM API
- 다양한 모델 선택 가능
- 안정적인 서비스

**왜 Anthropic이 아닌가?**
- 비슷한 기능이지만 생태계가 덜 넓음
- MVP에서는 OpenAI가 더 안정적

**왜 로컬 모델이 아닌가?**
- GPU 필요, 설정 복잡
- MVP에서는 API 사용이 더 효율적

### 왜 pandas인가?

**이유**:
- 효율적인 데이터 조작
- 친숙한 API
- 다양한 데이터 형식 지원

**왜 polars가 아닌가?**
- 생태계가 덜 성숙
- MVP에서는 pandas로 충분

### 왜 pydantic인가?

**이유**:
- 타입 안전한 데이터 검증
- 설정 관리 용이
- JSON 직렬화/역직렬화 자동 지원

### 왜 asyncio인가?

**이유**:
- 동시 Evidence 수집에 적합
- Python 내장 라이브러리
- 외부 의존성 없음

**왜 threading이 아닌가?**
- GIL 제한으로 실제 병렬 처리 어려움
- 더 복잡한 동기화 필요

**왜 Celery가 아닌가?**
- MVP에서는 과도한 인프라
- 단일 프로세스로 충분

## 구현 단계

### Phase 1: 필수 기능 (MVP)

**목표**: 기본적인 연구 에이전트 동작

1. **Goal 처리 모듈**
   - Goal 입력 받기
   - 모호성 감지
   - 명확화 질문 생성

2. **기본 Evidence 수집**
   - 웹 스크래핑 (Google 검색 결과)
   - 단일 소스 Evidence 수집

3. **기본 Evidence 평가**
   - 출처 유형 기반 가중치
   - 단순 신뢰도 계산

4. **기본 보고서 생성**
   - Evidence 목록 포함
   - 결론과 근거 제시

**성공 기준**:
- Goal 입력 → 조사 전략 수립 → Evidence 수집 → 보고서 생성 파이프라인 동작
- 최소 1개 소스에서 Evidence 수집 가능

### Phase 2: 향상된 기능

**목표**: 다중 소스, 충돌 감지, 신뢰도 평가

1. **다중 소스 Evidence 수집**
   - 웹 스크래핑 + API 통합
   - 최소 3개 유형 출처 수집

2. **Evidence 계층 시스템**
   - 출처 유형별 가중치
   - 최신성, 객관성 평가

3. **충돌 감지**
   - 상반된 의견 탐색
   - 반대 의견 분석

4. **사용자 선호도**
   - 소스 우선/제외 지시
   - 전문가 우선 지시

**성공 기준**:
- 3개 이상 유형 출처에서 Evidence 수집
- 충돌 의견 감지 및 분석

### Phase 3: 확장 기능

**목표**: 전문가 레지스트리, Knowledge Gap 탐지

1. **동적 전문가 레지스트리**
   - 분야별 전문가 관리
   - 영향력, 인용도 기반 평가

2. **Knowledge Gap 탐지**
   - 부족한 정보 자동 감지
   - 추가 탐색 수행

3. **고급 신뢰도 평가**
   - 복합 신뢰도 점수
   - 결론 보류 로직

**성공 기준**:
- 전문가 목록 동적 갱신
- Knowledge Gap 자동 감지 및 추가 탐색

## 위험 요소 및 완화 방안

| 위험 | 영향 | 완화 방안 |
|------|------|----------|
| 외부 API 비용 | 높음 | OpenAI API 사용량 제한, 캐싱 도입 |
| 웹 스크래핑 차단 | 중간 | User-Agent 로테이션, 요청 간격 조절 |
| LLM 환각 | 높음 | Evidence 기반 검증, Confidence 게이트 |
| 인터넷 접근 불가 | 중간 | 오프라인 모드 (제한적 기능) |

## 성공 기술 지표

- Goal 입력 후 5분 이내 조사 전략 수립
- 최소 3개 유형 출처에서 Evidence 수집
- Evidence 90% 이상 검증 가능
- 반대 의견 100% 분석
- Confidence 미달 시 100% 보류
