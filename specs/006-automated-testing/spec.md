# Feature Specification: Pruebas automatizadas

**Feature Branch**: `[006-automated-testing]`

**Created**: 2026-08-02

**Status**: Draft

**Input**: User description: "EP-006 Pruebas automatizadas del servicio Institutional Requests Service."

## Clarifications

### Session 2026-08-02

- Q: What scope should the automated test suite prioritize first, and should it cover the consumer flow as part of the baseline? → A: Prioritize the critical backend flows first, and include the consumer flow in the baseline suite because it is part of the delivery stack.

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Validar la API de solicitudes (Prioridad: P1)

Como equipo de desarrollo, necesito pruebas automatizadas para los flujos principales de la API de solicitudes para detectar regresiones rápido.

**Por qué esta prioridad**: La API es el contrato principal del servicio y debe permanecer estable ante cambios.

**Prueba Independiente**: Se puede ejecutar la suite y comprobar creación, consulta, listado y actualización de solicitudes con resultados esperados.

**Escenarios de Aceptación**:

1. **Dado** que la API está disponible, **Cuando** se ejecutan las pruebas principales, **Entonces** se verifican los flujos críticos de solicitudes.
2. **Dado** que un cambio rompe un comportamiento esperado, **Cuando** se ejecutan las pruebas, **Entonces** el fallo queda detectado de forma clara.

### Historia de Usuario 2 - Validar autenticación JWT (Prioridad: P1)

Como equipo de desarrollo, necesito pruebas automatizadas para el flujo JWT para asegurar que la seguridad no se rompa.

**Por qué esta prioridad**: Sin autenticación confiable, los endpoints protegidos pierden valor y seguridad.

**Prueba Independiente**: Se puede validar que la emisión, validación y rechazo de tokens cubren los casos exitosos y fallidos.

**Escenarios de Aceptación**:

1. **Dado** que las credenciales root son válidas, **Cuando** se ejecutan las pruebas de auth, **Entonces** se obtiene un JWT utilizable.
2. **Dado** que el token es inválido, vencido o ausente, **Cuando** se valida el acceso, **Entonces** la prueba confirma el rechazo esperado.

### Historia de Usuario 3 - Validar persistencia e integridad (Prioridad: P1)

Como equipo de desarrollo, necesito pruebas para la persistencia real y la integridad de datos para asegurar que la base de datos se comporte como fuente de verdad.

**Por qué esta prioridad**: La integridad de la base evita corrupción de datos y comportamientos inconsistentes.

**Prueba Independiente**: Se puede validar que la persistencia respeta unicidad, conflictos controlados y reglas de datos.

**Escenarios de Aceptación**:

1. **Dado** que se persiste una solicitud válida, **Cuando** se consulta luego, **Entonces** el dato sigue disponible en la base.
2. **Dado** que se intenta duplicar una identidad única, **Cuando** se ejecuta la prueba, **Entonces** se confirma el conflicto controlado.

### Historia de Usuario 4 - Validar health y observabilidad básica (Prioridad: P2)

Como revisor técnico, necesito pruebas automatizadas para health checks y trazabilidad básica para revisar el estado operativa del sistema.

**Por qué esta prioridad**: La observabilidad también debe ser verificable por pruebas y no solo por revisión manual.

**Prueba Independiente**: Se puede ejecutar la suite y validar que health, readiness y trazabilidad básica siguen funcionando.

**Escenarios de Aceptación**:

1. **Dado** que el backend está activo, **Cuando** se ejecutan las pruebas de health, **Entonces** se confirma vida y readiness según corresponda.
2. **Dado** que una request se procesa, **Cuando** se validan los eventos de soporte, **Entonces** se confirma trazabilidad básica.

### Historia de Usuario 5 - Validar el consumer y la suite en contenedor (Prioridad: P2)

Como revisor técnico, necesito pruebas que cubran el consumer y la ejecución en contenedor para validar la entrega completa.

**Por qué esta prioridad**: El consumer forma parte del stack y la suite debe poder correr en local y en contenedores.

**Prueba Independiente**: Se puede validar que el consumer obtiene JWT, consume la API y que la suite se ejecuta en un entorno reproducible.

**Escenarios de Aceptación**:

1. **Dado** que el consumer y backend están disponibles, **Cuando** corre la prueba de integración, **Entonces** se confirma el flujo end-to-end.
2. **Dado** que la suite se ejecuta en local o contenedor, **Cuando** termina, **Entonces** el resultado es reproducible y entendible.
3. **Dado** que el backend no responde o falla la conexión, **Cuando** corre la cobertura del consumer, **Entonces** la suite confirma fallo inmediato sin reintentos automáticos.

### Casos Extremos

- ¿Qué pasa si la base de datos no está disponible al iniciar pruebas?
- ¿Qué pasa si el JWT expira durante un flujo de integración?
- ¿Qué pasa si un endpoint protegido responde 401 o 500?
- ¿Qué pasa si el consumer no puede conectarse al backend?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: La suite DEBE cubrir los flujos críticos de la API de solicitudes.
- **FR-002**: La suite DEBE validar autenticación JWT con casos exitosos y fallidos.
- **FR-003**: La suite DEBE validar persistencia e integridad de datos.
- **FR-004**: La suite DEBE incluir pruebas para health checks y observabilidad básica.
- **FR-005**: La suite DEBE cubrir el flujo principal del consumer.
- **FR-006**: La suite DEBE poder ejecutarse en local y en contenedores.
- **FR-007**: La documentación DEBE explicar cómo ejecutar y entender la suite de pruebas.
- **FR-008**: La estrategia DEBE mantener la suite simple, reproducible y fácil de mantener.
- **FR-009**: La solución DEBE mantenerse alineada con EP-001, EP-002, EP-003, EP-004, EP-005 y EP-007.
- **FR-010**: La cobertura DEBE priorizar backend crítico primero y luego el flujo del consumer como parte del stack de entrega.
- **FR-011**: La cobertura del consumer DEBE validar fallo inmediato ante timeout o indisponibilidad, sin reintentos automáticos.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Caso de prueba**: Verificación automatizada de un comportamiento esperado.
- **Suite de pruebas**: Conjunto ejecutable de validaciones para el sistema.
- **Flujo end-to-end**: Escenario que conecta backend, consumer, seguridad y persistencia.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: Un revisor puede ejecutar la suite y validar los flujos críticos sin intervención manual.
- **SC-002**: La suite detecta fallos de API, auth o persistencia de forma clara.
- **SC-003**: El consumer también queda cubierto por pruebas automatizadas.
- **SC-004**: La documentación permite ejecutar la suite en menos de 10 minutos.
- **SC-005**: La validación funciona tanto en local como dentro del stack contenedorizado.
- **SC-006**: La suite confirma que el consumer falla de forma inmediata cuando el backend no responde, sin reintentos automáticos.

## Supuestos

- EP-001 ya definió el contrato fundacional de la solicitud.
- EP-002 ya expone la API de solicitudes.
- EP-003 ya implementa persistencia e integridad.
- EP-004 ya provee el consumer independiente.
- EP-005 ya expone health checks, logging y observabilidad básica.
- EP-007 ya define la entrega container-first.
