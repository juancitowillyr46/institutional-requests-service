# Modelo de Datos: Salud, logs y observabilidad

## Entidades

### Health check

- `status`
- `component`
- `timestamp`

### Log estructurado

- `level`
- `message`
- `timestamp`
- `correlation_id`
- `service`

### Correlation ID

- `request_id`

## Relaciones

- El health check de readiness depende del estado de PostgreSQL.
- Los logs estructurados deben poder asociarse a una request mediante correlation ID.
- El consumer y el backend deben producir evidencia operativa compatible dentro del stack.

