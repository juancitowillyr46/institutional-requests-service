# Feature Specification: Fundamentos y especificacion del servicio de solicitudes

**Feature Branch**: `[001-request-foundations]`

**Created**: 2026-08-01

**Status**: Draft

**Input**: User description: "EP-001 Fundamentos y especificacion del servicio Institutional Requests Service."

## Aclaraciones

### Sesión 2026-08-01

- P: ¿Qué nivel de contrato debe definir EP-001 frente a EP-002? → R: EP-001 define solo el contrato fundacional: campos, catálogos, estado inicial, formato de error y reglas generales. EP-002 define los endpoints concretos y sus respuestas.

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Contrato funcional base de la solicitud (Prioridad: P1)

Como equipo de desarrollo, necesito definir el contrato funcional base de una solicitud institucional para construir el servicio sobre reglas claras y verificables.

**Por qué esta prioridad**: Es la base de todo el servicio; sin esto no se puede planear ni implementar con consistencia.

**Prueba Independiente**: Se puede validar revisando que la especificación define campos, tipos, obligatoriedad, estado inicial y reglas de error sin ambigüedades.

**Escenarios de Aceptación**:

1. **Dado** que la especificación se revisa por primera vez, **Cuando** se leen los campos de la solicitud, **Entonces** se identifican atributos obligatorios, tipos y restricciones de negocio.
2. **Dado** que se define una solicitud válida, **Cuando** se documenta su comportamiento, **Entonces** el estado inicial queda establecido como `RECEIVED`.

---

### Historia de Usuario 2 - Catálogos y reglas de validación (Prioridad: P1)

Como equipo de desarrollo, necesito definir catálogos cerrados y reglas de validación para evitar valores libres y mantener integridad funcional.

**Por qué esta prioridad**: Los catálogos controlan el lenguaje del dominio y evitan decisiones inconsistentes en las siguientes épicas.

**Prueba Independiente**: Se puede validar que la especificación lista valores permitidos para tipo, estado y prioridad y que exige correo válido y unicidad del identificador externo.

**Escenarios de Aceptación**:

1. **Dado** que se revisan los valores permitidos, **Cuando** se documenta el dominio, **Entonces** solo existen los tipos, estados y prioridades aprobados.
2. **Dado** que llega una solicitud con datos inválidos, **Cuando** se define el contrato de errores, **Entonces** la especificación describe el rechazo sin exponer detalles internos.

---

### Historia de Usuario 3 - Contrato técnico y OpenAPI base (Prioridad: P2)

Como revisor técnico, necesito una referencia clara del contrato técnico para entender cómo se va a consumir y verificar el servicio.

**Por qué esta prioridad**: Permite alinear a quien evalúa el servicio con el comportamiento esperado antes de implementar la API, sin duplicar el contrato operativo que se definirá en EP-002.

**Prueba Independiente**: Se puede validar que la especificación incluye el contrato OpenAPI esperado, la estructura de errores y los códigos HTTP base.

**Escenarios de Aceptación**:

1. **Dado** que se revisa la documentación técnica, **Cuando** se consultan las respuestas esperadas, **Entonces** se identifican códigos HTTP y formato de error coherentes.
2. **Dado** que se consume la API en el futuro, **Cuando** se documenta el contrato, **Entonces** quedan claros los elementos base de request y response.

---

### Historia de Usuario 4 - Decisiones arquitectónicas iniciales (Prioridad: P2)

Como equipo de desarrollo, necesito registrar decisiones arquitectónicas iniciales para evitar que la implementación contradiga la estrategia aprobada.

**Por qué esta prioridad**: Reduce retrabajo y asegura que la siguiente fase respete arquitectura, seguridad y entrega en contenedores.

**Prueba Independiente**: Se puede validar revisando que la especificación referencia arquitectura en capas, JWT, Docker Compose, PostgreSQL y observabilidad.

**Escenarios de Aceptación**:

1. **Dado** que la arquitectura ya fue documentada, **Cuando** se relaciona con la épica, **Entonces** la especificación no contradice el diseño base.
2. **Dado** que se inicia la implementación, **Cuando** se consultan las decisiones base, **Entonces** quedan claras las restricciones obligatorias.

---

### Historia de Usuario 5 - Base de entrega y trazabilidad (Prioridad: P3)

Como revisor técnico, necesito que la especificación deje trazabilidad suficiente para ejecutar el proyecto y comprobar su alineación.

**Por qué esta prioridad**: Facilita la auditoría y prepara el camino para las siguientes épicas de entrega e implementación.

**Prueba Independiente**: Se puede validar que la spec referencia el backlog, la documentación del proyecto y los criterios de éxito.

**Escenarios de Aceptación**:

1. **Dado** que la especificación se completa, **Cuando** se navega el proyecto, **Entonces** existe una ruta clara entre backlog, docs y futura implementación.
2. **Dado** que otro desarrollador se incorpora, **Cuando** lee la especificación, **Entonces** entiende el alcance y los límites del servicio.

### Casos Extremos

- ¿Qué pasa si una regla del backlog entra en conflicto con la documentación arquitectónica ya aprobada?
- ¿Qué pasa si un catálogo necesita ampliarse en el futuro?
- ¿Qué pasa si una interpretación razonable del dominio produce dos estados válidos?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: La especificación DEBE definir el contrato funcional de una solicitud institucional, incluidos los campos requeridos y su significado.
- **FR-002**: La especificación DEBE definir los catálogos cerrados para tipo de solicitud, estado de solicitud y prioridad.
- **FR-003**: La especificación DEBE definir que `external_id` es único y que el estado inicial de la solicitud es `RECEIVED`.
- **FR-004**: La especificación DEBE definir reglas de validación para formato de correo, pertenencia a catálogos y marcas de tiempo generadas por el sistema.
- **FR-005**: La especificación DEBE definir el contrato esperado de errores HTTP y el requisito de no exponer detalles internos de base de datos.
- **FR-006**: La especificación DEBE referenciar el comportamiento base de OpenAPI esperado para el servicio.
- **FR-007**: La especificación DEBE alinearse con la arquitectura documentada, el modelo de seguridad JWT, la ejecución container-first y la estrategia de persistencia en PostgreSQL.
- **FR-008**: La especificación DEBE preservar la trazabilidad hacia los elementos del backlog de esta épica y hacia la documentación del proyecto ya creada.
- **FR-009**: La especificación DEBE contemplar un flujo de autenticación que emite JWT desde credenciales root configuradas por variables de entorno.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Solicitud institucional**: Representa una solicitud recibida por el servicio, con identificador externo, datos del solicitante, categoría, prioridad, estado y marcas de tiempo.
- **Catálogos de solicitud**: Representa los conjuntos aprobados de valores para tipo de solicitud, estado de solicitud y prioridad.
- **Contrato de error**: Representa la forma estandarizada de errores de validación, conflicto, no encontrado y servidor.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: La épica puede revisarse sin requerir preguntas de seguimiento sobre campos obligatorios, estado inicial o valores de catálogo.
- **SC-002**: Cada historia de la épica es testeable de forma independiente solo a partir de la especificación.
- **SC-003**: La especificación aporta suficiente detalle para derivar las siguientes épicas sin contradecir decisiones de arquitectura o seguridad.
- **SC-004**: Un revisor puede identificar el contrato del dominio, el contrato de error y las restricciones arquitectónicas en menos de 10 minutos.
- **SC-005**: No se requieren detalles de implementación para entender el alcance de esta épica.

## Supuestos

- El servicio es un backend independiente y no es multi-tenant.
- JWT se usa para endpoints protegidos del negocio, pero esta épica solo define el contrato base y no la implementación completa.
- El servicio expondrá un endpoint de autenticación para emitir JWT a partir de credenciales root definidas por variables de entorno.
- La contenerización, la estrategia de base de datos y la observabilidad ya están establecidas en la documentación del proyecto y deben respetarse.
- Las siguientes épicas refinarán operaciones de solicitud, persistencia, comportamiento del consumidor y preocupaciones operativas.
