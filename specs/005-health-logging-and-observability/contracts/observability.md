# Contrato: Salud, logs y observabilidad

## Objetivo

Documentar el comportamiento esperado de health checks, logs y trazabilidad operativa.

## Contratos esperados

- `GET /api/v1/health` responde estado de vida.
- `GET /api/v1/health/ready` responde estado de disponibilidad operativa.
- Los logs deben ser visibles con `docker compose logs -f`.
- Cada request debe poder asociarse a un correlation ID cuando aplique.
