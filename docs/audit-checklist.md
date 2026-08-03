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
| Migraciones o script de inicializacion | En validacion | Alembic esta integrado y el comando de referencia queda documentado en `README.md` y `docs/delivery-traceability.md` |
| Pruebas automatizadas | Documentado | `docs/backlog/epics/EP-006-automated-testing.md`, `tests/` |
| Logs visibles mediante Docker Compose | Implementado | `app/core/logging.py`, `app/main.py`, `README.md`, `docs/security.md` |
| Ejemplos de ejecucion | Implementado | `README.md`, `docs/contracts/api-reference.md` |
| README completo | Implementado | `README.md` |
| Documento AWS de maximo dos paginas | Implementado | `docs/aws-proposal.md` |
| Flujograma de arquitectura | Implementado | `docs/diagrams/sequence-diagrams.md`, `docs/aws-proposal.md` |
| Separacion entre rutas, negocio y persistencia | Implementado | `app/api/`, `app/services/`, `app/repositories/`, `app/domain/` |
| Manejo centralizado de excepciones | Implementado | `app/main.py`, `app/core/exceptions.py` |
| Variables de entorno | Implementado | `.env.example`, `app/core/config.py`, `README.md` |
| OpenAPI / Swagger | Implementado | `app/main.py`, `docs/security.md`, `README.md` |
| Indices en campos usados frecuentemente | Implementado | `app/models/`, `docs/database/` |
| Evitar duplicados concurrentes | Implementado | `app/repositories/`, `docs/database/03-data-dictionary.md` |
| Health checks | Implementado | `app/main.py`, `docs/architecture.md`, `README.md` |
| Servicio consumidor con timeout y reintentos | En validacion | El consumer actual usa timeout corto y falla rapido, pero el procesamiento por lote con reintentos reales aun debe materializarse en codigo |
| No reintentar errores 4xx | En validacion | La politica esta definida en docs y pruebas, pero debe verificarse en la nueva logica por lote del consumer |
| Continuar cuando una solicitud falle | En validacion | La continuidad por lote quedo definida en la epica y HUs nuevas, pero falta implementarla en el consumer |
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
