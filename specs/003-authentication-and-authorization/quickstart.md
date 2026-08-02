# Guía Rápida: Autenticación y autorización JWT

## Objetivo

Levantar el servicio y validar el flujo de autenticación root + JWT para luego consumir los endpoints protegidos de la API de solicitudes.

## Variables de entorno mínimas

- `ROOT_USERNAME`
- `ROOT_PASSWORD` o `ROOT_PASSWORD_HASH`
- `JWT_SECRET`
- `JWT_ALGORITHM=HS256`
- `JWT_ISSUER=institutional-requests-service`
- `JWT_AUDIENCE=institutional-requests-api`
- `JWT_EXP_MINUTES=60`

## Flujo de uso

1. Iniciar el servicio en contenedores.
2. Enviar credenciales root al endpoint de autenticación.
3. Guardar el `access_token` devuelto.
4. Usar `Authorization: Bearer <token>` para llamar a los endpoints protegidos.

## Ejemplo conceptual

```bash
curl -X POST http://localhost:8000/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username":"root","password":"********"}'
```

Respuesta esperada:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

## Endpoints protegidos

Con el token emitido, el consumidor puede llamar a:

- `POST /api/v1/requests`
- `GET /api/v1/requests/{id}`
- `GET /api/v1/requests`
- `PATCH /api/v1/requests/{id}/status`

## Validación esperada

- Un token válido permite acceder a la API protegida.
- Un token ausente, expirado o inválido retorna `401 Unauthorized`.
- Las credenciales root no deben quedar en código ni en documentación con valores reales.
