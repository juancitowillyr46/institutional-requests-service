# API Reference

Este documento sera la referencia operativa de la API HTTP del servicio `institutional-requests-service`.

La convencion general de respuestas y errores esta definida en `docs/contracts/api-principles.md`.

El acceso a los endpoints protegidos requiere un JWT emitido por el propio servicio con `POST /api/v1/auth/token`.

---

## Canonical Use

Para trabajo individual y validacion manual, este documento debe considerarse la referencia HTTP operativa principal junto con la coleccion de ejemplos.

---

## List Response Strategy

Los listados que alimentan tablas o grids usan:

- `data` como arreglo de DTOs resumidos
- `meta` con informacion de paginacion

Ejemplo:

```json
{
  "data": [
    {
      "id": "uuid",
      "externalId": "REQ-0001",
      "requestType": "TECHNICAL_SUPPORT",
      "requesterName": "Juan Perez",
      "requesterEmail": "juan@example.com",
      "priority": "HIGH",
      "status": "RECEIVED",
      "createdAt": "2026-08-01T12:00:00Z"
    }
  ],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 1,
    "total_pages": 1,
    "has_next": false,
    "has_prev": false
  }
}
```

---

## Core Resources

### Authentication

#### Issue Token

```http
POST /api/v1/auth/token
```

Headers:

```http
Content-Type: application/json
Accept: application/json
```

Request:

```json
{
  "username": "root",
  "password": "********"
}
```

Example command:

```bash
curl -X POST http://localhost:8000/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username":"root","password":"********"}'
```

Example output:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

### Health

#### Liveness

```http
GET /api/v1/health
```

Respuesta:

```json
{
  "data": {
    "status": "ok",
    "service": "institutional-requests-service"
  },
  "meta": {}
}
```

Example command:

```bash
curl -s http://localhost:8000/api/v1/health
```

Example output:

```json
{"data":{"status":"ok","service":"institutional-requests-service"},"meta":{}}
```

#### Readiness

```http
GET /api/v1/health/ready
```

Respuesta:

```json
{
  "data": {
    "status": "ready",
    "database": "up"
  },
  "meta": {}
}
```

Example command:

```bash
curl -s http://localhost:8000/api/v1/health/ready
```

Example output:

```json
{"data":{"status":"ready","database":"up"},"meta":{}}
```

### Requests

#### Create Request

```http
POST /api/v1/requests
```

Headers:

```http
Authorization: Bearer <jwt>
Content-Type: application/json
Accept: application/json
```

Request:

```json
{
  "externalId": "REQ-0001",
  "requestType": "TECHNICAL_SUPPORT",
  "requesterName": "Juan Perez",
  "requesterEmail": "juan@example.com",
  "description": "Problema de acceso a la plataforma",
  "priority": "HIGH"
}
```

Example command:

```bash
curl -X POST http://localhost:8000/api/v1/requests \
  -H "Authorization: Bearer ${JWT_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "externalId": "REQ-0001",
    "requestType": "TECHNICAL_SUPPORT",
    "requesterName": "Juan Perez",
    "requesterEmail": "juan@example.com",
    "description": "Problema de acceso a la plataforma",
    "priority": "HIGH"
  }'
```

Example output:

```json
{
  "data": {
    "id": "3f0f3c8d-7c8d-4f10-aad4-2b6d6c3d8c3a",
    "externalId": "REQ-0001",
    "requestType": "TECHNICAL_SUPPORT",
    "requesterName": "Juan Perez",
    "requesterEmail": "juan@example.com",
    "description": "Problema de acceso a la plataforma",
    "priority": "HIGH",
    "status": "RECEIVED",
    "createdAt": "2026-08-01T12:00:00Z",
    "updatedAt": "2026-08-01T12:00:00Z"
  },
  "meta": {}
}
```

Response:

```json
{
  "data": {
    "id": "uuid",
    "externalId": "REQ-0001",
    "requestType": "TECHNICAL_SUPPORT",
    "requesterName": "Juan Perez",
    "requesterEmail": "juan@example.com",
    "description": "Problema de acceso a la plataforma",
    "priority": "HIGH",
    "status": "RECEIVED",
    "createdAt": "2026-08-01T12:00:00Z",
    "updatedAt": "2026-08-01T12:00:00Z"
  },
  "meta": {}
}
```

#### List Requests

```http
GET /api/v1/requests?page=1&per_page=20&status=RECEIVED
```

Headers:

```http
Authorization: Bearer <jwt>
Accept: application/json
```

Example command:

```bash
curl -s "http://localhost:8000/api/v1/requests?page=1&per_page=20&status=RECEIVED" \
  -H "Authorization: Bearer ${JWT_TOKEN}"
```

#### Get Request By ID

```http
GET /api/v1/requests/{id}
```

Headers:

```http
Authorization: Bearer <jwt>
Accept: application/json
```

#### Update Request Status

```http
PATCH /api/v1/requests/{id}/status
```

Headers:

```http
Authorization: Bearer <jwt>
Content-Type: application/json
Accept: application/json
```

Request:

```json
{
  "status": "IN_PROGRESS"
}
```

Example command:

```bash
curl -X PATCH "http://localhost:8000/api/v1/requests/3f0f3c8d-7c8d-4f10-aad4-2b6d6c3d8c3a/status" \
  -H "Authorization: Bearer ${JWT_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"status":"IN_PROGRESS"}'
```

Response:

```json
{
  "data": {
    "id": "uuid",
    "externalId": "REQ-0001",
    "status": "IN_PROGRESS",
    "updatedAt": "2026-08-01T12:10:00Z"
  },
  "meta": {}
}
```

---

## Catalog Resources

### Request Types

```http
GET /api/v1/request-types
```

Example command:

```bash
curl -s http://localhost:8000/api/v1/request-types \
  -H "Authorization: Bearer ${JWT_TOKEN}"
```

### Request Statuses

```http
GET /api/v1/request-statuses
```

Example command:

```bash
curl -s http://localhost:8000/api/v1/request-statuses \
  -H "Authorization: Bearer ${JWT_TOKEN}"
```

### Request Priorities

```http
GET /api/v1/request-priorities
```

Example command:

```bash
curl -s http://localhost:8000/api/v1/request-priorities \
  -H "Authorization: Bearer ${JWT_TOKEN}"
```

---

## Error Examples

### Validation Error

```json
{
  "type": "https://api.institutional-requests/errors/validation",
  "title": "Validation Error",
  "status": 422,
  "detail": "Invalid request payload",
  "instance": "/api/v1/requests"
}
```

### Not Found

```json
{
  "type": "https://api.institutional-requests/errors/not-found",
  "title": "Resource Not Found",
  "status": 404,
  "detail": "Request not found",
  "instance": "/api/v1/requests/uuid"
}
```

### Conflict

```json
{
  "type": "https://api.institutional-requests/errors/conflict",
  "title": "Conflict",
  "status": 409,
  "detail": "externalId already exists",
  "instance": "/api/v1/requests"
}
```
