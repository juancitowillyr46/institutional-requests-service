# Delivery Traceability

Este documento conecta los entregables de la prueba tecnica con las epicas/specs y con la documentacion operativa del proyecto.

## Mapa de Entregables

| Entregable de la prueba | Documento canonico | Estado |
|---|---|---|
| Código fuente completo | `app/`, `consumer/` | En implementacion |
| Historial de commits descriptivos | `docs/commit-conventions.md` + commits del repo | Alineado |
| Dockerfiles y `docker-compose.yml` | `Dockerfile`, `consumer/Dockerfile`, `docker-compose.yml` | Alineado |
| Archivo `.env.example` | `.env.example` | Alineado |
| Migraciones o script de inicializacion | EP-003 Persistencia e integridad + Alembic | En implementacion |
| Pruebas automatizadas | EP-006 Pruebas automatizadas | Alineado |
| Logs de una ejecucion de ejemplo | `docs/` y `docker compose logs -f` | Alineado |
| Ejemplos de consumo `curl`/Swagger | `README.md`, `docs/contracts/api-reference.md` | Alineado |
| README de ejecucion | `README.md` | Alineado |
| Propuesta AWS de maximo dos paginas | `docs/aws-proposal.md` + EP-008 | Alineado |
| Flujograma de arquitectura | `docs/diagrams/sequence-diagrams.md` + EP-008 | Alineado |

## Cobertura por Epica

| Epica | Alcance |
|---|---|
| EP-001 | Fundamentos del contrato funcional y del dominio de solicitudes |
| EP-002 | API de solicitudes y contrato HTTP |
| EP-003 | Autenticacion JWT y proteccion de endpoints |
| EP-004 | Servicio consumidor independiente |
| EP-005 | Salud, logging y observabilidad |
| EP-006 | Pruebas automatizadas |
| EP-007 | Contenerizacion y entrega local |
| EP-008 | Propuesta AWS y diagrama de arquitectura |

## Notas Operativas

- Las migraciones deben ejecutarse dentro del contenedor `api`.
- El comando de referencia es `docker compose exec api alembic -c /app/alembic.ini upgrade head`.
- La propuesta AWS del punto 5 no reemplaza la entrega local; la complementa.

