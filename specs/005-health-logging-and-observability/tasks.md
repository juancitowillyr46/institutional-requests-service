# Tasks: Salud, logging y observabilidad

**Input**: Design documents from `/specs/005-health-logging-and-observability/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Fase 1: Preparación (Infraestructura Compartida)

**Propósito**: Preparar la base de observabilidad del servicio.

- [x] T001 Confirmar la estructura del feature en `specs/005-health-logging-and-observability/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` y `tasks.md`.
- [x] T002 Sincronizar `.specify/feature.json` con el directorio canónico `specs/005-health-logging-and-observability`.
- [x] T003 Alinear la documentación operativa con `README.md`, `docs/architecture.md` y `docs/security.md`.

## Fase 2: Fundacional (Prerrequisitos Bloqueantes)

**Propósito**: Establecer la base mínima de health y trazabilidad.

**⚠️ CRÍTICO**: Ninguna historia debe implementarse hasta que esta fase esté lista.

- [x] T004 Definir endpoints de health en `app/main.py` o `app/api/` para estado y readiness.
- [x] T005 Definir middleware o utilidad de correlation ID en `app/middleware/`.
- [x] T006 Definir configuración de logging estructurado en `app/core/logging.py` o equivalente.
- [x] T007 Definir contrato de health y logging en `specs/005-health-logging-and-observability/data-model.md`.
- [x] T008 Definir el contrato documental de validación operativa en `specs/005-health-logging-and-observability/contracts/`.

**Punto de Control**: El backend puede reportar estado y registrar eventos con trazabilidad básica.

## Fase 3: Historia de Usuario 1 - Exponer health checks (Prioridad: P1)

**Objetivo**: Permitir validar el estado y readiness del backend.

**Prueba Independiente**: Se puede consultar health endpoints y verificar si el servicio está vivo y listo.

- [x] T009 [US1] Implementar health endpoint en `app/main.py`.
- [x] T010 [US1] Implementar readiness endpoint en `app/main.py` o `app/api/`.
- [x] T011 [US1] Documentar los endpoints de health en `specs/005-health-logging-and-observability/quickstart.md`.

## Fase 4: Historia de Usuario 2 - Registrar logs estructurados (Prioridad: P1)

**Objetivo**: Registrar eventos operativos útiles para diagnóstico.

**Prueba Independiente**: Se puede ejecutar el servicio y ver logs consistentes en la salida estándar.

- [x] T012 [US2] Implementar configuración de logging estructurado en `app/core/logging.py`.
- [x] T013 [US2] Integrar logging en `app/main.py` y `app/api/`.
- [x] T014 [US2] Verificar que los logs no expongan secretos ni datos sensibles.

## Fase 5: Historia de Usuario 3 - Trazabilidad por request (Prioridad: P2)

**Objetivo**: Correlacionar solicitudes entre consumer y backend.

**Prueba Independiente**: Se puede seguir una misma solicitud mediante correlation ID.

- [x] T015 [US3] Implementar middleware de correlation ID en `app/middleware/`.
- [x] T016 [US3] Propagar correlation ID en respuestas y logs relevantes.
- [x] T017 [US3] Verificar que el consumer refleje o propague el identificador cuando aplique.

## Fase 6: Historia de Usuario 4 - Documentación de validación (Prioridad: P2)

**Objetivo**: Hacer evidente cómo validar salud y logs en local.

**Prueba Independiente**: Un revisor puede seguir la documentación y verificar la observabilidad sin entrar al código.

- [x] T018 [US4] Completar `specs/005-health-logging-and-observability/quickstart.md` con validación de health y logs.
- [x] T019 [US4] Alinear `README.md` con la estrategia de observabilidad del servicio.
- [x] T020 [US4] Alinear ejemplos de revisión en `docs/` con la validación operativa esperada.

## Fase 7: Historia de Usuario 5 - Mantener simplicidad y seguridad (Prioridad: P3)

**Objetivo**: Asegurar que la observabilidad se mantenga ligera y segura.

**Prueba Independiente**: Se puede revisar que no se agregan herramientas pesadas ni exposición de información sensible.

- [x] T021 [US5] Verificar que no se introduzcan herramientas pesadas de observabilidad en `app/` o `docker-compose.yml`.
- [x] T022 [US5] Confirmar que la salida de health y logs no expone credenciales ni secretos.
- [x] T023 [US5] Revisar consistencia terminológica entre `spec.md`, `plan.md`, `research.md`, `data-model.md` y `contracts/`.

## Fase 8: Pulido y Temas Transversales

**Propósito**: Cerrar coherencia transversal y validación operativa.

- [x] T024 [P] Validar que `specs/005-health-logging-and-observability/quickstart.md` describa un flujo completo y verificable.
- [x] T025 [P] Confirmar que los health endpoints y logs siguen siendo simples y local-first.
- [x] T026 [P] Confirmar que no se expongan secretos, tokens completos ni credenciales en `docs/` ni en ejemplos de despliegue.
