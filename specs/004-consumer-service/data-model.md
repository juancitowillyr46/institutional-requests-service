# Modelo de Datos: Servicio consumidor

## Entidades

### Credenciales root

- `username`
- `password`

### Token JWT

- `access_token`
- `token_type`
- `expires_in`

### Solicitud protegida

- `authorization_header`
- `endpoint`
- `response_status`
- `response_body`

## Relaciones

- Las credenciales root se usan para solicitar un token JWT.
- El token JWT se usa para consumir endpoints protegidos.
- La respuesta del backend define el comportamiento final del consumer.

