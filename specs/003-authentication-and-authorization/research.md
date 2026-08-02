# Investigación: Autenticación y autorización JWT

## Decisión 1: La autenticación se resuelve con JWT stateless

- **Decisión**: El servicio utilizará JWT sin estado para autenticar el acceso a los endpoints protegidos.
- **Razón**: Es la opción más simple y defendible para una prueba técnica, y evita manejar sesiones o almacenamiento adicional de autenticación.
- **Alternativas consideradas**: Sesiones server-side, pero eso añade complejidad innecesaria para el alcance actual.

## Decisión 2: El usuario root se configura por variables de entorno

- **Decisión**: El acceso técnico se emitirá a partir de un usuario root fijo definido por variables de entorno.
- **Razón**: Mantiene el sistema autocontenido, evita persistir credenciales en base de datos y facilita la validación local de punta a punta.
- **Alternativas consideradas**: Persistir el usuario root en base de datos o depender de un proveedor externo de identidad, pero ambas opciones agregan complejidad no requerida por la prueba.

## Decisión 3: El endpoint de autenticación emite el token del servicio

- **Decisión**: El propio servicio expondrá `POST /api/v1/auth/token` para emitir el JWT.
- **Razón**: Permite validar el flujo completo sin depender de un sistema externo y hace explícita la responsabilidad de autenticación.
- **Alternativas consideradas**: Delegar la emisión del token a un tercero, pero no es necesario para el contexto de la prueba.

## Decisión 4: El contrato mínimo del JWT debe ser suficiente para validar acceso

- **Decisión**: El token debe incluir al menos `sub`, `iss`, `aud`, `iat`, `exp` y, si se requiere trazabilidad futura, `jti`.
- **Razón**: Estos claims permiten validar identidad, emisor, audiencia y expiración sin introducir autorización granular.
- **Alternativas consideradas**: Incluir roles o scopes finos, pero no son necesarios para la primera fase del proyecto.

## Decisión 5: La API de solicitudes será la superficie protegida principal

- **Decisión**: Los endpoints de negocio de EP-002 serán protegidos por JWT.
- **Razón**: La autenticación no aporta valor por sí sola; su propósito es resguardar la API funcional ya definida.
- **Alternativas consideradas**: Dejar endpoints de negocio públicos, pero eso contradice la postura de seguridad del proyecto.

## Decisión 6: La autorización granular queda fuera del alcance inicial

- **Decisión**: No se implementará autorización por roles ni scopes en esta épica.
- **Razón**: El alcance de la prueba pide seguridad básica y consumibilidad, no un modelo de permisos complejo.
- **Alternativas consideradas**: Introducir `ROLE_API_CONSUMER` u otros roles, pero eso no agrega valor suficiente para el objetivo actual.

## Decisión 7: Las credenciales y secretos nunca se documentan con valores reales

- **Decisión**: Todos los ejemplos usarán valores sanitizados y placeholders.
- **Razón**: Evita exposición accidental de secretos y alinea la documentación con la política de seguridad del proyecto.
- **Alternativas consideradas**: Mostrar ejemplos reales, pero eso rompe la seguridad y la trazabilidad pública.

