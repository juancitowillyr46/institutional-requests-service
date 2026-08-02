# Tasks: API de solicitudes

**Input**: Design documents from `/specs/002-request-api/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Fase 1: Preparación (Infraestructura Compartida)

**Propósito**: Preparar la estructura base para la primera API operativa del servicio.

- [x] T001 Confirmar la estructura del feature en `specs/002-request-api/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` y `tasks.md`.
- [x] T002 Sincronizar el feature metadata en `.specify/feature.json` con el directorio canónico `specs/EP-002-request-api`.
- [x] T003 Revisar y ajustar la referencia de la API base en `docs/contracts/api-reference.md` para que la épica de solicitudes tenga una fuente operativa clara.

---

## Fase 2: Fundacional (Prerrequisitos Bloqueantes)

**Propósito**: Establecer la base técnica mínima para que todos los endpoints compartan el mismo comportamiento.

**⚠️ CRÍTICO**: Ninguna historia debe implementarse hasta que esta fase esté lista.

- [x] T004 Definir la estructura inicial del servicio FastAPI en `app/main.py`, `app/api/`, `app/core/`, `app/domain/`, `app/schemas/`, `app/services/`, `app/repositories/`, `app/db/` y `app/middleware/`.
- [x] T005 Definir la configuración base de entorno y seguridad JWT en `app/core/config.py` y `app/core/security.py`.
- [ ] T006 Definir la sesión de base de datos y el soporte de persistencia en `app/db/session.py` y `app/db/base.py`.
- [x] T007 Definir el contrato de excepciones compartidas en `app/core/exceptions.py` para validación, conflicto, not found, unauthorized y forbidden.
- [ ] T008 Definir el middleware de trazabilidad y correlation ID en `app/middleware/request_context.py`.
- [x] T009 Definir la convención de modelos y catálogos de dominio en `app/domain/models.py` y `app/domain/enums.py`.

**Punto de Control**: La aplicación tiene la base compartida necesaria para construir endpoints consistentes.

---

## Fase 3: Historia de Usuario 1 - Crear solicitud institucional (Prioridad: P1)

**Objetivo**: Permitir registrar una solicitud institucional válida y persistirla con estado inicial `RECEIVED`.

**Prueba Independiente**: Se puede enviar un payload válido y confirmar que la solicitud queda creada con su contrato de respuesta.

- [x] T010 [US1] Definir el esquema de entrada y salida para creación de solicitudes en `app/schemas/request.py`.
- [x] T011 [US1] Crear el repositorio de solicitudes con soporte para unicidad de `external_id` en `app/repositories/request_repository.py`.
- [x] T012 [US1] Implementar el servicio de creación de solicitudes en `app/services/request_service.py`.
- [x] T013 [US1] Implementar el endpoint `POST /api/v1/requests` en `app/api/routes/requests.py`.
- [x] T014 [US1] Integrar el mapeo de validaciones y conflicto a respuestas HTTP en `app/core/exceptions.py` y `app/api/routes/requests.py`.

**Punto de Control**: La API puede crear solicitudes válidas y rechazar duplicados o payloads inválidos.

---

## Fase 4: Historia de Usuario 2 - Consultar solicitud por ID (Prioridad: P1)

**Objetivo**: Permitir recuperar el detalle completo de una solicitud por su identificador interno.

**Prueba Independiente**: Se puede consultar una solicitud existente y confirmar que retorna detalle completo; si no existe, retorna not found.

- [x] T015 [US2] Definir el esquema de respuesta de detalle de solicitud en `app/schemas/request.py`.
- [x] T016 [US2] Implementar la consulta por ID en `app/repositories/request_repository.py`.
- [x] T017 [US2] Implementar la operación de consulta en `app/services/request_service.py`.
- [x] T018 [US2] Implementar el endpoint `GET /api/v1/requests/{id}` en `app/api/routes/requests.py`.

**Punto de Control**: El detalle de una solicitud existente puede consultarse de forma consistente.

---

## Fase 5: Historia de Usuario 3 - Listar solicitudes con filtros y paginación (Prioridad: P1)

**Objetivo**: Permitir listar solicitudes con filtros combinables y paginación estable.

**Prueba Independiente**: Se puede pedir una lista con filtros y confirmar que la respuesta incluye metadata de paginación.

- [x] T019 [US3] Definir el esquema de filtros y metadata de paginación en `app/schemas/request.py`.
- [x] T020 [US3] Implementar el repositorio de listados filtrados en `app/repositories/request_repository.py`.
- [x] T021 [US3] Implementar la operación de listado en `app/services/request_service.py`.
- [x] T022 [US3] Implementar el endpoint `GET /api/v1/requests` en `app/api/routes/requests.py`.
- [x] T023 [US3] Asegurar el orden estable y la metadata de paginación en `app/api/routes/requests.py` y `app/schemas/request.py`.

**Punto de Control**: La API puede listar solicitudes con filtros combinables y paginación predecible.

---

## Fase 6: Historia de Usuario 4 - Actualizar el estado de una solicitud (Prioridad: P2)

**Objetivo**: Permitir actualizar únicamente el estado de una solicitud existente.

**Prueba Independiente**: Se puede cambiar el estado de una solicitud existente y confirmar que solo se actualiza ese campo junto con la fecha de modificación.

- [x] T024 [US4] Definir el esquema de actualización de estado en `app/schemas/request.py`.
- [x] T025 [US4] Implementar la actualización de estado en `app/repositories/request_repository.py`.
- [x] T026 [US4] Implementar la lógica de actualización de estado en `app/services/request_service.py`.
- [x] T027 [US4] Implementar el endpoint `PATCH /api/v1/requests/{id}/status` en `app/api/routes/requests.py`.

**Punto de Control**: La API puede cambiar el estado de una solicitud y rechazar estados fuera de catálogo.

---

## Fase 7: Historia de Usuario 5 - Respuestas HTTP consistentes (Prioridad: P2)

**Objetivo**: Garantizar que todos los endpoints compartan el mismo patrón de respuesta y de error.

**Prueba Independiente**: Se puede revisar cualquier endpoint y confirmar que usa el mismo patrón de éxito y de error.

- [x] T028 [US5] Estándarizar el contrato de éxito en `app/schemas/request.py` y `app/api/routes/requests.py`.
- [x] T029 [US5] Centralizar el manejo de errores de validación, conflicto, no encontrado, unauthorized y forbidden en `app/core/exceptions.py`.
- [x] T030 [US5] Alinear las respuestas de `app/api/routes/requests.py` con el contrato base de `docs/contracts/api-reference.md`.

**Punto de Control**: La API responde de forma homogénea y alineada con el contrato base del proyecto.

---

## Fase 8: Pulido y Temas Transversales

**Propósito**: Cerrar coherencia transversal, trazabilidad y validación operativa.

- [x] T031 [P] Actualizar la documentación de ejemplos HTTP en `docs/contracts/api-reference.md` con los endpoints de EP-002.
- [x] T032 [P] Alinear la documentación de seguridad y ejecución con los endpoints protegidos en `docs/security.md` y `README.md`.
- [x] T033 [P] Validar que `specs/002-request-api/quickstart.md` describa escenarios de uso completos y verificables.
- [x] T034 [P] Revisar terminología y consistencia de nombres entre `spec.md`, `plan.md`, `data-model.md` y `contracts/`.

---

## Dependencias y Orden de Ejecución

### Dependencias de Fase

- **Preparación (Fase 1)**: Sin dependencias; puede comenzar de inmediato.
- **Fundacional (Fase 2)**: Depende de completar la preparación; bloquea todo el trabajo de historias.
- **Historias de Usuario (Fase 3+)**: Dependen de completar la fase fundacional.
- **Pulido (Fase Final)**: Depende de que las fases principales estén completas.

### Dependencias Entre Historias

- **Historia de Usuario 1 (P1)**: Puede comenzar tras la base fundacional.
- **Historia de Usuario 2 (P1)**: Puede comenzar tras la base fundacional y se beneficia del repositorio ya existente.
- **Historia de Usuario 3 (P1)**: Puede comenzar tras la base fundacional y depende del patrón de listado común.
- **Historia de Usuario 4 (P2)**: Puede comenzar tras la base fundacional y reutiliza la infraestructura de la historia 1.
- **Historia de Usuario 5 (P2)**: Puede comenzar tras las historias anteriores para consolidar consistencia global.

### Dentro de Cada Historia

- Definir esquemas antes de los servicios.
- Servicios antes de endpoints.
- Repositorios antes de la integración final.
- Mantener el contrato de EP-001 como verdad base.

### Oportunidades de Paralelismo

- Las tareas de preparación T001-T003 pueden correr en paralelo.
- Las tareas fundacionales T004-T009 pueden correr en paralelo si tocan archivos distintos.
- Las tareas de US2, US3 y US4 pueden avanzar en paralelo una vez exista la base común.
- Las tareas de pulido T031-T034 pueden correr en paralelo.

---

## Ejemplo de Paralelismo: Historia de Usuario 3

```bash
# Validar listado y paginación en paralelo:
Task: "Definir el esquema de filtros y metadata de paginación en app/schemas/request.py"
Task: "Implementar el repositorio de listados filtrados en app/repositories/request_repository.py"
Task: "Asegurar el orden estable y la metadata de paginación en app/api/routes/requests.py y app/schemas/request.py"
```

---

## Estrategia de Implementación

### MVP Primero (Solo Historia de Usuario 1)

1. Completar la Fase 1: Preparación
2. Completar la Fase 2: Fundacional
3. Completar la Fase 3: Historia de Usuario 1
4. Detenerse y validar creación, validación y conflicto antes de avanzar

### Entrega Incremental

1. Cerrar creación de solicitudes.
2. Cerrar consulta por ID.
3. Cerrar listado con filtros y paginación.
4. Cerrar actualización de estado.
5. Cerrar consistencia de respuestas y errores.
