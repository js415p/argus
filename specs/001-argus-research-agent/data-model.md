# Data Model: Argus Research Intelligence Agent

**Date**: 2026-07-24
**Phase**: 1 - Design & Contracts

## 개요

Argus 시스템의 핵심 데이터 모델을 정의한다. 모든 모델은 Pydantic을 사용하여 타입 안전성을 보장한다.

## 핵심 엔티티

### 1. Goal

사용자가 제시한 연구 목표

```python
class Goal:
    id: str                    # 고유 식별자
    title: str                 # Goal 제목
    description: str           # 상세 설명
    constraints: List[str]     # 제약 조건
    preferences: Preferences   # 사용자 선호도
    created_at: datetime       # 생성 시간
    status: GoalStatus         # 상태 (pending, clarifying, active, completed)
```

**상태 전이**:
- pending → clarifying (모호한 경우)
- clarifying → active (명확화 완료)
- pending → active (명확한 경우)
- active → completed (연구 완료)

### 2. Evidence

조사 과정에서 수집된 정보

```python
class Evidence:
    id: str                    # 고유 식별자
    goal_id: str               # 관련 Goal ID
    source: Source             # 출처 정보
    content: str               # Evidence 내용
    metadata: EvidenceMetadata # 메타데이터
    confidence: float          # 신뢰도 (0.0 ~ 1.0)
    collected_at: datetime     # 수집 시간
    validated: bool            # 검증 여부
```

### 3. Source

Evidence의 출처

```python
class Source:
    id: str                    # 고유 식별자
    type: SourceType           # 유형 (web, government, academic, etc.)
    name: str                  # 출처 이름
    url: Optional[str]         # URL (해당 시)
    credibility: float         # 신뢰도 가중치 (0.0 ~ 1.0)
    last_updated: datetime     # 마지막 업데이트 시간
```

**출처 유형**:
- WEB: 웹사이트
- GOVERNMENT: 정부 기관
- ACADEMIC: 학술 논문
- INDUSTRY: 산업 보고서
- EXPERT: 전문가 분석
- COMMUNITY: 커뮤니티
- NEWS: 뉴스 기사
- DOCUMENT: 공식 문서

### 4. Expert

특정 분야의 전문가

```python
class Expert:
    id: str                    # 고유 식별자
    name: str                  # 이름
    field: str                 # 전문 분야
    affiliation: Optional[str] # 소속 기관
    influence: float           # 영향력 점수 (0.0 ~ 1.0)
    citation_count: int        # 인용 횟수
    recent_activity: datetime  # 최근 활동 시간
    expertise_score: float     # 전문성 점수 (0.0 ~ 1.0)
```

### 5. ResearchPlan

조사 전략

```python
class ResearchPlan:
    id: str                    # 고유 식별자
    goal_id: str               # 관련 Goal ID
    search_queries: List[str]  # 검색 쿼리 목표
    target_sources: List[SourceType]  # 대상 출처 유형
    strategy: str              # 전략 설명
    estimated_duration: int    # 예상 소요 시간 (분)
    created_at: datetime       # 생성 시간
```

### 6. Report

최종 보고서

```python
class Report:
    id: str                    # 고유 식별자
    goal_id: str               # 관련 Goal ID
    title: str                 # 보고서 제목
    summary: str               # 요약
    conclusion: str            # 결론
    evidence_list: List[Evidence]  # 사용된 Evidence 목록
    confidence_score: float    # 전체 신뢰도
    conflicts: List[Conflict]  # 충돌 분석
    generated_at: datetime     # 생성 시간
```

### 7. Conflict

의견 충돌

```python
class Conflict:
    id: str                    # 고유 식별자
    evidence_ids: List[str]    # 충돌하는 Evidence ID 목록
    topic: str                 # 충돌 주제
    description: str           # 충돌 설명
    resolution: Optional[str]  # 해결 방법 (해당 시)
```

## 관계

```
Goal 1: N Evidence
Goal 1: 1 ResearchPlan
Goal 1: 1 Report
Evidence N: 1 Source
Evidence N: N Expert ( Expert 인용 시)
Report N: N Conflict
```

## 검증 규칙

### Goal
- title: 필수, 10자 이상
- description: 필수, 50자 이상
- constraints: 선택, 각 제약조건은 비어있지 않아야 함

### Evidence
- content: 필수, 10자 이상
- confidence: 0.0 ~ 1.0
- source: 필수

### Source
- type: 필수, 유효한 SourceType
- name: 필수
- credibility: 0.0 ~ 1.0

### Expert
- name: 필수
- field: 필수
- influence: 0.0 ~ 1.0
- expertise_score: 0.0 ~ 1.0

## 데이터베이스 스키마 (SQLite)

```sql
-- Goal 테이블
CREATE TABLE goals (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    constraints TEXT,  -- JSON 배열
    preferences TEXT,  -- JSON 객체
    created_at TIMESTAMP,
    status TEXT CHECK(status IN ('pending', 'clarifying', 'active', 'completed'))
);

-- Evidence 테이블
CREATE TABLE evidence (
    id TEXT PRIMARY KEY,
    goal_id TEXT REFERENCES goals(id),
    source_id TEXT REFERENCES sources(id),
    content TEXT NOT NULL,
    metadata TEXT,  -- JSON 객체
    confidence REAL CHECK(confidence >= 0.0 AND confidence <= 1.0),
    collected_at TIMESTAMP,
    validated BOOLEAN DEFAULT FALSE
);

-- Source 테이블
CREATE TABLE sources (
    id TEXT PRIMARY KEY,
    type TEXT NOT NULL CHECK(type IN ('web', 'government', 'academic', 'industry', 'expert', 'community', 'news', 'document')),
    name TEXT NOT NULL,
    url TEXT,
    credibility REAL CHECK(credibility >= 0.0 AND credibility <= 1.0),
    last_updated TIMESTAMP
);

-- Expert 테이블
CREATE TABLE experts (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    field TEXT NOT NULL,
    affiliation TEXT,
    influence REAL CHECK(influence >= 0.0 AND influence <= 1.0),
    citation_count INTEGER DEFAULT 0,
    recent_activity TIMESTAMP,
    expertise_score REAL CHECK(expertise_score >= 0.0 AND expertise_score <= 1.0)
);

-- ResearchPlan 테이블
CREATE TABLE research_plans (
    id TEXT PRIMARY KEY,
    goal_id TEXT REFERENCES goals(id),
    search_queries TEXT,  -- JSON 배열
    target_sources TEXT,  -- JSON 배열
    strategy TEXT,
    estimated_duration INTEGER,
    created_at TIMESTAMP
);

-- Report 테이블
CREATE TABLE reports (
    id TEXT PRIMARY KEY,
    goal_id TEXT REFERENCES goals(id),
    title TEXT NOT NULL,
    summary TEXT,
    conclusion TEXT,
    confidence_score REAL CHECK(confidence_score >= 0.0 AND confidence_score <= 1.0),
    generated_at TIMESTAMP
);

-- Conflict 테이블
CREATE TABLE conflicts (
    id TEXT PRIMARY KEY,
    report_id TEXT REFERENCES reports(id),
    evidence_ids TEXT,  -- JSON 배열
    topic TEXT NOT NULL,
    description TEXT,
    resolution TEXT
);
```

## 인덱스

```sql
-- 성능 최적화 인덱스
CREATE INDEX idx_evidence_goal ON evidence(goal_id);
CREATE INDEX idx_evidence_source ON evidence(source_id);
CREATE INDEX idx_sources_type ON sources(type);
CREATE INDEX idx_experts_field ON experts(field);
CREATE INDEX idx_goals_status ON goals(status);
CREATE INDEX idx_reports_goal ON reports(goal_id);
```
