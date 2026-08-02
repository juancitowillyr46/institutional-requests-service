# Contrato de Endpoints Protegidos

## Rutas protegidas

- `POST /api/v1/requests`
- `GET /api/v1/requests/{id}`
- `GET /api/v1/requests`
- `PATCH /api/v1/requests/{id}/status`

## Regla de acceso

Todas las rutas anteriores requieren:

```http
Authorization: Bearer <token>
```

## Respuesta no autorizada

```json
{
  "error": {
    "code": "AUTH_UNAUTHORIZED",
    "message": "No autorizado"
  }
}
```

