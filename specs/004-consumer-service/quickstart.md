# Quickstart: Servicio consumidor

## Propósito

Levantar el consumer y validar que puede autenticarse contra el backend y consumir la API protegida.

## Prerrequisitos

- Docker instalado
- Docker Compose disponible
- El backend de la solución levantado

## Variables de entorno mínimas

- `ROOT_USERNAME`
- `ROOT_PASSWORD`
- `JWT_SECRET`
- `JWT_ALGORITHM`
- `JWT_ISSUER`
- `JWT_AUDIENCE`
- `JWT_EXP_MINUTES`
- `API_BASE_URL`

## Flujo de uso

1. Levantar el stack local con Docker Compose.
2. Confirmar que el backend responde.
3. Ejecutar el consumer.
4. Verificar que el consumer obtiene un JWT.
5. Verificar que el consumer consume al menos un endpoint protegido.

```bash
docker compose up --build
curl http://localhost:8001
```

Salida esperada de ejemplo:

```json
{
  "status": "ok",
  "detail": "consumer_completed",
  "protected_status": 200
}
```

## Comportamiento esperado ante fallos

- Si el backend no responde dentro del timeout, el consumer debe fallar de inmediato con un mensaje de indisponibilidad o timeout.
- Si el backend responde `401`, `403` o `500`, el consumer debe reportar el código y el motivo operativo sin reintentos automáticos.
- Si la red entre consumer y backend no está disponible, el consumer debe exponer un error de conectividad claro.
- Si la autenticación falla, el consumer debe devolver `authentication_failed:<code>` o `auth_connection_failed:<reason>`.
- Si el endpoint protegido falla, el consumer debe devolver `protected_request_failed:<code>` o `protected_connection_failed:<reason>`.

## Validación esperada

- El consumer reporta éxito cuando el backend responde y el token es válido.
- El consumer reporta error cuando falla la autenticación o la conectividad.
- La salida no expone secretos ni credenciales reales.
