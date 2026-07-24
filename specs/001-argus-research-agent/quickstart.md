# Quickstart Validation Guide: Argus Research Intelligence Agent

**Date**: 2026-07-24
**Phase**: 1 - Design & Contracts

## 개요

Argus 시스템의 핵심 기능을 검증하는 빠른 시작 가이드이다. 각 시나리오는 독립적으로 테스트 가능하다.

## 사전 요구사항

1. Python 3.11+ 설치
2. OpenAI API 키 (환경 변수: `OPENAI_API_KEY`)
3. 인터넷 연결

## 설치

```bash
# 저장소 클론
git clone <repository-url>
cd project_argus

# 가상 환경 생성 및 활성화
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 의존성 설치
pip install -r requirements.txt
```

## 검증 시나리오 1: 기본 Goal 처리

**목적**: Goal이 명확할 때 시스템이 올바르게 동작하는지 확인

```bash
# 명령
python -m argus.cli --goal "2026년 한국 AI 규제 현황을 조사해줘"

# 예상 결과
# - 조사 전략이 수립됨
# - 검색 쿼리가 생성됨
# - "active" 상태로 전환됨
```

**검증 포인트**:
- [ ] Goal ID가 생성됨
- [ ] 조사 전략이 포함됨
- [ ] 상태가 "active"임

## 검증 시나리오 2: 모호한 Goal 처리

**목적**: Goal이 모호할 때 명확화 질문이 생성되는지 확인

```bash
# 명령
python -m argus.cli --goal "AI에 대해 조사해줘"

# 예상 결과
# - 명확화 질문이 생성됨
# - "clarifying" 상태로 전환됨
# - 구체적인 질문 목록이 출력됨
```

**검증 포인트**:
- [ ] 명확화 질문이 1개 이상 생성됨
- [ ] 상태가 "clarifying"임
- [ ] 질문이 구체적이고 도움이 됨

## 검증 시나리오 3: Evidence 수집

**목적**: 여러 소스에서 Evidence가 수집되는지 확인

```bash
# 명령
python -m argus.cli --collect --goal-id <goal-id>

# 예상 결과
# - 최소 3개 소스에서 Evidence 수집
# - 각 Evidence에 출처 정보 포함
# - 수집 결과 요약 출력
```

**검증 포인트**:
- [ ] Evidence가 3개 이상 수집됨
- [ ] 각 Evidence에 source_type 포함
- [ ] source_url이 포함됨 (해당 시)

## 검증 시나리오 4: Evidence 평가

**목적**: Evidence가 올바르게 평가되는지 확인

```bash
# 명령
python -m argus.cli --evaluate --goal-id <goal-id>

# 예상 결과
# - 각 Evidence에 신뢰도 점수 부여
# - 전체 신뢰도 수준 결정
# - 충돌 감지 (해당 시)
```

**검증 포인트**:
- [ ] 각 Evidence에 credibility_score 포함
- [ ] overall_score가 계산됨
- [ ] confidence_level이 결정됨

## 검증 시나리오 5: 보고서 생성

**목적**: 최종 보고서가 올바르게 생성되는지 확인

```bash
# 명령
python -m argus.cli --report --goal-id <goal-id>

# 예상 결과
# - 보고서 파일 생성 (reports/<goal-id>.md)
# - 요약, 결론, Evidence 목록 포함
# - 신뢰도 점수 포함
```

**검증 포인트**:
- [ ] 보고서 파일이 생성됨
- [ ] 요약이 포함됨
- [ ] 결론이 포함됨
- [ ] Evidence 목록이 포함됨
- [ ] 신뢰도 점수가 포함됨

## 검증 시나리오 6: 전체 파이프라인

**목적**: Goal부터 보고서까지 전체 파이프라인이 동작하는지 확인

```bash
# 명령
python -m argus.cli --full --goal "오픈소스 AI 모델의 최신 동향을 조사해줘"

# 예상 결과
# 1. Goal 처리 (active)
# 2. 조사 전략 수립
# 3. Evidence 수집 (3+ 소스)
# 4. Evidence 평가
# 5. 보고서 생성
```

**검증 포인트**:
- [ ] 모든 단계가 순차적으로 실행됨
- [ ] 각 단계의 결과가 다음 단계에 전달됨
- [ ] 최종 보고서가 생성됨

## 검증 시나리오 7: 신뢰도 게이트

**목적**: 낮은 신뢰도 시 결론이 보류되는지 확인

```bash
# 명령
python -m argus.cli --full --goal "매우 모호한 주제에 대해 조사해줘"

# 예상 결과
# - Evidence 수집 후 신뢰도 평가
# - 신뢰도가 낮으면 "추가 연구 필요" 메시지
# - 보고서 대신 권장사항 출력
```

**검증 포인트**:
- [ ] 신뢰도가 0.7 미만이면 결론 보류
- [ ] "현재 정보만으로는 결론을 내릴 수 없습니다" 메시지 출력
- [ ] 추가 조사 권장사항 제공

## 검증 시나리오 8: 사용자 선호도

**목적**: 사용자 선호도가 반영되는지 확인

```bash
# 명령
python -m argus.cli --full --goal "AI 규제 현황" --prefer-sources government,academic --exclude-sources reddit

# 예상 결과
# - government, academic 소스에서 Evidence 수집
# - reddit에서 Evidence 수집하지 않음
```

**검증 포인트**:
- [ ] 선호 소스에서 Evidence 수집
- [ ] 제외 소스에서 Evidence 수집하지 않음
- [ ] 보고서에 선호도 반영 내용 포함

## 검증 시나리오 9: 반대 의견 탐지

**목적**: 반대 의견이 적극적으로 탐색되는지 확인

```bash
# 명령
python -m argus.cli --full --goal "AI 규제의 장단점을 조사해줘"

# 예상 결과
# - 찬성 의견 수집
# - 반대 의견 수집
# - 충돌 분석 포함
```

**검증 포인트**:
- [ ] 반대 의견이 수집됨
- [ ] 충돌이 감지됨
- [ ] 보고서에 충돌 분석 포함

## 검증 시나리오 10: Knowledge Gap 탐지

**목적**: Knowledge Gap이 자동으로 탐지되는지 확인

```bash
# 명령
python -m argus.cli --full --goal "특정 틈새 주제에 대해 조사해줘"

# 예상 결과
# - Evidence 수집 후 Knowledge Gap 분석
# - 부족한 정보 유형 식별
# - 추가 탐색 권장
```

**검증 포인트**:
- [ ] Knowledge Gap이 탐지됨
- [ ] 부족한 정보 유형이 식별됨
- [ ] 추가 탐색 권장사항 제공

## 트러블슈팅

### 일반적인 문제

1. **API 키 오류**
   ```
   Error: OPENAI_API_KEY not set
   ```
   → 환경 변수 설정 확인

2. **네트워크 오류**
   ```
   Error: Connection timeout
   ```
   → 인터넷 연결 확인

3. **파일 접근 오류**
   ```
   Error: Permission denied
   ```
   → 파일 권한 확인

### 로그 확인

```bash
# 상세 로그 출력
python -m argus.cli --verbose --goal "..."

# 로그 파일 확인
type logs\argus.log  # Windows
# cat logs/argus.log  # macOS/Linux
```

## 성능 기준

- Goal 처리: 5초 이내
- 조사 전략 수립: 10초 이내
- Evidence 수집: 60초 이내 (소스당)
- Evidence 평가: 10초 이내
- 보고서 생성: 30초 이내
- 전체 파이프라인: 5분 이내

## 다음 단계

모든 검증 시나리오가 통과하면:
1. `/speckit.tasks` 명령으로 구현 태스크 생성
2. 각 태스크별 구현 시작
3. 단위 테스트 작성
4. 통합 테스트 작성
