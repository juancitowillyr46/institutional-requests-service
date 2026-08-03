# Audit Checklist

Auditoria de alineacion entre la prueba tecnica y el proyecto `institutional-requests-service`.

La tabla resume el estado real del repo con evidencia directa en codigo y documentacion.

## Leyenda

- `Implementado`: existe en codigo y/o documentacion operativa.
- `Documentado`: esta definido en docs y alineado con el alcance.
- `En validacion`: existe la base, pero conviene ejecutar/verificar el flujo end-to-end.

## Auditoria

| Requerimiento del PDF | Estado | Evidencia |
|---|---|---|
| API en Python con FastAPI, Pydantic y SQLAlchemy | Implementado | `README.md`, `app/`, `pyproject.toml` |
| PostgreSQL en contenedor independiente | Implementado | `docker-compose.yml`, `README.md` |
| Servicio consumidor en otro contenedor | Implementado | `consumer/`, `docker-compose.yml`, `README.md` |
| Docker Compose | Implementado | `docker-compose.yml`, `README.md` |
| `docker compose up --build` como ejecucion principal | Implementado | `README.md` |
| Migraciones o script de inicializacion | Implementado | Alembic integrado en `app/alembic/`, `app/alembic.ini`, `docker-compose.yml`; comando de referencia documentado en `README.md` y `docs/delivery-traceability.md` |
| Pruebas automatizadas | Implementado | Hay cobertura para creacion valida, rechazo de datos invalidos, duplicados, consulta existente e inexistente, actualizacion de estado y health checks en `tests/` |
| Logs visibles mediante Docker Compose | Implementado | `app/core/logging.py`, `app/main.py`, `README.md`, `docs/security.md` |
| Ejemplos de ejecucion | Implementado | `README.md`, `docs/contracts/api-reference.md` |
| README completo | Implementado | `README.md` |
| Documento AWS de maximo dos paginas | Implementado | `docs/aws-proposal.md` |
| Flujograma de arquitectura | Implementado | `docs/diagrams/sequence-diagrams.md`, `docs/aws-proposal.md` |
| Separacion entre rutas, negocio y persistencia | Implementado | `app/api/`, `app/services/`, `app/repositories/`, `app/domain/` |
| Manejo centralizado de excepciones | Implementado | `app/main.py`, `app/core/exceptions.py` |
| Variables de entorno | Implementado | `.env.example`, `app/core/config.py`, `README.md` |
| OpenAPI / Swagger | Implementado | `app/main.py` expone `/openapi.json`, `/docs` y el esquema `BearerAuth`; `docs/security.md` documenta el uso de `Authorize`; `README.md` enlaza el flujo |
| Indices en campos usados frecuentemente | Implementado | `app/models/`, `docs/database/` |
| Evitar duplicados concurrentes | Implementado | `app/repositories/`, `docs/database/03-data-dictionary.md` |
| Health checks | Implementado | `app/main.py`, `docs/architecture.md`, `README.md` |
| Servicio consumidor con timeout y reintentos | Implementado | `consumer/client.py`, `consumer/logging.py`, `consumer/main.py`, `docker-compose.yml`, `tests/unit/test_consumer_client.py` |
| No reintentar errores 4xx | Implementado | `consumer/client.py` diferencia 4xx y 5xx, y `tests/unit/test_consumer_client.py` lo valida |
| Continuar cuando una solicitud falle | Implementado | `consumer/client.py` procesa lote completo y `tests/unit/test_consumer_client.py` valida continuidad |
| Seguridad con JWT | Implementado | `app/core/security.py`, `app/api/routes/auth.py`, `docs/security.md` |
| No exponer credenciales en codigo | Implementado | `.env.example`, `docs/security.md`, `README.md` |
| `.env.example` | Implementado | `.env.example` |
| Historial de commits descriptivo | Implementado | `docs/commit-conventions.md` + historial del repo |

## Conclusion

La base funcional y documental principal ya esta implementada y alineada con la prueba tecnica.

El unico punto que conviene seguir verificando en ejecucion es el flujo de migraciones dentro del contenedor `api`, porque depende de la validacion operativa del entorno y no solo de la presencia de los archivos.

## Referencias de entrega

- [`docs/delivery-traceability.md`](./delivery-traceability.md)
- [`README.md`](../README.md)
- [`docs/aws-proposal.md`](./aws-proposal.md)
- [`docs/security.md`](./security.md)
