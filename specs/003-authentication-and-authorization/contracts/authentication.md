# Contrato de Autenticación

## `POST /api/v1/auth/token`

Emite un JWT a partir de credenciales root configuradas por variables de entorno.

### Request

```json
{
  "username": "root",
  "password": "********"
}
```

### Response 200

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

### Response 401

```json
{
  "error": {
    "code": "AUTH_INVALID_CREDENTIALS",
    "message": "Credenciales inválidas"
  }
}
```

## Claims mínimos del token

- `sub`
- `iss`
- `aud`
- `iat`
- `exp`

