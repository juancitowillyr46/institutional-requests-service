# Diccionario de Datos

Este documento resume los campos persistidos del servicio `institutional-requests-service`.

Convenciones:

- Las columnas de base de datos usan `snake_case`.
- Las propiedades de dominio usan `camelCase`.
- `created_at` y `updated_at` son gestionados por el sistema.

---

## requests

| Campo | Tipo | Nulo | Descripción |
|---|---|---:|---|
| id | UUID | No | Identificador tecnico interno |
| external_id | VARCHAR(120) | No | Identificador unico del sistema de origen |
| request_type | VARCHAR(40) | No | Tipo de solicitud |
| requester_name | VARCHAR(150) | No | Nombre del solicitante |
| requester_email | VARCHAR(255) | No | Correo del solicitante |
| description | TEXT | No | Detalle de la solicitud |
| priority | VARCHAR(20) | No | Prioridad |
| status | VARCHAR(20) | No | Estado actual |
| created_at | TIMESTAMP WITH TIME ZONE | No | Fecha de creacion |
| updated_at | TIMESTAMP WITH TIME ZONE | No | Fecha de actualizacion |

### Restricciones

- `external_id` debe ser unico.
- `request_type` debe pertenecer al catalogo permitido.
- `priority` debe pertenecer al catalogo permitido.
- `status` debe pertenecer al catalogo permitido.
- `requester_email` debe pasar validacion de formato.

### Indices recomendados

- `UNIQUE (external_id)`
- `INDEX (status)`
- `INDEX (request_type)`
- `INDEX (priority)`
- `INDEX (created_at)`

---

## request_types

| Campo | Tipo | Nulo | Descripcion |
|---|---|---:|---|
| code | VARCHAR(40) | No | Codigo tecnico del catalogo |
| name | VARCHAR(80) | No | Nombre visible |
| is_active | BOOLEAN | No | Estado del catalogo |
| created_at | TIMESTAMP WITH TIME ZONE | No | Creacion |
| updated_at | TIMESTAMP WITH TIME ZONE | No | Actualizacion |

---

## request_statuses

| Campo | Tipo | Nulo | Descripcion |
|---|---|---:|---|
| code | VARCHAR(40) | No | Codigo tecnico del estado |
| name | VARCHAR(80) | No | Nombre visible |
| is_active | BOOLEAN | No | Estado del catalogo |
| created_at | TIMESTAMP WITH TIME ZONE | No | Creacion |
| updated_at | TIMESTAMP WITH TIME ZONE | No | Actualizacion |

---

## request_priorities

| Campo | Tipo | Nulo | Descripcion |
|---|---|---:|---|
| code | VARCHAR(20) | No | Codigo tecnico de prioridad |
| name | VARCHAR(40) | No | Nombre visible |
| sort_order | SMALLINT | No | Orden relativo |
| is_active | BOOLEAN | No | Estado del catalogo |
| created_at | TIMESTAMP WITH TIME ZONE | No | Creacion |
| updated_at | TIMESTAMP WITH TIME ZONE | No | Actualizacion |

---

## request_attempt_logs

| Campo | Tipo | Nulo | Descripcion |
|---|---|---:|---|
| id | UUID | No | Identificador tecnico |
| external_request_id | VARCHAR(120) | No | Relacion logica con la solicitud |
| attempt_number | INTEGER | No | Numero de intento |
| http_method | VARCHAR(10) | No | Metodo usado |
| endpoint | VARCHAR(255) | No | Ruta invocada |
| status_code | INTEGER | Si | Codigo HTTP obtenido |
| error_detail | TEXT | Si | Detalle del error |
| response_time_ms | INTEGER | Si | Tiempo de respuesta |
| created_at | TIMESTAMP WITH TIME ZONE | No | Creacion |

---

## Observaciones

- El modelo principal usa una sola tabla transaccional para simplificar la implementacion.
- Los catalogos pueden cargarse por migracion o por script de inicializacion.
- Si se decide no persistir `request_attempt_logs` en el MVP, la tabla puede reservarse como mejora futura sin alterar `requests`.

