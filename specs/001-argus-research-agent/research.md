# Research: Argus Research Intelligence Agent

**Date**: 2026-07-24
**Phase**: 0 - Outline & Research

## NEEDS CLARIFICATION 분석

spec.md에서 명확화가 필요한 사항이 없음. 모든 요구사항이 명확하게 정의됨.

## 기술 선택 상세 연구

### 1. 웹 스크래핑 접근법

**Decision**: BeautifulSoup4 + requests 기반 스크래핑

**Rationale**:
- MVP에서는 단순한 HTML 파싱이 충분
- JavaScript 렌더링이 필요한 경우 httpx + playwright 고려
- 초기 단계에서는 Google 검색 결과 파싱에 집중

**Alternatives considered**:
- Scrapy: 과도한 기능, 학습 곡선 높음
- Selenium: 브라우저 필요, 무거움
- Playwright: JavaScript 렌더링 필요시에만 도입

### 2. LLM 통합 전략

**Decision**: OpenAI API + 프롬프트 엔지니어링

**Rationale**:
- Goal 해석, Evidence 분석, 보고서 생성에 LLM 활용
- 프롬프트 템플릿으로 재사용성 확보
- 비용 효율적인 모델 선택 (gpt-4o-mini)

**Alternatives considered**:
- Anthropic Claude: 비슷한 기능이지만 OpenAI가 더 안정적
- 로컬 모델: GPU 필요, MVP에서는 비효율적
- 자체 모델 학습: 시간과 비용 과다

### 3. 데이터 모델링

**Decision**: Pydantic 모델 + SQLite

**Rationale**:
- Pydantic으로 타입 안전성 확보
- SQLite로 간단한 persistence
- 추후 PostgreSQL로 마이그레이션 용이

**Alternatives considered**:
- SQLAlchemy: MVP에서는 오버헤드
- MongoDB: 관계형 데이터에 적합하지 않음
- 파일 기반 저장: 동시성 문제

### 4. 비동기 처리

**Decision**: asyncio + httpx

**Rationale**:
- 동시 Evidence 수집으로 성능 향상
- Python 내장 라이브러리로 의존성 최소화
- 간단한 태스크 관리

**Alternatives considered**:
- threading: GIL 문제, 복잡한 동기화
- Celery: 인프라 과다, MVP에서는 불필요
- multiprocessing: 오버헤드

### 5. CLI 인터페이스

**Decision**: click 기반 CLI

**Rationale**:
- 간단하고 직관적인 인터페이스
- 명령줄 인수 처리 용이
- Python 표준 라이브러리 argparse 대비 더 풍부한 기능

**Alternatives considered**:
- argparse: 기능 부족
- typer: 더 현대적이지만 click으로 충분
- GUI: MVP에서는 불필요

### 6. 설정 관리

**Decision**: pydantic-settings + .env 파일

**Rationale**:
- 타입 안전한 설정
- 환경 변수와 .env 파일 지원
- 검증 자동화

**Alternatives considered**:
- yaml/toml만: 검증 부족
- configparser: 오래된 방식
- 환경 변수만: 관리 어려움

## 통합 패턴 연구

### Evidence 수집 파이프라인

```
Goal 입력 → 검색 쿼리 생성 → 소스별 수집 → Evidence 통합 → 평가
```

**핵심 고려사항**:
- 각 소스의 rate limiting 처리
- 에러 핸들링 및 재시도 로직
- Evidence 표준화 (출처, 내용, 메타데이터)

### 신뢰도 평가 알고리즘

```
출처 유형 가중치 × 최신성 × 객관성 × 독립성 = 신뢰도 점수
```

**가중치 기준**:
- Government Data: 1.0
- Academic Papers: 0.9
- Industry Reports: 0.8
- Expert Analysis: 0.7
- Community Discussions: 0.5
- News Articles: 0.6

### Knowledge Gap 탐지

```
Goal 분석 → 필요한 정보 유형 식별 → 수집된 Evidence 비교 → 부족한 부분 탐지
```

**탐지 기준**:
- 주요 주제별 Evidence 부족
- 출처 유형 불균형
- 최신 정보 부족
- 반대 의견 부족

## 보안 고려사항

1. **API 키 관리**: 환경 변수 저장, 코드베이스에 하드코딩 금지
2. **데이터 수집**: robots.txt 준수, 적절한 요청 간격
3. **사용자 데이터**: 최소한의 데이터 수집, 로컬 저장
4. **LLM 사용**: 프롬프트에 민감한 정보 포함 금지

## 성능 최적화 전략

1. **캐싱**: 동일 쿼리 결과 캐싱 (추후 도입)
2. **병렬 처리**: asyncio로 동시 Evidence 수집
3. **배치 처리**: LLM API 호출 배치 처리
4. **메모리 관리**: 대용량 Evidence 스트리밍 처리

## 테스트 전략

1. **단위 테스트**: 각 모듈 독립 테스트
2. **통합 테스트**: Evidence 수집 파이프라인 테스트
3. **계약 테스트**: 외부 API 인터페이스 테스트
4. **성능 테스트**: 동시 수집 성능 측정

## 결론

MVP에서는 단순함과 유지보수성을 우선시한다. 모든 기능은 단일 Python 프로젝트로 구현하고, 필요한 경우에만 새로운 컴포넌트를 추가한다. 핵심은 Goal → Evidence → Conclusion 파이프라인의 정확성과 신뢰성이다.
