# Security Overview

`institutional-requests-service` utilizara autenticacion JWT stateless y autorizacion basada en roles para proteger la API.

La prioridad de seguridad en este servicio es sencilla:

- validar identidad,
- autorizar acceso,
- mantener trazabilidad,
- evitar exponer informacion sensible,
- operar sin estado en servidor.

---

## Security Principles

- Stateless authentication.
- RBAC simple y extensible.
- API versioned under `/api/v1`.
- No sessions in server.
- No secrets hardcoded.
- No sensitive data in responses or logs.
- Request tracing via correlation ID.

---

## Authentication Strategy

### Mechanism

La autenticacion se realizara con:

- email
- password
- JWT

### Exact Strategy for This Project

La estrategia recomendada para la prueba es:

1. usar JWT firmado con `HS256`,
2. guardar el secret en variables de entorno,
3. emitir un token tecnico para el consumer o validarlo si ya viene emitido,
4. proteger endpoints de negocio con `Authorization: Bearer`,
5. mantener `health` y `ready` como endpoints operativos simples.

Esto evita construir un subsistema complejo de identidad y sigue siendo suficiente para demostrar control de acceso y buenas practicas.

### Token Model

El token debera transportar al menos:

```json
{
  "sub": "uuid",
  "roles": ["ROLE_API_CONSUMER"],
  "iat": 1234567890,
  "exp": 1234567890
}
```

Recomendado extender con:

- `iss`: emisor del token.
- `aud`: audiencia esperada.
- `jti`: identificador unico del token si luego se requiere trazabilidad o revocacion futura.

### Notes

- `sub` identifica al sujeto autenticado.
- El token no necesita contexto de tenant porque este servicio no es multi-tenant.
- El backend no debe confiar en datos de entrada para decidir identidad.

---

## Authorization Model

### Initial Roles

Para el MVP de este servicio se propone:

- `ROLE_API_CONSUMER`
- `ROLE_SYSTEM`

### Role Responsibilities

#### `ROLE_API_CONSUMER`

- Consumir la API principal.
- Crear solicitudes.
- Consultar solicitudes.
- Consultar catalogos.

#### `ROLE_SYSTEM`

- Ejecutar tareas internas.
- Operar health checks internos si aplica.
- Ejecutar procesos administrativos del stack.

---

## Endpoint Protection

Cada endpoint debera validar:

- token valido,
- rol autorizado,
- formato correcto del request.

### Public Endpoints

Pueden quedar publicos solo:

- `/api/v1/health`
- `/api/v1/health/ready`

Si el alcance final exige proteccion adicional, puede endurecerse sin romper el modelo.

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
