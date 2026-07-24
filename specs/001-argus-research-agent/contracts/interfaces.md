# Interface Contracts: Argus Research Intelligence Agent

**Date**: 2026-07-24
**Phase**: 1 - Design & Contracts

## 개요

Argus 시스템의 핵심 인터페이스 계약을 정의한다. 모든 인터페이스는 Pydantic 모델을 사용하여 타입 안전성을 보장한다.

## 1. GoalProcessor 인터페이스

Goal을 처리하고 명확화하는 모듈

```python
from typing import Protocol
from pydantic import BaseModel

class GoalInput(BaseModel):
    """Goal 입력 데이터"""
    title: str
    description: str
    constraints: list[str] = []
    preferences: dict = {}

class GoalOutput(BaseModel):
    """Goal 처리 결과"""
    goal_id: str
    status: str  # "active" or "clarifying"
    clarification_questions: list[str] = []
    research_plan: dict | None = None

class GoalProcessor(Protocol):
    """Goal 처리 프로토콜"""
    
    def process(self, input: GoalInput) -> GoalOutput:
        """
        Goal을 처리한다.
        
        Args:
            input: 사용자가 제시한 Goal
            
        Returns:
            GoalOutput: 처리 결과
            
        Raises:
            ValueError: Goal이 유효하지 않은 경우
        """
        ...
    
    def is_ambiguous(self, goal: GoalInput) -> bool:
        """
        Goal이 모호한지 판단한다.
        
        Args:
            goal: 검사할 Goal
            
        Returns:
            bool: 모호하면 True
        """
        ...
    
    def generate_clarification(self, goal: GoalInput) -> list[str]:
        """
        명확화 질문을 생성한다.
        
        Args:
            goal: 명확화가 필요한 Goal
            
        Returns:
            list[str]: 명확화 질문 목록
        """
        ...
```

## 2. ResearchPlanner 인터페이스

조사 전략을 수립하는 모듈

```python
class ResearchPlanInput(BaseModel):
    """조사 전략 입력"""
    goal_id: str
    goal_description: str
    constraints: list[str] = []
    preferences: dict = {}

class ResearchPlanOutput(BaseModel):
    """조사 전략 출력"""
    plan_id: str
    search_queries: list[str]
    target_sources: list[str]
    strategy: str
    estimated_duration: int  # 분

class ResearchPlanner(Protocol):
    """조사 전략 수립 프로토콜"""
    
    def create_plan(self, input: ResearchPlanInput) -> ResearchPlanOutput:
        """
        조사 전략을 수립한다.
        
        Args:
            input: Goal 정보
            
        Returns:
            ResearchPlanOutput: 조사 전략
        """
        ...
    
    def generate_search_queries(self, goal: str) -> list[str]:
        """
        검색 쿼리를 생성한다.
        
        Args:
            goal: 연구 목표
            
        Returns:
            list[str]: 검색 쿼리 목록
        """
        ...
    
    def select_sources(self, goal: str, preferences: dict) -> list[str]:
        """
        대상 소스를 선택한다.
        
        Args:
            goal: 연구 목표
            preferences: 사용자 선호도
            
        Returns:
            list[str]: 선택된 소스 유형 목록
        """
        ...
```

## 3. EvidenceCollector 인터페이스

Evidence를 수집하는 모듈

```python
class CollectionRequest(BaseModel):
    """Evidence 수집 요청"""
    goal_id: str
    search_queries: list[str]
    target_sources: list[str]
    max_results_per_source: int = 10

class EvidenceItem(BaseModel):
    """수집된 Evidence"""
    id: str
    source_type: str
    source_name: str
    source_url: str | None
    content: str
    metadata: dict
    collected_at: str  # ISO 형식

class CollectionResult(BaseModel):
    """Evidence 수집 결과"""
    request_id: str
    evidence_list: list[EvidenceItem]
    sources_used: list[str]
    total_collected: int
    errors: list[dict] = []

class EvidenceCollector(Protocol):
    """Evidence 수집 프로토콜"""
    
    def collect(self, request: CollectionRequest) -> CollectionResult:
        """
        Evidence를 수집한다.
        
        Args:
            request: 수집 요청
            
        Returns:
            CollectionResult: 수집 결과
        """
        ...
    
    def collect_from_source(self, query: str, source_type: str) -> list[EvidenceItem]:
        """
        특정 소스에서 Evidence를 수집한다.
        
        Args:
            query: 검색 쿼리
            source_type: 소스 유형
            
        Returns:
            list[EvidenceItem]: 수집된 Evidence 목록
        """
        ...
```

## 4. EvidenceEvaluator 인터페이스

Evidence를 평가하는 모듈

```python
class EvaluationRequest(BaseModel):
    """Evidence 평가 요청"""
    evidence_list: list[EvidenceItem]
    goal_description: str

class EvaluatedEvidence(BaseModel):
    """평가된 Evidence"""
    evidence: EvidenceItem
    credibility_score: float  # 0.0 ~ 1.0
    relevance_score: float    # 0.0 ~ 1.0
    freshness_score: float    # 0.0 ~ 1.0
    overall_score: float      # 0.0 ~ 1.0
    evaluation_notes: str

class EvaluationResult(BaseModel):
    """Evidence 평가 결과"""
    evaluated_evidence: list[EvaluatedEvidence]
    average_credibility: float
    source_diversity: int  # 사용된 소스 유형 수
    confidence_level: str  # "high", "medium", "low"

class EvidenceEvaluator(Protocol):
    """Evidence 평가 프로토콜"""
    
    def evaluate(self, request: EvaluationRequest) -> EvaluationResult:
        """
        Evidence를 평가한다.
        
        Args:
            request: 평가 요청
            
        Returns:
            EvaluationResult: 평가 결과
        """
        ...
    
    def calculate_credibility(self, evidence: EvidenceItem) -> float:
        """
        Evidence의 신뢰도를 계산한다.
        
        Args:
            evidence: 평가할 Evidence
            
        Returns:
            float: 신뢰도 점수 (0.0 ~ 1.0)
        """
        ...
    
    def detect_conflicts(self, evidence_list: list[EvidenceItem]) -> list[dict]:
        """
        Evidence 간 충돌을 감지한다.
        
        Args:
            evidence_list: 검사할 Evidence 목록
            
        Returns:
            list[dict]: 감지된 충돌 목록
        """
        ...
```

## 5. ReportGenerator 인터페이스

보고서를 생성하는 모듈

```python
class ReportRequest(BaseModel):
    """보고서 생성 요청"""
    goal_id: str
    goal_description: str
    evidence_list: list[EvaluatedEvidence]
    conflicts: list[dict]
    confidence_level: str

class ReportOutput(BaseModel:
    """보고서 출력"""
    report_id: str
    title: str
    summary: str
    conclusion: str
    evidence_summary: list[dict]
    conflict_analysis: list[dict]
    confidence_score: float
    recommendations: list[str]
    generated_at: str  # ISO 형식

class ReportGenerator(Protocol):
    """보고서 생성 프로토콜"""
    
    def generate(self, request: ReportRequest) -> ReportOutput:
        """
        보고서를 생성한다.
        
        Args:
            request: 보고서 생성 요청
            
        Returns:
            ReportOutput: 생성된 보고서
        """
        ...
    
    def generate_summary(self, evidence_list: list[EvaluatedEvidence]) -> str:
        """
        Evidence 요약을 생성한다.
        
        Args:
            evidence_list: 요약할 Evidence 목록
            
        Returns:
            str: 요약 텍스트
        """
        ...
    
    def generate_conclusion(self, evidence_list: list[EvaluatedEvidence], 
                           conflicts: list[dict], confidence: str) -> str:
        """
        결론을 생성한다.
        
        Args:
            evidence_list: Evidence 목록
            conflicts: 충돌 목록
            confidence: 신뢰도 수준
            
        Returns:
            str: 결론 텍스트
        """
        ...
```

## 6. ConfidenceAssessor 인터페이스

신뢰도를 평가하는 모듈

```python
class ConfidenceRequest(BaseModel):
    """신뢰도 평가 요청"""
    evidence_count: int
    source_diversity: int
    average_credibility: float
    conflicts_count: int
    goal_complexity: str  # "simple", "moderate", "complex"

class ConfidenceResult(BaseModel):
    """신뢰도 평가 결과"""
    overall_confidence: float  # 0.0 ~ 1.0
    confidence_level: str      # "high", "medium", "low"
    can_conclude: bool         # 결론 가능 여부
    recommendations: list[str]  # 추가 조사 권장사항

class ConfidenceAssessor(Protocol):
    """신뢰도 평가 프로토콜"""
    
    def assess(self, request: ConfidenceRequest) -> ConfidenceResult:
        """
        신뢰도를 평가한다.
        
        Args:
            request: 평가 요청
            
        Returns:
            ConfidenceResult: 평가 결과
        """
        ...
    
    def should_continue_research(self, confidence: float, 
                                 min_threshold: float = 0.7) -> bool:
        """
        추가 연구를 계속해야 하는지 판단한다.
        
        Args:
            confidence: 현재 신뢰도
            min_threshold: 최소 신뢰도 기준
            
        Returns:
            bool: 추가 연구가 필요하면 True
        """
        ...
```

## 에러 처리 계약

### 공통 에러 유형

```python
class ArgusError(Exception):
    """기본 Argus 에러"""
    pass

class GoalParsingError(ArgusError):
    """Goal 파싱 에러"""
    pass

class AmbiguousGoalError(ArgusError):
    """모호한 Goal 에러"""
    pass

class CollectionError(ArgusError):
    """Evidence 수집 에러"""
    pass

class SourceUnavailableError(CollectionError):
    """소스 접근 불가 에러"""
    pass

class EvaluationError(ArgusError):
    """Evidence 평가 에러"""
    pass

class LowConfidenceError(ArgusError):
    """낮은 신뢰도 에러"""
    pass
```

### 에러 응답 형식

```python
class ErrorResponse(BaseModel):
    """에러 응답"""
    error_type: str
    message: str
    details: dict | None = None
    suggestions: list[str] = []
```

## 사용 예시

```python
# Goal 처리
goal_processor = GoalProcessorImpl()
result = goal_processor.process(GoopInput(
    title="2026년 한국 AI 규제 현황",
    description="한국의 AI 규제 현황과 전망을 조사해주세요"
))

# 조사 전략 수립
planner = ResearchPlannerImpl()
plan = planner.create_plan(ResearchPlanInput(
    goal_id=result.goal_id,
    goal_description="2026년 한국 AI 규제 현황"
))

# Evidence 수집
collector = EvidenceCollectorImpl()
collection = collector.collect(CollectionRequest(
    goal_id=result.goal_id,
    search_queries=plan.search_queries,
    target_sources=plan.target_sources
))

# Evidence 평가
evaluator = EvidenceEvaluatorImpl()
evaluation = evaluator.evaluate(EvaluationRequest(
    evidence_list=collection.evidence_list,
    goal_description="2026년 한국 AI 규제 현황"
))

# 보고서 생성
generator = ReportGeneratorImpl()
report = generator.generate(ReportRequest(
    goal_id=result.goal_id,
    goal_description="2026년 한국 AI 규제 현황",
    evidence_list=evaluation.evaluated_evidence,
    conflicts=[],
    confidence_level=evaluation.confidence_level
))
```
