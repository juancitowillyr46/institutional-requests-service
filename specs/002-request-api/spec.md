# Feature Specification: API de solicitudes

**Feature Branch**: `[002-request-api]`

**Created**: 2026-08-01

**Status**: Draft

**Input**: User description: "EP-002 API de solicitudes del servicio Institutional Requests Service."

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Crear solicitud institucional (Prioridad: P1)

Como sistema consumidor, necesito registrar una solicitud institucional para iniciar su procesamiento dentro del servicio.

**Por qué esta prioridad**: Es el flujo principal de entrada del servicio y habilita el resto de las operaciones sobre la solicitud.

**Prueba Independiente**: Se puede validar creando una solicitud con datos válidos y confirmando que queda persistida con estado inicial `RECEIVED`.

**Escenarios de Aceptación**:

1. **Dado** una solicitud con datos válidos, **Cuando** se envía al servicio, **Entonces** se crea correctamente y retorna una respuesta exitosa.
2. **Dado** un `external_id` ya registrado, **Cuando** se intenta crear otra solicitud con el mismo identificador, **Entonces** el servicio responde con conflicto.
3. **Dado** un payload con datos inválidos, **Cuando** se intenta crear la solicitud, **Entonces** el servicio rechaza la operación con un error de validación.

---

### Historia de Usuario 2 - Consultar solicitud por ID (Prioridad: P1)

Como sistema consumidor, necesito consultar una solicitud por su identificador para revisar su estado y contenido completo.

**Por qué esta prioridad**: Es el flujo básico de recuperación de información y permite verificar el resultado de una creación previa.

**Prueba Independiente**: Se puede validar consultando una solicitud existente y confirmando que retorna detalle completo; si no existe, debe responder no encontrado.

**Escenarios de Aceptación**:

1. **Dado** que la solicitud existe, **Cuando** se consulta por su ID, **Entonces** el servicio retorna el detalle completo.
2. **Dado** que la solicitud no existe, **Cuando** se consulta por su ID, **Entonces** el servicio responde con not found.

---

### Historia de Usuario 3 - Listar solicitudes con filtros y paginación (Prioridad: P1)

Como sistema consumidor, necesito listar solicitudes con filtros para revisar conjuntos de resultados de forma controlada.

**Por qué esta prioridad**: Permite navegación operativa y consulta masiva sin exponer toda la información sin límites.

**Prueba Independiente**: Se puede validar listando solicitudes con filtros combinables y confirmando que la respuesta incluye paginación estable.

**Escenarios de Aceptación**:

1. **Dado** que existen varias solicitudes, **Cuando** se aplica un filtro por estado, tipo o prioridad, **Entonces** el servicio retorna solo los registros que cumplen la condición.
2. **Dado** que el resultado supera el tamaño de página, **Cuando** se solicita la lista, **Entonces** el servicio retorna metadata de paginación.
3. **Dado** que no se envían filtros, **Cuando** se solicita la lista, **Entonces** el servicio retorna el conjunto paginado por defecto.

---

### Historia de Usuario 4 - Actualizar el estado de una solicitud (Prioridad: P2)

Como sistema consumidor, necesito actualizar el estado de una solicitud para reflejar su avance en el ciclo de vida.

**Por qué esta prioridad**: El cambio de estado es una operación clave, pero depende de que la creación y la consulta ya estén disponibles.

**Prueba Independiente**: Se puede validar actualizando únicamente el estado y confirmando que `updated_at` cambia y el registro queda actualizado.

**Escenarios de Aceptación**:

1. **Dado** que la solicitud existe, **Cuando** se envía un nuevo estado válido, **Entonces** el servicio actualiza solo el estado.
2. **Dado** que la solicitud no existe, **Cuando** se intenta actualizar el estado, **Entonces** el servicio responde con not found.
3. **Dado** que el estado enviado no pertenece al catálogo, **Cuando** se intenta actualizar, **Entonces** el servicio rechaza la operación.

---

### Historia de Usuario 5 - Respuestas HTTP consistentes (Prioridad: P2)

Como revisor técnico, necesito que los endpoints respondan con contratos consistentes para poder consumir y probar la API sin ambigüedad.

**Por qué esta prioridad**: Asegura una experiencia de integración estable y evita inconsistencias entre endpoints.

**Prueba Independiente**: Se puede validar revisando que los endpoints usan el mismo patrón de respuesta y el mismo contrato de errores.

**Escenarios de Aceptación**:

1. **Dado** cualquier endpoint exitoso, **Cuando** se construye la respuesta, **Entonces** mantiene una forma consistente.
2. **Dado** cualquier error esperado, **Cuando** se devuelve la respuesta, **Entonces** el mensaje no expone detalles internos de base de datos.

---

### Casos Extremos

- ¿Qué pasa si llegan dos solicitudes concurrentes con el mismo `external_id`?
- ¿Qué pasa si se pide una página fuera del rango disponible?
- ¿Qué pasa si se intenta filtrar por un valor fuera de catálogo?
- ¿Qué pasa si el token JWT es inválido o no tiene permisos?
- ¿Qué pasa si el sistema consumidor falla temporalmente y vuelve a reintentar más tarde?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: El servicio DEBE permitir crear solicitudes institucionales con datos válidos.
- **FR-002**: El servicio DEBE impedir duplicados por `external_id` y responder con conflicto cuando ocurra una colisión.
- **FR-003**: El servicio DEBE permitir consultar una solicitud por ID y responder con no encontrado cuando no exista.
- **FR-004**: El servicio DEBE permitir listar solicitudes con filtros combinables por estado, tipo y prioridad.
- **FR-005**: El servicio DEBE permitir paginación estable en listados.
- **FR-006**: El servicio DEBE permitir actualizar únicamente el estado de una solicitud.
- **FR-007**: El servicio DEBE rechazar estados fuera del catálogo aprobado.
- **FR-008**: El servicio DEBE devolver respuestas HTTP consistentes con el contrato base del proyecto.
- **FR-009**: El servicio DEBE usar el contrato de error definido en EP-001 y no exponer detalles internos de persistencia.
- **FR-010**: El servicio DEBE exigir autenticación JWT para los endpoints de negocio.
- **FR-011**: El servicio DEBE mantener alineación con la arquitectura en capas, Docker Compose, PostgreSQL y la estrategia de trazabilidad del proyecto.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Solicitud institucional**: Representa el registro persistido que puede crearse, consultarse, listarse y actualizarse.
- **Catálogos de solicitud**: Representa los valores válidos para tipo, estado y prioridad usados por la API.
- **Contrato de respuesta**: Representa la forma consistente de respuestas exitosas y de error.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: Un revisor puede crear, consultar, listar y actualizar solicitudes siguiendo únicamente la especificación de esta épica.
- **SC-002**: Los errores de entrada, conflicto, no encontrado y autorización se pueden validar de forma independiente.
- **SC-003**: La especificación permite derivar tareas técnicas sin volver a definir el contrato fundacional de EP-001.
- **SC-004**: Los listados retornan filtros y paginación de manera consistente y verificable.
- **SC-005**: La documentación de API queda alineada con el comportamiento esperado y con el contrato base aprobado.

## Supuestos

- EP-001 ya define los campos base, catálogos, estado inicial, contrato de error y restricciones arquitectónicas.
- La autenticación JWT ya está aprobada como postura del servicio, aunque la emisión/consumo concreto se materializa en la implementación.
- Los endpoints de esta épica serán la primera superficie operativa real del servicio.
- La paginación y el filtrado deben mantenerse simples y predecibles para la evaluación técnica.
