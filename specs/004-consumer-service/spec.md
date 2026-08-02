# Feature Specification: Servicio consumidor

**Feature Branch**: `[004-consumer-service]`

**Created**: 2026-08-02

**Status**: Draft

**Input**: User description: "EP-004 Servicio consumidor del servicio Institutional Requests Service."

## Clarifications

### Session 2026-08-02

- Q: What HTTP client strategy should the consumer use, and should it retry transient failures automatically? → A: Use `urllib` from the Python standard library, apply a short timeout, and fail immediately without automatic retries.

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Autenticarse y obtener un JWT (Prioridad: P1)

Como sistema consumidor, necesito obtener un JWT válido para poder invocar la API protegida del servicio.

**Por qué esta prioridad**: Sin autenticación no es posible consumir la API de solicitudes ni demostrar integración real.

**Prueba Independiente**: Se puede validar que el consumer solicita credenciales root y obtiene un token utilizable contra la API.

**Escenarios de Aceptación**:

1. **Dado** que el consumer tiene credenciales root válidas, **Cuando** solicita un token, **Entonces** recibe un JWT válido.
2. **Dado** que las credenciales son inválidas, **Cuando** solicita el token, **Entonces** reporta el error de forma clara.

### Historia de Usuario 2 - Consumir endpoints protegidos de la API (Prioridad: P1)

Como sistema consumidor, necesito usar el JWT emitido para invocar los endpoints protegidos del backend.

**Por qué esta prioridad**: Este es el objetivo principal de la integración end-to-end del stack.

**Prueba Independiente**: Se puede validar que el consumer llama al menos a un endpoint protegido y procesa la respuesta sin exponer secretos.

**Escenarios de Aceptación**:

1. **Dado** un JWT válido, **Cuando** el consumer invoca la API protegida, **Entonces** obtiene una respuesta exitosa.
2. **Dado** un JWT ausente, vencido o inválido, **Cuando** el consumer invoca la API, **Entonces** reporta el fallo sin colapsar.

### Historia de Usuario 3 - Reportar fallos de red y autenticación (Prioridad: P2)

Como equipo de desarrollo, necesito que el consumer muestre errores operativos claros para facilitar la revisión técnica.

**Por qué esta prioridad**: La trazabilidad de fallos ayuda a diagnosticar problemas del stack sin revisar código.

**Prueba Independiente**: Se puede validar que timeouts, fallos de conexión y respuestas no exitosas se informan de forma comprensible.

**Escenarios de Aceptación**:

1. **Dado** que el backend no responde, **Cuando** el consumer intenta consumir la API, **Entonces** informa timeout o indisponibilidad.
2. **Dado** que la API devuelve un error de autorización, **Cuando** el consumer procesa la respuesta, **Entonces** informa el rechazo de forma clara.

### Historia de Usuario 4 - Ejecutarse como servicio independiente (Prioridad: P2)

Como revisor técnico, necesito que el consumer se ejecute por separado dentro del stack para verificar la integración operativa.

**Por qué esta prioridad**: Permite demostrar una arquitectura de entrega completa y reproducible.

**Prueba Independiente**: Se puede verificar que el consumer corre como servicio separado y se comunica con el backend por red interna.

**Escenarios de Aceptación**:

1. **Dado** que el stack está levantado, **Cuando** el consumer inicia, **Entonces** corre como un servicio independiente.
2. **Dado** que la solución usa Docker Compose, **Cuando** el consumer se ejecuta, **Entonces** no depende del host para su operación normal.

### Historia de Usuario 5 - Documentar el flujo de uso del consumer (Prioridad: P3)

Como revisor técnico, necesito una guía clara del consumer para poder ejecutar y entender la integración sin ambigüedad.

**Por qué esta prioridad**: La documentación es parte de la entrega y reduce fricción en la evaluación.

**Prueba Independiente**: Se puede validar que el README o quickstart explican cómo usar el consumer y qué esperar de su salida.

**Escenarios de Aceptación**:

1. **Dado** que se revisa la documentación, **Cuando** se busca el flujo del consumer, **Entonces** se entiende cómo ejecutarlo y consumir la API.
2. **Dado** que el consumer falla, **Cuando** se revisa la documentación, **Entonces** existen pistas claras para diagnosticar el problema.

### Casos Extremos

- ¿Qué pasa si el backend tarda en responder al arranque?
- ¿Qué pasa si el token expira antes de consumir la API?
- ¿Qué pasa si la API devuelve un 401, 403 o 500?
- ¿Qué pasa si la red entre consumer y backend no está disponible?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: El consumer DEBE obtener un JWT desde el endpoint de autenticación del backend.
- **FR-002**: El consumer DEBE usar credenciales root configuradas por variables de entorno.
- **FR-003**: El consumer DEBE invocar al menos un endpoint protegido de la API de solicitudes con un JWT válido.
- **FR-004**: El consumer DEBE reportar de forma clara los errores de autenticación, timeout y conectividad.
- **FR-005**: El consumer DEBE ejecutarse como un servicio independiente dentro de Docker Compose.
- **FR-006**: El consumer DEBE evitar almacenar secretos en código o documentación con valores reales.
- **FR-007**: El consumer DEBE mantenerse desacoplado del dominio principal y actuar como sistema externo.
- **FR-008**: La documentación DEBE explicar el flujo de uso del consumer y su propósito dentro de la entrega.
- **FR-009**: La solución DEBE mantenerse alineada con EP-002, EP-003 y EP-007.
- **FR-010**: El consumer DEBE usar `urllib` con timeout corto y fallar de forma inmediata sin reintentos automáticos.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Credenciales root**: Conjunto de valores usados para solicitar el JWT.
- **Token JWT**: Credencial temporal usada por el consumer para consumir la API protegida.
- **Respuesta del consumer**: Resultado operativo que informa éxito o fallo de la interacción.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: Un revisor puede obtener un JWT y consumir la API protegida usando solo la documentación del consumer.
- **SC-002**: Los errores de autenticación y conectividad son reconocibles sin inspeccionar código.
- **SC-003**: El consumer demuestra integración real entre backend y cliente independiente.
- **SC-004**: El consumer se ejecuta como parte del stack contenedorizado sin depender del host.
- **SC-005**: La documentación permite entender el propósito y uso del consumer en menos de 10 minutos.

## Supuestos

- EP-003 ya define el mecanismo de autenticación JWT del backend.
- EP-002 ya expone los endpoints protegidos que el consumer debe invocar.
- EP-007 ya define la entrega container-first del stack.
- El consumer no reemplaza pruebas automatizadas ni lógica de negocio del backend.
