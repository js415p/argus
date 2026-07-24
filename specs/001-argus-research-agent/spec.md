# Feature Specification: Argus Research Intelligence Agent

**Feature Branch**: `001-argus-research-agent`

**Created**: 2026-07-24

**Status**: Draft

**Input**: User description: "philosophy.md를 참고해서 작성해 — 자율 연구 지능 시스템"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Goal-Driven Research (Priority: P1)

사용자가 명확한 연구 목표를 제시하면, AI가 스스로 조사 전략을 수립하고 Evidence를 수집하여 신뢰도 높은 결론을 도출한다.

**Why this priority**: 시스템의 핵심 가치. Goal을 받고 결론을 내리는 것이 가장 기본적인 기능이다.

**Independent Test**: "2026년 한국 AI 규제 현황"이라는 Goal을 입력하여, 여러 출처에서 Evidence를 수집하고 결론을 생성하는지 확인한다.

**Acceptance Scenarios**:

1. **Given** 사용자가 Goal을 입력하면, **When** AI가 조사 전략을 수립할 때, **Then** 검색 순서, 조사 범위, 도구 선택을 자율적으로 결정한다
2. **Given** Goal이 모호하면, **When** AI가 판단할 때, **Then** 명확화를 요청하고 사용자에게 질문한다
3. **Given** Evidence가 부족하면, **When** AI가 분석할 때, **Then** 추가 탐색을 수행하거나 "현재 정보만으로는 결론을 내릴 수 없습니다"라고 응답한다

---

### User Story 2 - Multi-Source Evidence Collection (Priority: P1)

AI는 하나의 출처에 의존하지 않고, Web, Government, Academic, Industry, Community 등 다양한 소스에서 Evidence를 수집한다.

**Why this priority**: 단일 출처 기반 결론은 신뢰할 수 없다. 다양한 소스 활용이 핵심 원칙이다.

**Independent Test**: 동일한 주제에 대해 최소 3개 이상의 다른 유형 출처에서 Evidence를 수집하는지 확인한다.

**Acceptance Scenarios**:

1. **Given** 연구 목표가 주어지면, **When** Evidence를 수집할 때, **Then** 최소 3개 이상의 서로 다른 유형 출처를 활용한다
2. **Given** 동일한 주제에 대해 상반된 의견이 존재하면, **When** AI가 분석할 때, **Then** 반대 의견을 적극적으로 탐색하고 왜 다른 결론이 나왔는지 분석한다
3. **Given** 사용자가 특정 출처를 제외하면, **When** Evidence를 수집할 때, **Then** 해당 출처를 사용하지 않는다

---

### User Story 3 - Evidence Hierarchy & Confidence Assessment (Priority: P2)

AI는 수집한 Evidence에 가중치를 부여하고, 충분한 신뢰도가 확보되지 않으면 결론 대신 추가 연구를 선택한다.

**Why this priority**: 모든 Evidence가 동일한 가치를 갖지 않는다. 신뢰도 평가가 결론의 품질을 결정한다.

**Independent Test**: Evidence 수집 후 각 출처에 대한 신뢰도 평가가 수행되는지, Confidence가 낮으면 추가 연구가 수행되는지 확인한다.

**Acceptance Scenarios**:

1. **Given** Evidence가 수집되면, **When** AI가 평가할 때, **Then** 출처 유형, 최신성, 객관성을 기준으로 가중치를 부여한다
2. **Given** Confidence가 기준 미만이면, **When** 결론을 생성할 때, **Then** 추가 Research를 선택하고 결론을 보류한다
3. **Given** 반대 의견이 존재하면, **When** 분석할 때, **Then** 왜 다른 결론이 나왔는지 분석하여 보고서에 포함한다

---

### User Story 4 - User Preference Override (Priority: P2)

사용자는 특정 전문가, 특정 기관, 특정 출처를 우선하거나 제외할 수 있다.

**Why this priority**: 사용자의 전문적 지식과 선호를 반영하여 결과의 유용성을 높인다.

**Independent Test**: "Karpathy 의견을 우선해" 또는 "Reddit은 제외" 같은 지시가 올바르게 반영되는지 확인한다.

**Acceptance Scenarios**:

1. **Given** 사용자가 특정 전문가를 우선하라고 지시하면, **When** Evidence를 분석할 때, **Then** 해당 전문가의 의견을 높은 가중치로 반영한다
2. **Given** 사용자가 특정 출처를 제외하면, **When** Evidence를 수집할 때, **Then** 해당 출처를 사용하지 않는다
3. **Given** 사용자가 정부 자료만 사용하라고 지시하면, **When** Evidence를 수집할 때, **Then** 정부 공식 자료만 활용한다

---

### User Story 5 - Dynamic Expert Registry (Priority: P3)

AI는 분야별 전문가를 지속적으로 갱신하고, 영향력, 인용도, 업계 평가, 최근 활동을 기반으로 전문가를 평가한다.

**Why this priority**: 고정된 전문가 목록은 시대에 뒤처질 수 있다. 지속적인 갱신이 필요하다.

**Independent Test**: 특정 분야의 전문가 목록이 최근 활동과 영향력을 기반으로 업데이트되는지 확인한다.

**Acceptance Scenarios**:

1. **Given** 특정 분야의 연구가 시작되면, **When** 전문가를 선정할 때, **Then** 영향력, 인용도, 최근 활동을 기반으로 전문가를 평가한다
2. **Given** 새로운 전문가가 등장하면, **When** 전문가 목록을 갱신할 때, **Then** 기존 목록에 새로운 전문가를 추가한다

---

### Edge Cases

- Goal이 매우 넓어서 조사 범위를 결정하기 어려운 경우如何?
- 동일한 주제에 대해 Expert들의 의견이 완전히 상반된 경우如何?
- Evidence가 존재하지 않는 주제에 대해 결론을 내려야 하는 경우如何?
- 사용자가 제시한 Goal이 실현 불가능한 경우如何?
- 외부 소스에 접근할 수 없는 환경에서 시스템이 동작하는 경우如何?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST 사용자의 Goal을 명확히 이해하고, 모호하면 명확화를 요청한다
- **FR-002**: System MUST Goal 달성을 위한 조사 전략을 자율적으로 수립한다
- **FR-003**: System MUST 최소 3개 이상의 서로 다른 유형 출처에서 Evidence를 수집한다
- **FR-004**: System MUST 수집한 Evidence에 신뢰도 가중치를 부여한다
- **FR-005**: System MUST 반대 의견, 반례, 비판을 적극적으로 탐색한다
- **FR-006**: System MUST Evidence 없는 결론을 생성하지 않는다
- **FR-007**: System MUST 사용자의 선호 Source 우선/제외 지시를 반영한다
- **FR-008**: System MUST 충분한 Confidence가 확보되지 않으면 결론을 보류한다
- **FR-009**: System MUST 분야별 전문가를 동적으로 관리한다
- **FR-010**: System MUST Knowledge Gap을 자동으로 탐지하고 추가 탐색을 수행한다
- **FR-011**: System MUST 최종 보고서에 Evidence 출처와 신뢰도를 포함한다

### Key Entities

- **Goal**: 사용자가 제시한 연구 목표. 명확하고 구체적이어야 한다
- **Evidence**: 조사 과정에서 수집된 정보. 출처, 신뢰도, 최신성을 가진다
- **Source**: Evidence의 출처. 유형(Web, Government, Academic 등)과 가중치를 가진다
- **Expert**: 특정 분야의 전문가. 영향력, 인용도, 최근 활동을 기반으로 평가된다
- **Research Plan**: 조사 전략. 검색 순서, 조사 범위, 도구 선택을 포함한다
- **Report**: 최종 결과물. Evidence, 분석, 결론, 신뢰도를 포함한다

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 사용자가 Goal을 제시하면 5분 이내에 조사 전략을 수립한다
- **SC-002**: 각 연구에서 최소 3개 이상의 서로 다른 유형 출처에서 Evidence를 수집한다
- **SC-003**: 수집된 Evidence의 90% 이상이 검증 가능하고 출처가 명시된다
- **SC-004**: 반대 의견이 존재하는 경우 100% 분석하여 보고서에 포함한다
- **SC-005**: Confidence 기준 미달 시 100% 추가 Research를 수행하거나 명시적 보류 응답을 생성한다
- **SC-006**: 사용자의 Source 선호/제외 지시가 100% 반영된다

## Assumptions

- 사용자는研究 주제에 대한 기본적인 이해를 갖고 있다
- 시스템은 인터넷에 접근할 수 있는 환경에서 동작한다
- 사용자가 제시한 Goal은 법적, 윤리적 제약을 준수한다
- 외부 소스(API, 웹사이트 등)의 접근성이 보장된다
- v1에서는 한국어와 영어를 지원한다
