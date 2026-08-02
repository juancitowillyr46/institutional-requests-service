# Feature Specification: Salud, logs y observabilidad

**Feature Branch**: `[005-health-logging-and-observability]`

**Created**: 2026-08-02

**Status**: Draft

**Input**: User description: "EP-005 Health, logging and observability del servicio Institutional Requests Service."

## Clarifications

### Session 2026-08-02

- Q: What log storage strategy should the service use, and should it persist logs to a local file? → A: Logs only to stdout/stderr, visible with `docker compose logs -f`, with no local file persistence.

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Verificar la salud del backend (Prioridad: P1)

Como revisor técnico, necesito comprobar si el backend está vivo y listo para responder para validar el estado operativo de la solución.

**Por qué esta prioridad**: Sin health checks claros, no es posible diferenciar entre una aplicación caída, una base indisponible o un despliegue incorrecto.

**Prueba Independiente**: Se puede validar que el backend expone endpoints de salud y que el revisor distingue vida del proceso y disponibilidad operativa.

**Escenarios de Aceptación**:

1. **Dado** que el backend está en ejecución, **Cuando** se consulta su health básico, **Entonces** responde indicando que el proceso está vivo.
2. **Dado** que el backend depende de PostgreSQL, **Cuando** la base está disponible, **Entonces** el readiness responde como listo.
3. **Dado** que PostgreSQL no está disponible, **Cuando** se consulta el readiness, **Entonces** refleja indisponibilidad sin exponer detalles sensibles.

### Historia de Usuario 2 - Emitir logs estructurados y trazables (Prioridad: P1)

Como equipo de desarrollo, necesito logs estructurados para entender el comportamiento de la API y depurar incidentes sin entrar al código.

**Por qué esta prioridad**: Los logs son la primera evidencia operativa para revisar fallos, solicitudes y respuestas del sistema.

**Prueba Independiente**: Se puede validar que las peticiones y errores relevantes generan eventos de log útiles y consistentes.

**Escenarios de Aceptación**:

1. **Dado** que llega una request válida, **Cuando** el backend la procesa, **Entonces** genera un log útil para trazabilidad.
2. **Dado** que ocurre un error funcional o técnico, **Cuando** se registra el evento, **Entonces** el log contiene contexto suficiente sin datos sensibles.

### Historia de Usuario 3 - Propagar correlation ID en el flujo (Prioridad: P2)

Como equipo de desarrollo, necesito correlacionar eventos entre requests y logs para seguir el recorrido de una petición.

**Por qué esta prioridad**: La trazabilidad entre consumer y backend facilita diagnóstico y sustentación.

**Prueba Independiente**: Se puede validar que una request incluye un identificador rastreable en logs y respuestas operativas donde aplique.

**Escenarios de Aceptación**:

1. **Dado** que una request entra al backend, **Cuando** se registra el procesamiento, **Entonces** queda asociada a un identificador de trazabilidad.
2. **Dado** que varias requests ocurren en paralelo, **Cuando** se revisan los logs, **Entonces** se pueden diferenciar sin ambigüedad.

### Historia de Usuario 4 - Observar el estado operativo del consumer (Prioridad: P2)

Como revisor técnico, necesito verificar el estado operativo del consumer para entender si la integración completa está funcionando.

**Por qué esta prioridad**: El consumer forma parte del stack y también debe poder revisarse desde la operación.

**Prueba Independiente**: Se puede validar que el consumer expone un estado simple y observable al levantarse.

**Escenarios de Aceptación**:

1. **Dado** que el consumer está corriendo, **Cuando** se consulta su estado, **Entonces** responde con una señal operativa simple.
2. **Dado** que el consumer no pudo completar su flujo, **Cuando** se consulta su estado, **Entonces** refleja el problema de forma clara.

### Historia de Usuario 5 - Validar la observabilidad desde Docker Compose (Prioridad: P3)

Como revisor técnico, necesito consultar salud y logs desde Docker Compose para validar la solución sin herramientas externas.

**Por qué esta prioridad**: La entrega debe ser fácil de revisar con comandos simples.

**Prueba Independiente**: Se puede validar salud y logs usando solo Docker Compose y la documentación del proyecto.

**Escenarios de Aceptación**:

1. **Dado** que el stack está levantado, **Cuando** se ejecuta `docker compose logs -f`, **Entonces** se pueden revisar los logs de backend y consumer.
2. **Dado** que la solución está operativa, **Cuando** se consultan los endpoints de salud, **Entonces** el revisor obtiene evidencia clara del estado del sistema.

### Casos Extremos

- ¿Qué pasa si PostgreSQL tarda en inicializar?
- ¿Qué pasa si una request falla antes de generar el log final?
- ¿Qué pasa si el consumer y el backend generan eventos simultáneos?
- ¿Qué pasa si un health check falla pero el proceso sigue vivo?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: El servicio DEBE exponer un endpoint de health básico para validar que el proceso está vivo.
- **FR-002**: El servicio DEBE exponer un endpoint de readiness que valide la disponibilidad de PostgreSQL.
- **FR-003**: El backend DEBE emitir logs estructurados para requests, respuestas y errores relevantes.
- **FR-004**: Los logs DEBEN incluir contexto suficiente para trazabilidad sin exponer datos sensibles.
- **FR-005**: El servicio DEBE propagar un correlation ID o identificador equivalente por request.
- **FR-006**: El consumer DEBE exponer una señal operativa simple de estado.
- **FR-007**: La solución DEBE permitir validar salud y revisar logs usando Docker Compose.
- **FR-008**: La documentación DEBE explicar cómo consultar salud y cómo revisar logs en local.
- **FR-009**: La solución DEBE mantenerse alineada con EP-002, EP-003, EP-004 y EP-007.
- **FR-010**: Los logs DEBEN emitirse solo a `stdout`/`stderr` y consultarse con `docker compose logs -f`, sin persistencia en archivo local.
- **FR-011**: La documentación DEBE incluir ejemplos concretos de salida de health checks y logs para facilitar la revisión operativa.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Health check**: Señal de vida o disponibilidad del servicio.
- **Log estructurado**: Evento operativo con contexto útil para depuración.
- **Correlation ID**: Identificador que vincula una request con sus eventos de log.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: Un revisor puede distinguir si el backend está vivo y listo solo con los endpoints de salud.
- **SC-002**: Los logs permiten seguir el flujo de una request sin entrar al código.
- **SC-003**: El consumer también aporta evidencia operativa de su estado.
- **SC-004**: La solución se puede revisar con Docker Compose sin herramientas adicionales.
- **SC-005**: La documentación permite validar salud y logs en menos de 10 minutos.

## Supuestos

- EP-002 ya define la API funcional que generará eventos de observabilidad.
- EP-003 ya define la postura de autenticación que debe respetar el logging.
- EP-004 ya provee un consumer independiente que también debe ser observable.
- EP-007 ya define la entrega container-first y la ejecución local con Docker Compose.
