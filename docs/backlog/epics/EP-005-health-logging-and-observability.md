# EP-005 Salud, logs y observabilidad

## Objetivo

Exponer health checks y logs persistentes que permitan operar y depurar la solucion desde Docker Compose.

## Problema que Resuelve

Sin observabilidad minima, no es posible validar disponibilidad, diagnosticar fallos ni sustentar la solucion con evidencia operativa.

## Valor de Negocio

Mejora la operacion, facilita la sustentacion y demuestra madurez tecnica.

## Actores

Operador tecnico
Revisor tecnico

## Dominios Involucrados

Health
Logging
Observability

## Reglas de Negocio Relacionadas

- `GET /health` debe validar vida del proceso.
- `GET /health/ready` debe verificar conexion con PostgreSQL.
- Los logs deben ser persistentes y visibles via Docker Compose.
- Los logs deben incluir contexto suficiente para trazabilidad.

## Flujo de Negocio

1. La API expone endpoints de salud.
2. La aplicacion emite logs estructurados.
3. Los contenedores preservan y exponen logs.
4. El operador valida disponibilidad y conectividad.

## Historias Candidatas

- Exponer health check basico.
- Exponer health check de readiness.
- Implementar logging estructurado.
- Propagar correlation ID.
- Persistir logs para consulta mediante Compose.

## Base Tecnica de Referencia

- FastAPI middleware.
- Logs JSON.
- Volumen o salida estandar visible.

## Metricas de Exito

- Salud verificable por endpoint.
- Logs consultables por `docker compose logs -f`.

## Fuera de Alcance

- Monitoreo externo completo.
- Stack de observabilidad de produccion.

## Preguntas Abiertas

- ¿Se almacenaran logs en archivo o solo en stdout con driver adecuado?

## MVP

Si.

## Estado

Pendiente.

