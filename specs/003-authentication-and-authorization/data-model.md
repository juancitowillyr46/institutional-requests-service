# Modelo de Datos: Autenticación y autorización JWT

## Entidades

### Credenciales root

Representan el par de autenticación técnico que se define por variables de entorno y permite obtener un JWT.

**Campos relevantes**

- `ROOT_USERNAME`: nombre de usuario técnico.
- `ROOT_PASSWORD` o `ROOT_PASSWORD_HASH`: secreto de autenticación.

**Reglas**

- No se persiste en base de datos.
- No se expone en respuestas, logs ni ejemplos.
- Debe configurarse por entorno antes de iniciar el servicio.

### JWT

Representa el token de acceso que habilita llamadas a endpoints protegidos.

**Campos relevantes**

- `access_token`: cadena JWT firmada.
- `token_type`: normalmente `Bearer`.
- `expires_in`: tiempo de expiración en segundos.

**Claims mínimos sugeridos**

- `sub`: identifica al sujeto autenticado.
- `iss`: emisor del token.
- `aud`: audiencia esperada.
- `iat`: instante de emisión.
- `exp`: instante de expiración.
- `jti`: identificador único del token si se requiere trazabilidad futura.

### Respuesta de seguridad

Representa el contrato de error para autenticación fallida y acceso no autorizado.

**Campos relevantes**

- `error.code`
- `error.message`

**Reglas**

- Debe ser consistente entre el endpoint de autenticación y los endpoints protegidos.
- No debe revelar secretos ni detalles internos del proceso de validación.

