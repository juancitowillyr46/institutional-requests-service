# Institutional Requests Service

`institutional-requests-service` es un backend en Python para gestionar solicitudes institucionales con FastAPI, PostgreSQL y un servicio consumidor independiente.

El proyecto esta pensado desde el inicio para ejecutarse en contenedores con Docker Compose y para ser evaluado mediante una entrega tecnica clara, operable y documentada.

---

## What This Project Solves

Este servicio centraliza el ciclo de vida de solicitudes institucionales y demuestra una implementacion backend con:

- API REST versionada,
- persistencia en PostgreSQL,
- validacion con Pydantic,
- acceso a datos con SQLAlchemy,
- consumer de integración que obtiene JWT y consume endpoints protegidos,
- health checks,
- logs visibles por Docker Compose,
- documentacion tecnica para sustentacion.

---

## Tech Stack

- Python 3.12+
- FastAPI
- Pydantic
- SQLAlchemy 2.x
- Alembic
- PostgreSQL 16+
- Docker
- Docker Compose
- Pytest

---

## Architecture

La solucion sigue una arquitectura en capas:

- `api` expone endpoints HTTP.
- `services` contiene reglas de negocio.
- `repositories` maneja persistencia.
- `domain` centraliza el modelo del negocio.
- `schemas` define contratos Pydantic.
- `core` concentra configuracion, logging y excepciones.
- `consumer` simula el sistema externo y valida la integración end-to-end.

Documentacion relacionada:

- [Arquitectura](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/architecture.md)
- [Contratos API](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/contracts/api-principles.md)
- [Dominio](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/domains/domain-overview.md)
- [Producto](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/product/product-vision.md)
- [Seguridad](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/security.md)

---

## Security Model

La API usara JWT stateless para proteger los endpoints de negocio.

Principios:

- autenticacion sin sesiones,
- tokens firmados,
- validacion de firma, expiracion y formato,
- secretos fuera del codigo,
- logs sin informacion sensible.

El flujo de autenticacion se realiza con un usuario root definido por variables de entorno y un endpoint de emision de token.

El consumer usa `urllib` con timeout corto y falla de forma inmediata sin reintentos automáticos.

La API publica el contrato OpenAPI de FastAPI en `/openapi.json` y la interfaz Swagger UI en `/docs`.

Referencia: [docs/security.md](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/security.md)

---

## Local Run

La solucion debe iniciar con:

```bash
docker compose up --build
```

Servicios esperados:

- `db` expone PostgreSQL en `5432`
- `api` expone la API en `8000`
- `consumer` expone el servicio de apoyo en `8001`

El flujo esperado es:

1. PostgreSQL inicia.
2. Backend espera la disponibilidad de la base.
3. API expone health checks y endpoints.
4. Consumer ejecuta su flujo de apoyo.
5. Logs visibles con:

```bash
docker compose logs -f
```

### Useful Commands

```bash
docker compose up --build
docker compose ps
docker compose logs -f
docker compose down
docker compose exec api alembic upgrade head
```

## Testing Strategy

La suite automatizada vive en `tests/` y se organiza por contrato, integracion y validacion del consumer.

Flujo recomendado:

```bash
pytest
pytest tests/contract
pytest tests/integration
```

La cobertura prioriza primero los flujos criticos del backend y luego el consumer como parte del stack de entrega.

### Example Outputs

```text
$ docker compose ps
NAME                                 IMAGE                              COMMAND                  SERVICE   STATUS          PORTS
institutional-requests-api           institutional-requests-api         "uvicorn app.main:..."  api       Up 12 seconds   0.0.0.0:8000->8000/tcp
institutional-requests-consumer      institutional-requests-consumer    "python -m consumer"     consumer  Up 10 seconds   0.0.0.0:8001->8001/tcp
institutional-requests-db            postgres:16                        "docker-entrypoint..."   db        Up 12 seconds   0.0.0.0:5432->5432/tcp
```

```text
$ docker compose logs -f api
api  | INFO  Starting institutional-requests-service
api  | INFO  Waiting for PostgreSQL health
api  | INFO  Uvicorn running on http://0.0.0.0:8000
```

### Consumer Validation

```bash
curl http://localhost:8001
```

Salida esperada de ejemplo:

```json
{
  "status": "ok",
  "detail": "consumer_completed",
  "protected_status": 200,
  "protected_body": {
    "data": [],
    "meta": {
      "page": 1,
      "per_page": 20,
      "total": 0,
      "total_pages": 1,
      "has_next": false,
      "has_prev": false
    }
  }
}
```

---

## Commit Convention

Se recomienda usar Conventional Commits.

Referencia: [docs/commit-conventions.md](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/commit-conventions.md)

---

## Project Documentation

- [Backlog](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/backlog/README.md)
- [Arquitectura](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/architecture.md)
- [Contratos](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/contracts/api-reference.md)
- [Dominios](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/domains/domain-overview.md)
- [Producto](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/product/product-vision.md)
- [Seguridad](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/security.md)
- [Diagramas de secuencia](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/diagrams/sequence-diagrams.md)
- [Checklist de auditoria](/home/juan-rodas/projects/playertech/institutional-requests-service/docs/audit-checklist.md)

---

## Delivery Expectations

La entrega final debera incluir:

- codigo fuente completo,
- Dockerfiles,
- `docker-compose.yml`,
- `.env.example`,
- migraciones,
- pruebas automatizadas,
- logs de ejemplo,
- ejemplos de consumo,
- README completo,
- documento AWS,
- flujograma de arquitectura.
