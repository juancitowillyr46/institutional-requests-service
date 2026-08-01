# Entidades del Dominio

Este documento describe las entidades persistidas del servicio `institutional-requests-service`.

La propuesta se mantiene intencionalmente compacta para esta prueba tecnica, pero conserva los elementos necesarios para integridad, trazabilidad y operacion.

---

## Request

Tabla: `requests`

Representa una solicitud institucional recibida desde el sistema externo o desde el consumidor de pruebas.

Campos principales:

- `id`
- `external_id`
- `request_type`
- `requester_name`
- `requester_email`
- `description`
- `priority`
- `status`
- `created_at`
- `updated_at`

Responsabilidad:

- Ser la entidad central del dominio.
- Persistir el estado actual de una solicitud.
- Garantizar unicidad del identificador externo.

---

## RequestType

Tabla: `request_types`

Catálogo cerrado de tipos de solicitud.

Valores esperados:

- `ACCESS_TO_PLATFORM`
- `TECHNICAL_SUPPORT`
- `ACADEMIC`
- `ADMINISTRATIVE`

Responsabilidad:

- Restringir los valores permitidos para `request_type`.

---

## RequestStatus

Tabla: `request_statuses`

Catálogo cerrado de estados de procesamiento.

Valores esperados:

- `RECEIVED`
- `IN_PROGRESS`
- `COMPLETED`
- `REJECTED`

Responsabilidad:

- Restringir los valores permitidos para `status`.
- Servir como base documental del flujo de vida de la solicitud.

---

## RequestPriority

Tabla: `request_priorities`

Catálogo cerrado de niveles de prioridad.

Valores esperados:

- `LOW`
- `MEDIUM`
- `HIGH`

Responsabilidad:

- Restringir los valores permitidos para `priority`.

---

## RequestAttemptLog

Tabla: `request_attempt_logs`

Registro operacional opcional para trazabilidad del consumidor.

Campos principales:

- `id`
- `external_request_id`
- `attempt_number`
- `http_method`
- `endpoint`
- `status_code`
- `error_detail`
- `response_time_ms`
- `created_at`

Responsabilidad:

- Guardar evidencia de intentos realizados por el consumidor.
- Facilitar diagnostico y sustentacion.

---

## Observaciones de Modelo

- El dominio principal cabe en una tabla transaccional (`requests`).
- Los catalogos pueden implementarse como enums de dominio, tablas semilla o ambos segun la estrategia final.
- Para la prueba, la version mas practica es usar enums en dominio y restricciones de base sobre columnas de texto o enum nativo de PostgreSQL.
- El modelo evita sobreingenieria y se enfoca en integridad y claridad.

