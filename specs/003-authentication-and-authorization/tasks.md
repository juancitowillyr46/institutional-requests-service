# Tasks: Autenticación y autorización JWT

**Input**: Design documents from `/specs/003-authentication-and-authorization/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Las tareas incluyen pruebas unitarias e integrales porque la seguridad y el acceso protegido son parte central de la épica.

**Organization**: Las tareas están agrupadas por historia de usuario para permitir implementación y validación independiente.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Preparar la base compartida para autenticación y protección de endpoints.

- [x] T001 Crear la estructura del feature en `specs/003-authentication-and-authorization/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` y `tasks.md`.
- [x] T002 Sincronizar `.specify/feature.json` con el directorio canónico `specs/EP-009-authentication-and-authorization`.
- [x] T003 Actualizar `docs/security.md`, `docs/architecture.md` y `README.md` para reflejar el flujo de autenticación root + JWT que protege la API de negocio.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Base técnica mínima para emitir tokens y proteger rutas.

**⚠️ CRITICAL**: Ninguna historia debe implementarse hasta que esta fase esté lista.

- [x] T004 Definir la configuración de seguridad en `app/core/config.py` para leer `ROOT_USERNAME`, `ROOT_PASSWORD` o `ROOT_PASSWORD_HASH`, `JWT_SECRET`, `JWT_ALGORITHM`, `JWT_ISSUER`, `JWT_AUDIENCE` y `JWT_EXP_MINUTES`.
- [x] T005 Definir utilidades JWT en `app/core/security.py` para emitir y validar tokens.
- [x] T006 Definir excepciones compartidas de autenticación en `app/core/exceptions.py` para `401 Unauthorized` y acceso no autorizado.
- [x] T007 Definir dependencias de autenticación en `app/api/dependencies/auth.py` o ubicación equivalente para proteger endpoints.
- [x] T008 Definir middleware o integración de seguridad en `app/main.py` y `app/api/` para aplicar protección a endpoints de negocio.
- [x] T009 Definir contrato base de autenticación en `app/schemas/auth.py` para request y response del token.

**Checkpoint**: La aplicación puede emitir JWT y validar acceso protegido de forma centralizada.

---

## Phase 3: User Story 1 - Obtener JWT con credenciales root (Priority: P1)

**Goal**: Permitir autenticarse con credenciales root para obtener un token válido.

**Independent Test**: Se puede enviar credenciales válidas y obtener un JWT utilizable; credenciales inválidas retornan `401`.

### Tests for User Story 1

- [x] T010 [P] [US1] Contract test para `POST /api/v1/auth/token` en `tests/contract/test_auth_token.py`.
- [x] T011 [P] [US1] Integration test para emisión de token con credenciales válidas e inválidas en `tests/integration/test_auth_token.py`.

### Implementation for User Story 1

- [x] T012 [US1] Implementar el servicio de autenticación en `app/services/auth_service.py`.
- [x] T013 [US1] Implementar la lógica de validación de credenciales root en `app/core/security.py`.
- [x] T014 [US1] Implementar el endpoint `POST /api/v1/auth/token` en `app/api/routes/auth.py`.
- [x] T015 [US1] Alinear el manejo de errores de autenticación en `app/core/exceptions.py` y `app/api/routes/auth.py`.

**Checkpoint**: El servicio puede emitir un JWT válido desde credenciales root definidas por entorno.

---

## Phase 4: User Story 2 - Proteger endpoints de negocio (Priority: P1)

**Goal**: Asegurar que la API de solicitudes solo responda a requests autenticados.

**Independent Test**: Se puede llamar a los endpoints protegidos con y sin token y verificar `200/201/204` o `401`.

### Tests for User Story 2

- [x] T016 [P] [US2] Contract test de protección JWT en `tests/contract/test_protected_requests.py`.
- [x] T017 [P] [US2] Integration test de acceso permitido y denegado en `tests/integration/test_protected_requests.py`.

### Implementation for User Story 2

- [x] T018 [US2] Integrar la dependencia de autenticación en `app/api/routes/requests.py`.
- [x] T019 [US2] Aplicar validación de token en el router o capa equivalente para `POST /api/v1/requests`, `GET /api/v1/requests/{id}`, `GET /api/v1/requests` y `PATCH /api/v1/requests/{id}/status`.
- [x] T020 [US2] Asegurar respuestas `401 Unauthorized` consistentes cuando falte token, sea inválido o haya expirado.
- [x] T021 [US2] Verificar que los errores protegidos no exponen secretos ni detalles internos en `app/core/exceptions.py`.

**Checkpoint**: La API de solicitudes queda protegida por JWT de forma consistente.

---

## Phase 5: User Story 3 - Respuestas consistentes de autenticación (Priority: P2)

**Goal**: Mantener contratos uniformes para errores de auth y acceso no autorizado.

**Independent Test**: Se puede revisar que la respuesta de error siga un formato único y estable.

### Tests for User Story 3

- [x] T022 [P] [US3] Contract test para formato de error de autenticación en `tests/contract/test_auth_errors.py`.
- [x] T023 [P] [US3] Integration test para errores `401` y mensajes sanitizados en `tests/integration/test_auth_errors.py`.

### Implementation for User Story 3

- [x] T024 [US3] Estandarizar el formato de respuesta de seguridad en `app/core/exceptions.py`.
- [x] T025 [US3] Ajustar `app/api/routes/auth.py` y `app/api/routes/requests.py` para reutilizar el formato de error común.
- [x] T026 [US3] Alinear `docs/contracts/api-reference.md` con el contrato real de autenticación y acceso protegido.

**Checkpoint**: Las respuestas de autenticación y autorización son homogéneas y fáciles de validar.

---

## Phase 6: User Story 4 - Configuración operativa de seguridad (Priority: P2)

**Goal**: Garantizar que la seguridad se configure por entorno y no por código.

**Independent Test**: Se puede iniciar el servicio con variables de entorno y validar que no haya secretos embebidos.

### Tests for User Story 4

- [x] T027 [P] [US4] Integration test para carga de configuración desde entorno en `tests/integration/test_security_config.py`.
- [x] T028 [P] [US4] Unit test para lectura de variables de entorno y defaults seguros en `tests/unit/test_security_config.py`.

### Implementation for User Story 4

- [x] T029 [US4] Documentar variables requeridas en `README.md` y `docs/security.md`.
- [x] T030 [US4] Verificar que `app/core/config.py` no dependa de valores hardcodeados para credenciales o JWT.
- [x] T031 [US4] Alinear ejemplos de ejecución en `specs/003-authentication-and-authorization/quickstart.md` con el flujo root + token.

**Checkpoint**: La autenticación queda operable por variables de entorno y documentación alineada.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Cerrar coherencia transversal, documentación y validación operativa.

- [x] T032 [P] Actualizar `docs/diagrams/sequence-diagrams.md` con el flujo de autenticación JWT y protección de endpoints.
- [x] T033 [P] Revisar consistencia terminológica entre `spec.md`, `plan.md`, `research.md`, `data-model.md` y `contracts/`.
- [x] T034 [P] Validar que `specs/003-authentication-and-authorization/quickstart.md` describa un flujo de uso completo y verificable.
- [x] T035 [P] Confirmar que no se expongan secretos, tokens completos ni credenciales en `docs/` ni en ejemplos de contrato.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Sin dependencias; puede comenzar de inmediato.
- **Foundational (Phase 2)**: Depende de Setup y bloquea todo el trabajo de historias.
- **User Stories (Phase 3+)**: Dependen de completar la fase fundacional.
- **Polish (Phase 7)**: Depende de que las fases principales estén completas.

### User Story Dependencies

- **User Story 1 (P1)**: Puede comenzar tras la base fundacional.
- **User Story 2 (P1)**: Puede comenzar tras la base fundacional y depende de la infraestructura de auth.
- **User Story 3 (P2)**: Puede comenzar tras las historias anteriores para consolidar el contrato común.
- **User Story 4 (P2)**: Puede comenzar tras la base fundacional y se apoya en la configuración de seguridad.

### Within Each User Story

- Tests primero cuando aplique.
- Servicios antes de endpoints.
- Configuración antes de uso en rutas.
- Mantener separación entre auth y lógica de negocio.

### Parallel Opportunities

- Las tareas de Setup T001-T003 pueden correr en paralelo.
- Las tareas fundacionales T004-T009 pueden correr en paralelo si tocan archivos distintos.
- Las pruebas de cada historia marcadas [P] pueden correr en paralelo.
- Las tareas de pulido T032-T035 pueden correr en paralelo.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Completar la Fase 1: Setup
2. Completar la Fase 2: Foundational
3. Completar la Fase 3: User Story 1
4. Validar emisión de token y rechazo de credenciales inválidas

### Incremental Delivery

1. Emitir JWT con credenciales root.
2. Proteger endpoints de negocio.
3. Normalizar respuestas de seguridad.
4. Alinear documentación y ejemplos operativos.
