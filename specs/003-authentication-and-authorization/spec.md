# Feature Specification: Autenticación y autorización JWT

**Feature Branch**: `[003-authentication-and-authorization]`

**Created**: 2026-08-01

**Status**: Draft

**Input**: User description: "EP-003 Autenticación y autorización JWT para el servicio Institutional Requests Service."

## Escenarios de Usuario y Pruebas *(obligatorio)*

### Historia de Usuario 1 - Obtener JWT con credenciales root (Prioridad: P1)

Como sistema consumidor, necesito obtener un token JWT mediante credenciales root para poder consumir la API protegida del servicio.

**Por qué esta prioridad**: Sin un token válido no es posible validar el servicio de punta a punta ni consumir los endpoints de negocio.

**Prueba Independiente**: Se puede validar solicitando un JWT con credenciales root válidas y comprobando que el token permite invocar la API protegida.

**Escenarios de Aceptación**:

1. **Dado** credenciales root válidas, **Cuando** se solicita un token, **Entonces** el servicio retorna un JWT válido.
2. **Dado** credenciales inválidas, **Cuando** se solicita un token, **Entonces** el servicio responde con no autorizado.
3. **Dado** un token expirado o malformado, **Cuando** se intenta consumir un endpoint protegido, **Entonces** el servicio rechaza la operación.

---

### Historia de Usuario 2 - Proteger endpoints de negocio (Prioridad: P1)

Como revisor técnico, necesito que los endpoints de negocio estén protegidos con JWT para asegurar que solo consumidores autenticados puedan operar el servicio.

**Por qué esta prioridad**: La seguridad del servicio depende de que las operaciones críticas no sean accesibles sin autenticación.

**Prueba Independiente**: Se puede validar accediendo a los endpoints de negocio de EP-002 con y sin token y confirmando respuestas `401` y `200/201/204` según corresponda.

**Escenarios de Aceptación**:

1. **Dado** un JWT válido, **Cuando** se llama un endpoint protegido, **Entonces** la operación se procesa.
2. **Dado** que no se envía token, **Cuando** se llama un endpoint protegido, **Entonces** el servicio responde con no autorizado.
3. **Dado** un token con firma inválida, **Cuando** se llama un endpoint protegido, **Entonces** el servicio rechaza la solicitud.

---

### Historia de Usuario 3 - Respuestas consistentes de autenticación (Prioridad: P2)

Como equipo de desarrollo, necesito respuestas consistentes para autenticación y autorización para mantener contratos claros y fáciles de probar.

**Por qué esta prioridad**: Un contrato estable evita ambigüedades en integración, pruebas y documentación.

**Prueba Independiente**: Se puede validar revisando que errores de autenticación y autorización usan códigos y mensajes consistentes.

**Escenarios de Aceptación**:

1. **Dado** un intento fallido de autenticación, **Cuando** el servicio responde, **Entonces** usa el formato de error acordado.
2. **Dado** acceso denegado por token faltante o inválido, **Cuando** el servicio responde, **Entonces** usa `401 Unauthorized`.
3. **Dado** una solicitud no autorizada por contexto de seguridad, **Cuando** el servicio responde, **Entonces** el mensaje no expone secretos ni detalles internos.

---

### Historia de Usuario 4 - Configuración operativa de seguridad (Prioridad: P2)

Como equipo de desarrollo, necesito configurar la seguridad por variables de entorno para operar el servicio sin secretos hardcodeados.

**Por qué esta prioridad**: La prueba técnica debe poder ejecutarse de forma local y contenerizada sin depender de credenciales embebidas.

**Prueba Independiente**: Se puede validar que las credenciales root y la configuración JWT provienen del entorno y no del código fuente.

**Escenarios de Aceptación**:

1. **Dado** un despliegue local, **Cuando** se revisa la configuración, **Entonces** las credenciales root provienen de variables de entorno.
2. **Dado** un entorno de ejecución, **Cuando** se revisa la configuración JWT, **Entonces** el secreto y parámetros de token están externalizados.

### Casos Extremos

- ¿Qué pasa si el token expira mientras el consumidor está en medio de una operación?
- ¿Qué pasa si el valor de `Authorization` está presente pero tiene un formato inválido?
- ¿Qué pasa si el usuario root está mal configurado en las variables de entorno?
- ¿Qué pasa si una solicitud protegida llega sin token y con payload válido?

## Requisitos *(obligatorio)*

### Requisitos Funcionales

- **FR-001**: El servicio DEBE exponer un endpoint para emitir JWT a partir de credenciales root configuradas por variables de entorno.
- **FR-002**: El servicio DEBE validar credenciales root antes de emitir un token.
- **FR-003**: El servicio DEBE proteger los endpoints de negocio con autenticación JWT obligatoria.
- **FR-004**: El servicio DEBE rechazar solicitudes sin token, con token inválido o con token expirado.
- **FR-005**: El servicio DEBE validar firma, expiración y formato del JWT antes de permitir una operación protegida.
- **FR-006**: El servicio DEBE responder con `401 Unauthorized` cuando la autenticación falle o el token sea inválido.
- **FR-007**: El servicio DEBE mantener respuestas de seguridad consistentes con el contrato de error del proyecto.
- **FR-008**: El servicio DEBE mantener secretos, credenciales y parámetros sensibles fuera del código y de los ejemplos públicos.
- **FR-009**: El servicio DEBE alinearse con la arquitectura en capas, Docker Compose, PostgreSQL y la documentación del proyecto.
- **FR-010**: El servicio DEBE evitar autorización por roles o scopes finos en esta etapa.

### Entidades Clave *(incluir si la característica involucra datos)*

- **Credenciales root**: Representan el usuario técnico configurado por entorno para emitir tokens de acceso.
- **JWT**: Representa el token de acceso que habilita operaciones protegidas.
- **Respuesta de seguridad**: Representa el contrato de error para autenticación fallida y acceso no autorizado.

## Criterios de Éxito *(obligatorio)*

### Resultados Medibles

- **SC-001**: Un consumidor puede obtener un JWT válido usando credenciales root configuradas por entorno.
- **SC-002**: Los endpoints de negocio rechazan accesos sin token o con token inválido.
- **SC-003**: La autenticación y la autorización devuelven respuestas predecibles y alineadas con el contrato del proyecto.
- **SC-004**: La solución puede validarse de punta a punta en un entorno local sin proveedores externos de identidad.
- **SC-005**: La documentación y el comportamiento real de seguridad permanecen alineados.

## Supuestos

- EP-001 ya define el contrato fundacional del servicio.
- EP-002 ya define la API de solicitudes que será protegida por esta épica.
- Los endpoints de negocio protegidos corresponden a las rutas de EP-002: `POST /api/v1/requests`, `GET /api/v1/requests/{id}`, `GET /api/v1/requests` y `PATCH /api/v1/requests/{id}/status`.
- El servicio no es multi-tenant.
- La autenticación por JWT se implementa de forma autocontenida para la prueba técnica.
- La autorización granular por roles o scopes no es parte del alcance de esta épica.
- El usuario root de autenticación será un usuario fijo definido por variables de entorno, no persistido en base de datos.
