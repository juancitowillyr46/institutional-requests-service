# Modelo de Datos: Fundamentos y especificación del servicio de solicitudes

## Institutional Request

Representa el registro conceptual de solicitud usado por la fundación del servicio.

### Attributes

- `externalId`: unique identifier provided by the source system
- `requestType`: closed catalog value describing the request category
- `requesterName`: human-readable name of the requester
- `requesterEmail`: valid contact email
- `description`: request details
- `priority`: closed catalog value representing urgency
- `status`: closed catalog value representing current lifecycle state
- `createdAt`: system-generated creation timestamp
- `updatedAt`: system-generated update timestamp

### Rules

- `externalId` must be unique.
- `requestType`, `status`, and `priority` must belong to controlled catalogs.
- `status` starts as `RECEIVED`.
- `createdAt` and `updatedAt` are managed by the system.
- `requesterEmail` must be valid.

## Request Catalogs

Representa el vocabulario aprobado para el dominio.

### Catalogs

- **Request Type**
  - `ACCESS_TO_PLATFORM`
  - `TECHNICAL_SUPPORT`
  - `ACADEMIC`
  - `ADMINISTRATIVE`
- **Request Status**
  - `RECEIVED`
  - `IN_PROGRESS`
  - `COMPLETED`
  - `REJECTED`
- **Priority**
  - `LOW`
  - `MEDIUM`
  - `HIGH`

### Rules

- Los valores de catálogo son cerrados salvo que el negocio apruebe explícitamente una expansión futura.
- La terminología de catálogo debe permanecer consistente entre backlog, spec, referencia de API y diseño de base de datos.

## Error Contract

Representa la forma estandarizada de errores de cliente y servidor para el servicio.

### Attributes

- `type`
- `title`
- `status`
- `detail`
- `instance`
- optional validation extensions such as field errors

### Rules

- Los errores no deben exponer detalles internos de SQLAlchemy o PostgreSQL.
- Los conflictos deben expresarse en términos de negocio.
- Los errores de validación deben permanecer orientados a campos y ser accionables.
