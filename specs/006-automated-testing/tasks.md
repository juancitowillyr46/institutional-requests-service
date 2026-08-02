# Tasks: Pruebas automatizadas

**Input**: Design documents from `/specs/006-automated-testing/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare the test structure and shared execution foundation.

- [x] T001 Confirm the test feature structure in `specs/006-automated-testing/` and verify `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/`, and `tasks.md` exist.
- [x] T002 Sync `.specify/feature.json` with the canonical directory `specs/006-automated-testing`.
- [x] T003 Align test documentation references in `README.md`, `docs/architecture.md`, and `docs/security.md` for the testing strategy and execution flow.
- [x] T004 Create or verify the test directory layout in `tests/` for unit and integration coverage.

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish the common test utilities and shared fixtures that all user stories depend on.

**⚠️ CRITICAL**: No user story should be implemented until this phase is ready.

- [x] T005 Define shared test configuration and fixtures in `tests/conftest.py`.
- [x] T006 Define reusable API test helpers in `tests/helpers/` for auth, request setup, and JSON assertions.
- [x] T007 Define reusable database test helpers in `tests/helpers/` or `tests/integration/` for isolated persistence setup.
- [x] T008 Define test data factories or builders in `tests/factories/` for request payloads and token inputs.

**Checkpoint**: The suite can bootstrap shared data, auth, and integration helpers consistently.

## Phase 3: User Story 1 - Validar la API de solicitudes (Priority: P1)

**Goal**: Cover the core request API flows so regressions are detected early.

**Independent Test**: The suite can create, query, list, and update requests with expected results.

### Tests for User Story 1

- [x] T009 [P] [US1] Add API contract coverage for request creation and retrieval in `tests/integration/test_requests_contract.py`.
- [x] T010 [P] [US1] Add API contract coverage for request listing and status update in `tests/integration/test_requests_contract.py`.
- [x] T011 [P] [US1] Add negative-path coverage for invalid payloads and not-found lookups in `tests/integration/test_requests_contract.py`.

### Implementation for User Story 1

- [x] T012 [US1] Implement request API integration fixtures in `tests/integration/` for authenticated request flows.
- [x] T013 [US1] Implement request creation and retrieval test cases in `tests/integration/test_requests_api.py`.
- [x] T014 [US1] Implement request listing and pagination test cases in `tests/integration/test_requests_api.py`.
- [x] T015 [US1] Implement status update and invalid request handling test cases in `tests/integration/test_requests_api.py`.

**Checkpoint**: The main request API flows should be verifiable independently.

## Phase 4: User Story 2 - Validar autenticación JWT (Priority: P1)

**Goal**: Verify that JWT issuance and protected access remain secure.

**Independent Test**: The suite can obtain a token and validate protected access success and failure cases.

### Tests for User Story 2

- [x] T016 [P] [US2] Add auth contract coverage for token issuance success in `tests/integration/test_auth_contract.py`.
- [x] T017 [P] [US2] Add auth contract coverage for invalid credentials and invalid token failures in `tests/integration/test_auth_contract.py`.

### Implementation for User Story 2

- [x] T018 [US2] Implement JWT issuance and validation test cases in `tests/integration/test_auth_jwt.py`.
- [x] T019 [US2] Implement protected endpoint access test cases with valid, expired, and missing tokens in `tests/integration/test_auth_jwt.py`.

**Checkpoint**: Auth behavior should be validated independently of the rest of the suite.

## Phase 5: User Story 3 - Validar persistencia e integridad (Priority: P1)

**Goal**: Verify PostgreSQL-backed persistence and controlled integrity failures.

**Independent Test**: The suite can confirm persistence, uniqueness, and controlled conflict handling.

### Tests for User Story 3

- [x] T020 [P] [US3] Add persistence contract coverage for request storage and retrieval in `tests/integration/test_persistence_contract.py`.
- [x] T021 [P] [US3] Add persistence contract coverage for uniqueness and conflict scenarios in `tests/integration/test_persistence_contract.py`.

### Implementation for User Story 3

- [x] T022 [US3] Implement persistence verification test cases for create/get flows in `tests/integration/test_persistence.py`.
- [x] T023 [US3] Implement integrity verification test cases for duplicate external identifier and controlled conflict handling in `tests/integration/test_persistence.py`.

**Checkpoint**: Persistence and integrity should be verified with real database-backed scenarios.

## Phase 6: User Story 4 - Validar health y observabilidad básica (Priority: P2)

**Goal**: Verify health endpoints and basic observability signals are testable.

**Independent Test**: The suite can validate health, readiness, and correlation traces.

### Tests for User Story 4

- [x] T024 [P] [US4] Add health contract coverage for live and ready states in `tests/integration/test_health_contract.py`.
- [x] T025 [P] [US4] Add observability contract coverage for correlation ID propagation and safe logs in `tests/integration/test_observability_contract.py`.

### Implementation for User Story 4

- [x] T026 [US4] Implement health check verification tests in `tests/integration/test_health.py`.
- [x] T027 [US4] Implement observability verification tests for correlation ID and stdout logging behavior in `tests/integration/test_observability.py`.

**Checkpoint**: Health and observability should be covered without needing manual inspection of code.

## Phase 7: User Story 5 - Validar el consumer y la suite en contenedor (Priority: P2)

**Goal**: Validate the consumer flow and containerized execution path.

**Independent Test**: The suite can prove the consumer obtains JWT, calls the API, and runs reproducibly in containers.

### Tests for User Story 5

- [x] T028 [P] [US5] Add consumer contract coverage for JWT acquisition and protected call flow in `tests/integration/test_consumer_contract.py`.
- [x] T029 [P] [US5] Add container execution coverage for the consumer and test stack in `tests/integration/test_container_execution.py`.

### Implementation for User Story 5

- [x] T030 [US5] Implement consumer integration test cases in `tests/integration/test_consumer.py`.
- [x] T031 [US5] Implement container execution validation test cases in `tests/integration/test_container_execution.py`.
- [x] T032 [US5] Implement consumer no-retry and immediate-failure validation in `tests/integration/test_consumer.py`.

**Checkpoint**: The consumer and stack execution should be reproducible and observable.

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improve suite readability, consistency, and developer experience.

- [x] T033 [P] Consolidate shared assertions and helper usage across `tests/integration/`.
- [x] T034 [P] Refactor duplicated test setup in `tests/conftest.py` and `tests/helpers/`.
- [x] T035 Update `specs/006-automated-testing/quickstart.md` with exact test execution commands and expected outcomes.
- [x] T036 Update `README.md` with the testing strategy and execution path for the suite.
- [x] T037 Validate that all tests remain reproducible locally and in Docker Compose.

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - blocks all user stories.
- **User Stories (Phase 3+)**: All depend on Foundational phase completion.
  - User stories can then proceed in priority order (P1 → P2).
- **Polish (Final Phase)**: Depends on all desired user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational phase - no dependency on other stories.
- **User Story 2 (P1)**: Can start after Foundational phase - independent of US1.
- **User Story 3 (P1)**: Can start after Foundational phase - independent of US1/US2.
- **User Story 4 (P2)**: Can start after Foundational phase - may reuse shared test helpers.
- **User Story 5 (P2)**: Can start after Foundational phase - may reuse auth, API, and container helpers.

### Within Each User Story

- Contract or contract-like coverage before integration implementation.
- Shared helpers before story-specific test cases.
- Story-specific tests before polish or refactor work.
- Each story should be testable independently once complete.

## Parallel Opportunities

- Setup tasks that touch different files can run in parallel.
- Foundational helper tasks can run in parallel when they touch separate helper modules.
- Contract test tasks inside a single user story can run in parallel.
- Different user stories can be worked on in parallel after the foundational phase.

## Parallel Example: User Story 1

```bash
# Launch request API contract coverage together:
Task: "Add API contract coverage for request creation and retrieval in `tests/integration/test_requests_contract.py`"
Task: "Add API contract coverage for request listing and status update in `tests/integration/test_requests_contract.py`"
Task: "Add negative-path coverage for invalid payloads and not-found lookups in `tests/integration/test_requests_contract.py`"
```

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Run the request API coverage independently
5. Expand to auth, persistence, health, and consumer coverage

### Incremental Delivery

1. Complete Setup + Foundational → testing foundation ready
2. Add User Story 1 → validate API request flows
3. Add User Story 2 → validate JWT behavior
4. Add User Story 3 → validate persistence and integrity
5. Add User Story 4 → validate health and observability
6. Add User Story 5 → validate the consumer and container stack
7. Polish and consolidate shared test support

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once foundational helpers are ready:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4 or 5
3. Stories complete and integrate independently

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests before moving on to the next story
- Avoid cross-story dependencies that break independence
