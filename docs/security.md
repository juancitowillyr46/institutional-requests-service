# Security Overview

`institutional-requests-service` utilizara autenticacion JWT stateless para proteger la API.

La prioridad de seguridad en este servicio es sencilla:

- validar identidad,
- autorizar acceso,
- mantener trazabilidad,
- evitar exponer informacion sensible,
- operar sin estado en servidor.

---

## Security Principles

- Stateless authentication.
- No authorization scopes or fine-grained roles in the current baseline.
- API versioned under `/api/v1`.
- No sessions in server.
- No secrets hardcoded.
- No sensitive data in responses or logs.
- Request tracing via correlation ID.
- Consumer integration uses short timeout and immediate failure on backend unavailability in the baseline suite.
- The API exposes OpenAPI JSON at `/openapi.json` and Swagger UI at `/docs` for contract review.
- Swagger UI shows an **Authorize** button for Bearer JWT usage on protected endpoints.
- Swagger UI exposes a bearer auth scheme so the token issued by `POST /api/v1/auth/token` can be pasted once in **Authorize** and then reused by all protected endpoints.

---

## Authentication Strategy

### Mechanism

La autenticacion se realizara con:

- un usuario root definido por variables de entorno,
- una contrasena asociada,
- JWT

### Exact Strategy for This Project

La estrategia recomendada para la prueba es:

1. usar JWT firmado con `HS256`,
2. guardar el secret en variables de entorno,
3. emitir un token tecnico desde `POST /api/v1/auth/token`,
4. proteger endpoints de negocio con `Authorization: Bearer`,
5. mantener `health` y `ready` como endpoints operativos simples.

Esto evita construir un subsistema complejo de identidad y sigue siendo suficiente para demostrar control de acceso y buenas practicas.

### Token Model

El token debera transportar al menos:

```json
{
  "sub": "root",
  "iss": "institutional-requests-service",
  "aud": "institutional-requests-api",
  "iat": 1234567890,
  "exp": 1234567890
}
```

Recomendado extender con:

- `jti`: identificador unico del token si luego se requiere trazabilidad o revocacion futura.

### Notes

- `sub` identifica al sujeto autenticado.
- El token no necesita contexto de tenant porque este servicio no es multi-tenant.
- El backend no debe confiar en datos de entrada para decidir identidad.
- El consumer no reintenta automaticamente en el caso base de pruebas; la validacion debe fallar rapido y de forma observable.

---

## Authorization Model

## Endpoint Protection

Cada endpoint debera validar:

- token valido,
- formato correcto del request.

### Public Endpoints

Pueden quedar publicos solo:

- `/api/v1/health`
- `/api/v1/health/ready`
- `/api/v1/auth/token`
- `/openapi.json`
- `/docs`

Si el alcance final exige proteccion adicional, puede endurecerse sin romper el modelo.

### Swagger Usage

1. Request a token with `POST /api/v1/auth/token`.
2. Open Swagger UI at `/docs`.
3. Click **Authorize**.
4. Paste `Bearer <token>`.
5. Execute protected endpoints without manually pasting the token again on each request.

### Swagger Usage

1. Request a token with `POST /api/v1/auth/token`.
2. Open Swagger UI at `/docs`.
3. Click **Authorize**.
4. Paste `Bearer <token>`.
5. Run protected endpoints without re-entering the token on each request.

---

## Password Security

- Las contraseñas se almacenaran con hash seguro.
- Nunca se almacenaran en texto plano.
- Nunca se expondran en responses, logs o ejemplos.
- El algoritmo de hash debera elegirse en la implementacion final con prioridad a robustez.

---

## Error Handling

### Standard Codes

- `401 Unauthorized` cuando el token falta o es invalido.
- `403 Forbidden` cuando el rol no tiene permiso.
- `422 Unprocessable Entity` cuando el payload no cumple contrato.

### Logging Rules

Registrar eventos relevantes:

- autenticacion fallida,
- acceso denegado,
- token invalido,
- operacion sensible ejecutada.

No registrar:

- passwords,
- tokens completos,
- secretos,
- headers sensibles completos.

---

## Operational Security

- Configuracion solo por variables de entorno.
- Credenciales fuera del codigo.
- Secretos fuera de las imagenes Docker.
- Red interna para comunicacion entre servicios.
- PostgreSQL no expuesto innecesariamente.
- Logs minimamente sensibles y estructurados.

### Environment Variables Suggested

- `JWT_SECRET`
- `JWT_ALGORITHM=HS256`
- `JWT_ISSUER=institutional-requests-service`
- `JWT_AUDIENCE=institutional-requests-api`
- `JWT_EXP_MINUTES=60`
- `API_BASE_URL=http://api:8000`
- `DATABASE_URL=postgresql+asyncpg://...`
