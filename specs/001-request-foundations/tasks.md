# Tareas: Fundamentos y especificación del servicio de solicitudes

**Entrada**: Documentos de diseño desde `/specs/001-request-foundations/`

**Prerrequisitos**: plan.md (obligatorio), spec.md (obligatorio para historias de usuario), research.md, data-model.md, contracts/

## Fase 1: Preparación (Infraestructura Compartida)

**Propósito**: Preparar el espacio de trabajo de la spec y mantenerlo alineado con la documentación canónica.

- [ ] T001 Confirmar la estructura del directorio de la spec en `specs/001-request-foundations/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md` y `contracts/`.
- [ ] T002 Sincronizar los metadatos de la feature en `.specify/feature.json` con el directorio canónico `specs/EP-001-initial-specification`.

---

## Fase 2: Fundacional (Prerrequisitos Bloqueantes)

**Propósito**: Establecer el contrato base y las restricciones que todas las épicas posteriores deben respetar.

**⚠️ CRÍTICO**: Ninguna épica posterior debe contradecir estas decisiones fundacionales.

- [ ] T003 Reconciliar el contrato fundacional de la solicitud en `specs/001-request-foundations/spec.md` con las docs de producto, dominio, seguridad y arquitectura bajo `docs/`.
- [ ] T004 Normalizar el vocabulario de la solicitud y las definiciones de catálogo en `specs/001-request-foundations/data-model.md` para que coincidan con la documentación canónica.
- [ ] T005 Alinear el contrato de error en `specs/001-request-foundations/contracts/error-contract.md` con los principios globales de API en `docs/contracts/api-principles.md`.
- [ ] T006 Alinear las notas de OpenAPI en `specs/001-request-foundations/contracts/openapi-notes.md` con la referencia API global en `docs/contracts/api-reference.md`.
- [ ] T007 Validar que la spec fundacional separa explícitamente el alcance de EP-001 del comportamiento de endpoints de EP-002 en `specs/001-request-foundations/spec.md`.
- [ ] T008 Validar la guía rápida en `specs/001-request-foundations/quickstart.md` contra las restricciones documentadas de entrega container-first y JWT.

**Punto de Control**: La fundación está lista y las épicas posteriores pueden especificarse sin conflictos de alcance.

---

## Fase 3: Historia de Usuario 1 - Contrato funcional base de la solicitud (Prioridad: P1)

**Objetivo**: Definir el contrato funcional base de una solicitud institucional con campos requeridos, significado y expectativas iniciales del ciclo de vida.

**Prueba Independiente**: Un revisor puede confirmar los campos requeridos, sus significados y el estado inicial directamente desde la spec, sin necesitar detalles de endpoints.

- [ ] T009 [US1] Refinar la descripción de la solicitud institucional y la semántica de sus campos requeridos en `specs/001-request-foundations/spec.md`.
- [ ] T010 [US1] Confirmar el estado inicial del ciclo de vida `RECEIVED` en `specs/001-request-foundations/spec.md` y `specs/001-request-foundations/data-model.md`.
- [ ] T011 [US1] Asegurar que los escenarios de aceptación en `specs/001-request-foundations/spec.md` cubren el contrato base de forma clara e independiente.

**Punto de Control**: El contrato funcional de una solicitud institucional se entiende y se puede revisar por sí solo.

---

## Fase 4: Historia de Usuario 2 - Catálogos y reglas de validación (Prioridad: P1)

**Objetivo**: Definir catálogos cerrados y reglas de validación para tipo, estado, prioridad, correo, unicidad y marcas de tiempo generadas por el sistema.

**Prueba Independiente**: Un revisor puede verificar que los valores permitidos y las reglas de validación son explícitos y no ambiguos.

- [ ] T012 [US2] Confirmar los catálogos cerrados para tipo de solicitud, estado de solicitud y prioridad en `specs/001-request-foundations/data-model.md`.
- [ ] T013 [US2] Confirmar las reglas de unicidad y validación para `externalId`, correo y marcas de tiempo generadas por el sistema en `specs/001-request-foundations/spec.md` y `specs/001-request-foundations/data-model.md`.
- [ ] T014 [US2] Asegurar que los casos extremos en `specs/001-request-foundations/spec.md` cubren la evolución futura de catálogos y las interpretaciones conflictivas del dominio.

**Punto de Control**: Las reglas de catálogo y validación están acotadas y son testeables.

---

## Fase 5: Historia de Usuario 3 - Contrato técnico y OpenAPI base (Prioridad: P2)

**Objetivo**: Definir la forma esperada del contrato técnico, el comportamiento base de errores y las expectativas de OpenAPI sin duplicar el comportamiento de los endpoints.

**Prueba Independiente**: Un revisor puede identificar las expectativas base del contrato HTTP, los patrones de error y los límites de documentación de la API.

- [ ] T015 [US3] Validar que `specs/001-request-foundations/contracts/error-contract.md` describe categorías de error estables y una forma de mensaje agnóstica de la base de datos.
- [ ] T016 [US3] Validar que `specs/001-request-foundations/contracts/openapi-notes.md` delimita claramente las expectativas fundacionales de OpenAPI.
- [ ] T017 [US3] Asegurar que la historia técnica en `specs/001-request-foundations/spec.md` se mantiene alineada con las notas de contrato y no define operaciones de endpoint de EP-002.

**Punto de Control**: El contrato técnico fundacional es claro y suficiente para soportar la épica posterior de API.

---

## Fase 6: Historia de Usuario 4 - Decisiones arquitectónicas iniciales (Prioridad: P2)

**Objetivo**: Registrar las decisiones arquitectónicas y operativas que el resto del servicio debe respetar.

**Prueba Independiente**: Un revisor puede confirmar que la spec referencia la arquitectura, la postura JWT, la entrega container-first y la estrategia de persistencia en PostgreSQL.

- [ ] T018 [US4] Validar la alineación arquitectónica entre `specs/001-request-foundations/spec.md` y `docs/architecture.md`.
- [ ] T019 [US4] Validar la alineación de seguridad entre `specs/001-request-foundations/spec.md` y `docs/security.md`.
- [ ] T020 [US4] Validar la alineación de entrega entre `specs/001-request-foundations/spec.md` y las reglas de ejecución container-first documentadas en `README.md` y `docs/architecture.md`.

**Punto de Control**: La spec fundacional está alineada con la arquitectura y las restricciones operativas aprobadas.

---

## Fase 7: Historia de Usuario 5 - Base de entrega y trazabilidad (Prioridad: P3)

**Objetivo**: Asegurar que la spec pueda usarse como punto de partida trazable para specs posteriores, planificación e implementación.

**Prueba Independiente**: Un revisor puede navegar desde el backlog hasta la documentación y la spec, y entender cómo debe evolucionar el proyecto.

- [ ] T021 [US5] Confirmar que las referencias del backlog para EP-001 en `docs/backlog/README.md` y los archivos de épica/historia relacionados permanecen consistentes con la spec.
- [ ] T022 [US5] Verificar que la guía de trazabilidad y auditoría en `docs/audit-checklist.md` refleje las decisiones fundacionales actuales.
- [ ] T023 [US5] Asegurar que la spec incluya suficiente contexto para que un desarrollador futuro pueda comenzar EP-002 sin confusión de alcance.

**Punto de Control**: La spec es trazable, revisable y está lista para anclar épicas futuras.

---

## Fase 8: Pulido y Temas Transversales

**Propósito**: Última pasada de consistencia entre los documentos de la feature.

- [ ] T024 [P] Alinear la terminología entre `spec.md`, `plan.md`, `data-model.md` y `contracts/` para usar términos canónicos de forma consistente.
- [ ] T025 [P] Revisar el formato y los enlaces dentro de `specs/001-request-foundations/` para mejorar legibilidad y navegación.
- [ ] T026 [P] Validar `quickstart.md` como guía mínima para que un revisor entienda la fundación de la feature.

---

## Dependencias y Orden de Ejecución

### Phase Dependencies

- **Preparación (Fase 1)**: Sin dependencias; puede comenzar de inmediato.
- **Fundacional (Fase 2)**: Depende de completar la preparación; bloquea todo el trabajo de historias.
- **Historias de Usuario (Fase 3+)**: Dependen de completar la fase fundacional.
- **Pulido (Fase Final)**: Depende de que las fases principales estén completas.

### User Story Dependencies

- **Historia de Usuario 1 (P1)**: Puede comenzar tras la fase fundacional.
- **Historia de Usuario 2 (P1)**: Puede comenzar tras la fase fundacional.
- **Historia de Usuario 3 (P2)**: Puede comenzar tras la fase fundacional y se beneficia de las decisiones de contrato base previas.
- **Historia de Usuario 4 (P2)**: Puede comenzar tras la fase fundacional y depende de las docs de arquitectura y seguridad.
- **Historia de Usuario 5 (P3)**: Puede comenzar cuando las validaciones de las historias previas estén resueltas.

### Within Each User Story

- Validar primero los documentos relevantes.
- Mantener el contrato fundacional separado del trabajo específico de endpoints.
- Preservar la alineación con backlog, arquitectura, seguridad y documentación de producto.

### Parallel Opportunities

- Las tareas de preparación T001-T002 pueden correr en paralelo.
- Las tareas fundacionales T003-T008 pueden correr en paralelo si tocan documentos distintos.
- Las tareas dentro de cada historia pueden correr en paralelo si no editan la misma sección.
- Las tareas de pulido T024-T026 pueden correr en paralelo.

---

## Parallel Example: User Story 2

```bash
# Validar catálogos y reglas de validación juntas:
Tarea: "Confirmar los catálogos cerrados para tipo de solicitud, estado de solicitud y prioridad en specs/001-request-foundations/data-model.md"
Tarea: "Confirmar las reglas de unicidad y validación para externalId, correo y marcas de tiempo generadas por el sistema en specs/001-request-foundations/spec.md y specs/001-request-foundations/data-model.md"
Tarea: "Asegurar que los casos extremos en specs/001-request-foundations/spec.md cubren la evolución futura de catálogos y las interpretaciones conflictivas del dominio"
```

---

## Implementation Strategy

### MVP Primero (Solo Historia de Usuario 1)

1. Completar la Fase 1: Preparación
2. Completar la Fase 2: Fundacional
3. Completar la Fase 3: Historia de Usuario 1
4. Detenerse y validar el contrato fundacional de la solicitud antes de avanzar

### Entrega Incremental

1. Cerrar el contrato funcional.
2. Cerrar validación y catálogos.
3. Cerrar notas del contrato técnico.
4. Cerrar alineación de arquitectura y seguridad.
5. Cerrar trazabilidad y consistencia.
