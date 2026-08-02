# API Principles

La API del servicio `institutional-requests-service` sera una REST API versionada, consistente y orientada a contratos claros.

---

## Base URL

```text
/api/v1
```

---

## API Principles

- REST puro.
- Recursos centrados en `requests`.
- Respuestas consistentes.
- Errores estandarizados.
- Versionado desde el inicio.
- Trazabilidad por request.
- Configuracion por variables de entorno.

---

## General Response Contract

### Success

Las respuestas exitosas usaran el payload del recurso directamente, sin wrapper adicional obligatorio:

```json
{
  "id": "uuid",
  "external_id": "REQ-0001"
}
```

### List Example

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 0,
    "total_pages": 0,
    "has_next": false,
    "has_prev": false
  }
}
```

---

## Error Contract

Los errores se devolveran con un formato consistente tipo ProblemDetails.

```json
{
  "type": "https://api.institutional-requests/errors/validation",
  "title": "Validation Error",
  "status": 422,
  "detail": "Invalid request payload",
  "instance": "/api/v1/requests"
}
```

### Recommended Extensions

Cuando aplique, el error puede incluir:

- `errors` para errores de validacion por campo.
- `traceId` para correlacion con logs.

---

## Common HTTP Headers

```http
Content-Type: application/json
Accept: application/json
X-Request-Id: {optional-correlation-id}
```

---

## Naming Convention

- Query params: `snake_case`.
- Request bodies: `snake_case`.
- Responses JSON: `snake_case`.

---

## Pagination

Los listados deben aceptar paginacion uniforme:

```http
GET /api/v1/requests?page=1&per_page=20
```

Campos soportados:

- `page`
- `per_page`

Nota: filtros adicionales no se consideran parte del contrato base hasta que exista una historia que los documente e implemente.

---

## Filtering and Sorting

Se soportara filtrado basico por query string.

### Example

```http
GET /api/v1/requests?status=RECEIVED&request_type=TECHNICAL_SUPPORT&priority=HIGH
```

### Rules

- Los filtros permitidos deben estar documentados por recurso.
- El ordenamiento debe ser explicito y controlado.
- No se aceptan filtros arbitrarios sin contrato.

---

## Resource Conventions

### Naming

- Nombres en plural.
- Recursos en minuscula.
- IDs como UUID.

### Tenant Behavior

Este servicio no usa `academy_id` ni claims de tenant porque el dominio no es multi-tenant.

---

## Foundation Resources

Los recursos base que deben quedar claros desde el inicio son:

- `health`
- `requests`
- `request-types`
- `request-statuses`
- `request-priorities`
