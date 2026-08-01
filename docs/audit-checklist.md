# Audit Checklist

Checklist de alineacion entre la prueba tecnica y la documentacion actual del servicio `institutional-requests-service`.

---

| Requerimiento del PDF | Estado actual | Gap o ajuste necesario |
|---|---|---|
| API en Python, FastAPI, Pydantic y SQLAlchemy | Alineado | Ninguno |
| PostgreSQL en contenedor independiente | Alineado | Ninguno |
| Servicio consumidor en otro contenedor | Alineado | Ninguno |
| Docker Compose | Alineado | Ninguno |
| `docker compose up --build` como ejecucion principal | Alineado | Ninguno |
| Migraciones o script de inicializacion | Alineado | Estrategia definida: Alembic para esquema y seeds para catalogos |
| Pruebas automatizadas | Alineado | Casos exigidos mapeados a backlog y contratos |
| Logs persistentes y visibles mediante Docker Compose | Alineado | Definido como stdout estructurado y trazable desde Compose |
| Ejemplos de ejecucion | Alineado | Comandos y salidas de ejemplo documentados en README y API reference |
| README completo | Alineado | README raiz creado y enlazado a la documentacion |
| Documento AWS de maximo dos paginas | Pendiente | Redactarlo en la fase final de documentacion |
| Flujograma de arquitectura | Alineado | Diagramas de secuencia documentados en Mermaid |
| Separacion entre rutas, negocio y persistencia | Alineado | Ninguno |
| Manejo centralizado de excepciones | Alineado | Definido como responsabilidad de `core` + `services` |
| Variables de entorno | Alineado | Ninguno |
| OpenAPI / Swagger | Alineado | Contratos y referencia HTTP documentados |
| Indices en campos usados frecuentemente | Alineado | Definidos en el modelo de datos |
| Evitar duplicados concurrentes | Alineado | Resuelto por unique constraint + manejo de `IntegrityError` |
| Health checks | Alineado | Definidos `/health` y `/health/ready` |
| Servicio consumidor con timeout y reintentos | Alineado | Definido en arquitectura y alcance del consumer |
| No reintentar errores 4xx | Alineado | Definido como regla del consumer |
| Continuar cuando una solicitud falle | Alineado | Definido como comportamiento esperado |
| Seguridad con JWT | Alineado | Estrategia exacta documentada con `HS256`, roles y claims |
| No exponer credenciales en codigo | Alineado | Definido en seguridad operacional |
| `.env.example` | Pendiente en implementacion | Crear el archivo fisico en la fase de infraestructura |
| Historial de commits descriptivo | Alineado | Convencion definida en `docs/commit-conventions.md` |

---

## Remaining Open Item

- Documento AWS de maximo dos paginas.
- `.env.example`
 
Todo lo demas esta alineado y documentado como decision, estrategia o contrato preliminar.  
Los elementos marcados como `Pendiente` en el backlog corresponden a trabajo de implementacion normal y no a vacios de definicion.
