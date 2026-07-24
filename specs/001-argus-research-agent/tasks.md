# Tasks: Argus Research Intelligence Agent

**Input**: Design documents from `/specs/001-argus-research-agent/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are OPTIONAL - only included if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 프로젝트 초기화 및 기본 구조

- [x] T001 Create project structure per implementation plan: src/argus/, src/argus/core/, src/argus/evidence/, src/argus/analysis/, src/argus/experts/, src/argus/report/, src/argus/models/, tests/unit/, tests/integration/, tests/contract/
- [x] T002 Initialize Python project with pyproject.toml and dependencies (httpx, beautifulsoup4, pandas, pydantic, pydantic-settings, openai, click)
- [x] T003 [P] Configure linting (ruff) and formatting (black) in pyproject.toml
- [x] T004 [P] Create .env.example with OPENAI_API_KEY and DB_PATH variables
- [x] T005 [P] Create src/argus/__init__.py with version info
- [x] T006 [P] Create src/argus/config.py with pydantic-settings configuration management

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 핵심 인프라 - 모든 사용자 스토리가 완료되기 전에 완료되어야 함

**⚠️ CRITICAL**: 이 단계가 완료될 때까지 사용자 스토리 작업을 시작할 수 없음

- [x] T007 Create SQLite database schema in src/argus/database.py (goals, evidence, sources, experts, research_plans, reports, conflicts tables)
- [x] T008 [P] Create Goal model in src/argus/models/goal.py (GoalInput, GoalOutput, GoalStatus)
- [x] T009 [P] Create Evidence model in src/argus/models/evidence.py (EvidenceItem, Source, EvidenceMetadata)
- [x] T010 [P] Create Report model in src/argus/models/report.py (ReportOutput, Conflict, ResearchPlan)
- [x] T011 [P] Create Expert model in src/argus/models/expert.py (Expert, ExpertField)
- [x] T012 Create src/argus/models/__init__.py with all model exports
- [x] T013 Create base error classes in src/argus/errors.py (ArgusError, GoalParsingError, AmbiguousGoalError, CollectionError, SourceUnavailableError, EvaluationError, LowConfidenceError)
- [x] T014 Setup logging infrastructure in src/argus/logger.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Goal-Driven Research (Priority: P1) 🎯 MVP

**Goal**: 사용자가 Goal을 제시하면, 시스템이 조사 전략을 수립하고 Evidence를 수집하여 결론을 도출

**Independent Test**: "2026년 한국 AI 규제 현황" Goal을 입력하여 전체 파이프라인이 동작하는지 확인

### Implementation for User Story 1

- [x] T015 [P] [US1] Create GoalProcessor interface in src/argus/core/goal.py
- [x] T016 [P] [US1] Create ResearchPlanner interface in src/argus/core/planner.py
- [x] T017 [P] [US1] Create EvidenceCollector interface in src/argus/evidence/collector.py
- [x] T018 [P] [US1] Create EvidenceEvaluator interface in src/argus/evidence/evaluator.py
- [x] T019 [P] [US1] Create ReportGenerator interface in src/argus/report/generator.py
- [x] T020 [US1] Implement GoalProcessorImpl in src/argus/core/goal.py (process, is_ambiguous, generate_clarification)
- [x] T021 [US1] Implement ResearchPlannerImpl in src/argus/core/planner.py (create_plan, generate_search_queries, select_sources)
- [x] T022 [US1] Implement EvidenceCollectorImpl in src/argus/evidence/collector.py (collect, collect_from_source)
- [x] T023 [US1] Implement EvidenceEvaluatorImpl in src/argus/evidence/evaluator.py (evaluate, calculate_credibility, detect_conflicts)
- [x] T024 [US1] Implement ReportGeneratorImpl in src/argus/report/generator.py (generate, generate_summary, generate_conclusion)
- [x] T025 [US1] Implement main engine in src/argus/core/engine.py (orchestrates Goal → Plan → Collect → Evaluate → Report)
- [x] T026 [US1] Implement CLI interface in src/argus/cli.py (click commands: --goal, --collect, --evaluate, --report, --full)
- [x] T027 [US1] Add SQLite persistence in src/argus/database.py (save_goal, save_evidence, save_report)
- [x] T028 [US1] Create requirements.txt with all dependencies

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Multi-Source Evidence Collection (Priority: P1)

**Goal**: 여러 소스(Web, Government, Academic 등)에서 Evidence를 수집하고 충돌을 감지

**Independent Test**: 동일한 주제에 대해 최소 3개 이상의 다른 유형 출처에서 Evidence를 수집하는지 확인

### Implementation for User Story 2

- [x] T029 [P] [US2] Create web scraper in src/argus/evidence/sources/web.py (BeautifulSoup4 + httpx)
- [x] T030 [P] [US2] Create API collector in src/argus/evidence/sources/api.py (OpenAI, 검색 API)
- [x] T031 [P] [US2] Create source registry in src/argus/evidence/sources/__init__.py (소스 유형 관리)
- [x] T032 [US2] Implement multi-source collection in src/argus/evidence/collector.py (update collect method to use multiple sources)
- [x] T033 [US2] Implement conflict detection in src/argus/analysis/conflict.py (반대 의견 탐색)
- [x] T034 [US2] Update engine to integrate conflict detection in src/argus/core/engine.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Evidence Hierarchy & Confidence Assessment (Priority: P2)

**Goal**: Evidence에 가중치를 부여하고, 충분한 신뢰도가 확보되지 않으면 결론을 보류

**Independent Test**: Evidence 수집 후 각 출처에 대한 신뢰도 평가가 수행되는지, Confidence가 낮으면 추가 연구가 수행되는지 확인

### Implementation for User Story 3

- [x] T035 [P] [US3] Create ConfidenceAssessor interface in src/argus/analysis/confidence.py
- [x] T036 [P] [US3] Create KnowledgeGapDetector in src/argus/analysis/gap.py
- [x] T037 [US3] Implement EvidenceEvaluatorImpl update with hierarchy in src/argus/evidence/evaluator.py (update calculate_credibility with source weights)
- [x] T038 [US3] Implement ConfidenceAssessorImpl in src/argus/analysis/confidence.py (assess, should_continue_research)
- [x] T039 [US3] Implement KnowledgeGapDetectorImpl in src/argus/analysis/gap.py (detect_gaps, suggest_additional_research)
- [x] T040 [US3] Update engine with confidence gate in src/argus/core/engine.py (add confidence check before conclusion)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - User Preference Override (Priority: P2)

**Goal**: 사용자가 특정 전문가, 특정 기관, 특정 출처를 우선하거나 제외할 수 있음

**Independent Test**: "Karpathy 의견을 우선해" 또는 "Reddit은 제외" 같은 지시가 올바르게 반영되는지 확인

### Implementation for User Story 4

- [x] T041 [P] [US4] Create Preferences model in src/argus/models/goal.py (add Preferences class)
- [x] T042 [US4] Implement preference parsing in src/argus/core/goal.py (parse user preferences from goal description)
- [x] T043 [US4] Update EvidenceCollectorImpl with preferences in src/argus/evidence/collector.py (filter sources based on preferences)
- [x] T044 [US4] Update EvidenceEvaluatorImpl with preferences in src/argus/evidence/evaluator.py (weight experts/sources based on preferences)

**Checkpoint**: User preferences are now reflected in evidence collection and evaluation

---

## Phase 7: User Story 5 - Dynamic Expert Registry (Priority: P3)

**Goal**: 분야별 전문가를 지속적으로 갱신하고, 영향력, 인용도, 업계 평가, 최근 활동을 기반으로 전문가를 평가

**Independent Test**: 특정 분야의 전문가 목록이 최근 활동과 영향력을 기반으로 업데이트되는지 확인

### Implementation for User Story 5

- [x] T045 [P] [US5] Create ExpertRegistry interface in src/argus/experts/registry.py
- [x] T046 [P] [US5] Create expert database operations in src/argus/database.py (save_expert, get_experts_by_field, update_expert_scores)
- [x] T047 [US5] Implement ExpertRegistryImpl in src/argus/experts/registry.py (find_experts, update_expert_scores, add_new_expert)
- [x] T048 [US5] Integrate expert registry with EvidenceCollectorImpl in src/argus/evidence/collector.py (use expert registry for evidence collection)
- [x] T049 [US5] Integrate expert registry with EvidenceEvaluatorImpl in src/argus/evidence/evaluator.py (weight evidence by expert credibility)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: 여러 사용자 스토리에 영향을 미치는 개선사항

- [x] T050 [P] Add comprehensive error handling across all modules
- [x] T051 [P] Add logging for all operations in src/argus/logger.py
- [x] T052 [P] Create README.md with usage examples
- [x] T053 [P] Create tests/unit/ tests for each module
- [x] T054 [P] Create tests/integration/ tests for full pipeline
- [x] T055 Run quickstart.md validation scenarios
- [x] T056 Performance optimization (asyncio for concurrent collection)
- [x] T057 Security hardening (API key management, input validation)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel if staffed
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all interfaces for User Story 1 together:
Task: "Create GoalProcessor interface in src/argus/core/goal.py"
Task: "Create ResearchPlanner interface in src/argus/core/planner.py"
Task: "Create EvidenceCollector interface in src/argus/evidence/collector.py"
Task: "Create EvidenceEvaluator interface in src/argus/evidence/evaluator.py"
Task: "Create ReportGenerator interface in src/argus/report/generator.py"

# Then implement all interfaces:
Task: "Implement GoalProcessorImpl in src/argus/core/goal.py"
Task: "Implement ResearchPlannerImpl in src/argus/core/planner.py"
Task: "Implement EvidenceCollectorImpl in src/argus/evidence/collector.py"
Task: "Implement EvidenceEvaluatorImpl in src/argus/evidence/evaluator.py"
Task: "Implement ReportGeneratorImpl in src/argus/report/generator.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Task Summary

| Phase | Task Count | Parallel Tasks |
|-------|------------|----------------|
| Phase 1: Setup | 6 | 5 |
| Phase 2: Foundational | 8 | 4 |
| Phase 3: US1 (Goal-Driven Research) | 14 | 5 |
| Phase 4: US2 (Multi-Source Collection) | 6 | 3 |
| Phase 5: US3 (Evidence Hierarchy) | 6 | 2 |
| Phase 6: US4 (User Preferences) | 4 | 1 |
| Phase 7: US5 (Expert Registry) | 5 | 2 |
| Phase 8: Polish | 8 | 5 |
| **Total** | **57** | **27** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
