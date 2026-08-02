# Quickstart: Salud, logs y observabilidad

## Propósito

Validar salud del backend, revisar logs y confirmar trazabilidad operativa del backend y consumer.

## Prerrequisitos

- Docker instalado
- Docker Compose disponible
- El stack levantado con `docker compose up --build`

## Validaciones mínimas

```bash
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/ready
docker compose logs -f api
docker compose logs -f consumer
```

## Resultado esperado

- `GET /api/v1/health` confirma que el proceso está vivo.
- `GET /api/v1/health/ready` confirma disponibilidad operativa.
- `docker compose logs -f` muestra eventos útiles para depuración en `stdout`/`stderr`.

## Ejemplos

### Health

```bash
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/ready
```

Salida esperada de ejemplo:

```json
{ "status": "ok" }
```

```json
{ "status": "ready" }
```

### Logs

```bash
docker compose logs -f api
```

Salida esperada de ejemplo:

```text
api  | INFO  request_id=7f3c2e1a method=GET path=/api/v1/health status=200
api  | INFO  request_id=7f3c2e1a component=db readiness=ready
```
