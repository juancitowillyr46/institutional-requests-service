# Entity Relationship Diagram

El diagrama refleja el modelo relacional minimo del servicio `institutional-requests-service`.

La entidad central es `requests`, mientras que los catalogos controlan los valores permitidos por el contrato de la API.

```mermaid
erDiagram

REQUESTS {
    UUID id
    VARCHAR external_id
    VARCHAR request_type
    VARCHAR requester_name
    VARCHAR requester_email
    TEXT description
    VARCHAR priority
    VARCHAR status
    TIMESTAMPTZ created_at
    TIMESTAMPTZ updated_at
}

REQUEST_TYPES {
    VARCHAR code
    VARCHAR name
    BOOLEAN is_active
    TIMESTAMPTZ created_at
    TIMESTAMPTZ updated_at
}

REQUEST_STATUSES {
    VARCHAR code
    VARCHAR name
    BOOLEAN is_active
    TIMESTAMPTZ created_at
    TIMESTAMPTZ updated_at
}

REQUEST_PRIORITIES {
    VARCHAR code
    VARCHAR name
    SMALLINT sort_order
    BOOLEAN is_active
    TIMESTAMPTZ created_at
    TIMESTAMPTZ updated_at
}

REQUEST_ATTEMPT_LOGS {
    UUID id
    VARCHAR external_request_id
    INTEGER attempt_number
    VARCHAR http_method
    VARCHAR endpoint
    INTEGER status_code
    TEXT error_detail
    INTEGER response_time_ms
    TIMESTAMPTZ created_at
}

REQUEST_TYPES ||--o{ REQUESTS : classifies
REQUEST_STATUSES ||--o{ REQUESTS : states
REQUEST_PRIORITIES ||--o{ REQUESTS : prioritizes
REQUESTS ||--o{ REQUEST_ATTEMPT_LOGS : traces
```

---

## Principios del Modelo

- `requests` concentra la operacion principal del negocio.
- Los catalogos definen el vocabulario valido del dominio.
- `request_attempt_logs` sirve para trazabilidad operativa del consumidor.
- La unicidad de `external_id` es el control principal de integridad.

