# Tasks: Contenerización y entrega

**Input**: Design documents from `/specs/007-containerization-and-delivery/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Las tareas incluyen validación de arranque y revisión de entrega porque el valor principal de esta épica es operacional.

**Organization**: Las tareas están agrupadas por historia de usuario para permitir implementación y validación independiente.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Preparar la base de entrega local y documentar el stack ejecutable.

- [X] T001 Confirmar la estructura del feature en `specs/007-containerization-and-delivery/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` y `tasks.md`.
- [X] T002 Sincronizar `.specify/feature.json` con el directorio canónico `specs/EP-007-containerization-and-delivery`.
- [X] T003 Actualizar `README.md`, `docs/architecture.md` y `docs/contracts/api-reference.md` para reflejar el flujo container-first y el comando único de ejecución.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Base técnica mínima para que Docker Compose pueda levantar la solución de forma reproducible.

**⚠️ CRITICAL**: Ninguna historia debe implementarse hasta que esta fase esté lista.

- [X] T004 Definir `Dockerfile` para el backend en la raíz del proyecto.
- [X] T005 Definir `Dockerfile` para el consumer en la raíz del proyecto.
- [X] T006 Definir `docker-compose.yml` con backend, consumer y PostgreSQL como servicios separados.
- [X] T007 Definir `.env.example` con todas las variables necesarias para backend, consumer y PostgreSQL.
- [X] T008 Definir `healthcheck` de PostgreSQL y `depends_on` con condición de salud para backend y consumer.
- [X] T009 Definir el volumen persistente para PostgreSQL dentro de `docker-compose.yml`.

**Checkpoint**: La solución puede levantarse como stack local con orden de arranque controlado.

---

## Phase 3: User Story 1 - Levantar la solución completa con Docker Compose (Priority: P1)

**Goal**: Permitir ejecutar backend, consumer y PostgreSQL con un solo comando.

**Independent Test**: Se puede correr `docker compose up --build` y validar que los tres servicios quedan activos.

### Tests for User Story 1

- [X] T010 [P] [US1] Validar en documentación y scripts que el comando canónico de arranque sea `docker compose up --build`.
- [X] T011 [P] [US1] Verificar la salida esperada del stack en `README.md` y ejemplos de uso.

### Implementation for User Story 1

- [X] T012 [US1] Alinear el arranque del backend en `Dockerfile` y `docker-compose.yml`.
- [X] T013 [US1] Alinear el arranque del consumer en `Dockerfile` y `docker-compose.yml`.
- [X] T014 [US1] Asegurar que PostgreSQL exponga salud y persistencia en `docker-compose.yml`.
- [X] T015 [US1] Documentar el flujo de arranque y validación de la solución en `README.md`.

**Checkpoint**: La solución completa puede levantarse con un solo comando.

---

## Phase 4: User Story 2 - Construir imágenes separadas para backend y consumer (Priority: P1)

**Goal**: Mantener artefactos independientes para backend y consumer.

**Independent Test**: Se puede construir cada imagen por separado y ejecutarla sin depender del host.

### Tests for User Story 2

- [X] T016 [P] [US2] Validar que las imágenes de backend y consumer existan como artefactos separados.
- [X] T017 [P] [US2] Validar que cada imagen use su propio comando de arranque.

### Implementation for User Story 2

- [X] T018 [US2] Ajustar `Dockerfile` del backend para empaquetar el servicio API.
- [X] T019 [US2] Ajustar `Dockerfile` del consumer para empaquetar el servicio consumidor.
- [X] T020 [US2] Confirmar que `docker-compose.yml` use ambas imágenes de forma independiente.

**Checkpoint**: Backend y consumer quedan desacoplados a nivel de imagen.

---

## Phase 5: User Story 3 - Configurar entorno reproducible y documentado (Priority: P2)

**Goal**: Hacer reproducible el entorno local con variables documentadas y sin secretos hardcodeados.

**Independent Test**: Se puede revisar `.env.example` y seguir el README sin editar código fuente.

### Tests for User Story 3

- [X] T021 [P] [US3] Revisar que `.env.example` incluya todas las variables de ejecución requeridas.
- [X] T022 [P] [US3] Revisar que la documentación de ejecución describa el uso de `.env.example`.

### Implementation for User Story 3

- [X] T023 [US3] Completar `.env.example` con variables de backend, consumer y PostgreSQL.
- [X] T024 [US3] Alinear `README.md` con el flujo de configuración por variables de entorno.
- [X] T025 [US3] Revisar que no existan secretos o credenciales reales en ejemplos de entrega.

**Checkpoint**: El entorno local puede configurarse de forma reproducible y documentada.

---

## Phase 6: User Story 4 - Asegurar arranque ordenado y disponibilidad operativa (Priority: P2)

**Goal**: Garantizar que el backend espere la disponibilidad de PostgreSQL antes de operar.

**Independent Test**: Se puede observar que el backend no entra en operación normal hasta que la base responde.

### Tests for User Story 4

- [X] T026 [P] [US4] Validar que el healthcheck de PostgreSQL se refleje en `docker-compose.yml`.
- [X] T027 [P] [US4] Validar que backend y consumer dependan de la salud de PostgreSQL.

### Implementation for User Story 4

- [X] T028 [US4] Ajustar `docker-compose.yml` para usar `healthcheck` y `depends_on` con condición de salud.
- [X] T029 [US4] Alinear el arranque del backend con la disponibilidad de PostgreSQL.
- [X] T030 [US4] Alinear el arranque del consumer con la disponibilidad de PostgreSQL.

**Checkpoint**: El stack arranca de forma ordenada y predecible.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Cerrar coherencia transversal, documentación y validación operativa.

- [X] T031 [P] Actualizar `docs/diagrams/sequence-diagrams.md` con el flujo de arranque container-first.
- [X] T032 [P] Revisar consistencia terminológica entre `spec.md`, `plan.md`, `research.md`, `data-model.md` y `contracts/`.
- [X] T033 [P] Validar que `specs/007-containerization-and-delivery/quickstart.md` describa un flujo de uso completo y verificable.
- [X] T034 [P] Confirmar que no se expongan secretos, tokens completos ni credenciales en `docs/` ni en ejemplos de despliegue.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Sin dependencias; puede comenzar de inmediato.
- **Foundational (Phase 2)**: Depende de completar la preparación; bloquea todo el trabajo de historias.
- **User Stories (Phase 3+)**: Dependen de completar la fase fundacional.
- **Polish (Phase 7)**: Depende de que las fases principales estén completas.

### User Story Dependencies

- **User Story 1 (P1)**: Puede comenzar tras la base fundacional.
- **User Story 2 (P1)**: Puede comenzar tras la base fundacional y se beneficia de la infraestructura compartida.
- **User Story 3 (P2)**: Puede comenzar tras la base fundacional y depende de la documentación del stack.
- **User Story 4 (P2)**: Puede comenzar tras la base fundacional y se apoya en el healthcheck de PostgreSQL.

### Within Each User Story

- Configuración antes de validación.
- Dockerfiles antes de Compose.
- Compose antes de documentación final.
- Mantener la entrega simple y reproducible.

### Parallel Opportunities

- Las tareas de Setup T001-T003 pueden correr en paralelo.
- Las tareas fundacionales T004-T009 pueden correr en paralelo si tocan archivos distintos.
- Las tareas de US2, US3 y US4 pueden avanzar en paralelo una vez exista la base común.
- Las tareas de pulido T031-T034 pueden correr en paralelo.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Completar la Fase 1: Setup
2. Completar la Fase 2: Foundational
3. Completar la Fase 3: User Story 1
4. Validar el arranque completo con `docker compose up --build`

### Incremental Delivery

1. Levantar el stack completo.
2. Separar imágenes por servicio.
3. Documentar variables y flujo reproducible.
4. Asegurar orden de arranque y salud operativa.
