# Relaciones del Dominio

Este documento resume las relaciones persistidas del servicio `institutional-requests-service`.

La solucion es deliberadamente simple porque el dominio gira en torno a una sola entidad transaccional.

---

## Resumen Relacional

```text
Request
├── RequestType
├── RequestStatus
└── RequestPriority

RequestAttemptLog
└── external_request_id -> Request.external_id
```

---

## Relaciones

### Request -> RequestType

- Cardinalidad: `N:1` conceptualmente
- Una solicitud pertenece a un tipo de solicitud del catalogo.

### Request -> RequestStatus

- Cardinalidad: `N:1` conceptualmente
- Una solicitud pertenece a un estado vigente del catalogo.

### Request -> RequestPriority

- Cardinalidad: `N:1` conceptualmente
- Una solicitud pertenece a un nivel de prioridad del catalogo.

### Request -> RequestAttemptLog

- Cardinalidad: `1:N`
- Una solicitud puede tener multiples intentos registrados por el consumidor.

---

## Notas de Implementacion

- El consumo operativo del sistema no requiere relaciones complejas.
- `RequestAttemptLog` es una entidad tecnica para trazabilidad y puede mantenerse separada del dominio transaccional principal.
- Si se decide no persistir el log de intentos, esta tabla puede quedar como futura extension sin impactar el contrato de la API.

