# Plan de Implementación: Autenticación y autorización JWT

**Branch**: `[003-authentication-and-authorization]` | **Date**: 2026-08-01 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/003-authentication-and-authorization/spec.md`

## Resumen

Implementar el mecanismo de autenticación JWT del servicio a partir de credenciales root definidas por variables de entorno, de modo que los endpoints de negocio queden protegidos y la API pueda consumirse de forma segura de punta a punta en un entorno local o contenerizado.

## Contexto Técnico

**Language/Version**: Python 3.12+

**Primary Dependencies**: FastAPI, Pydantic, PyJWT o librería equivalente, Docker, Docker Compose, Pytest

**Storage**: PostgreSQL para el servicio principal; la autenticación root no se persiste en base de datos

**Testing**: Pytest

**Target Platform**: Linux server / desarrollo local contenedorizado

**Project Type**: web-service

**Performance Goals**: Validación de token y emisión de JWT en tiempos de respuesta bajos y predecibles para uso operativo normal

**Constraints**: JWT stateless, credenciales root definidas por entorno, sin roles ni scopes finos, container-first, sin proveedor externo de identidad, sin secretos en código o ejemplos

**Scale/Scope**: Un servicio backend independiente que protege la API de solicitudes ya definida en EP-002

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Desarrollo guiado por spec: aprobado
- Entrega container-first: aprobado
- Arquitectura backend por capas: aprobado
- Seguridad por defecto: aprobado
- Integridad de base de datos primero: aprobado
- Observabilidad por diseño: aprobado
- Pruebas como puerta de entrega: aprobado
- Simplicidad sobre ceremonia: aprobado
- La documentación forma parte del producto: aprobado
- Lenguaje canónico en español para narrativa del proyecto: aprobado

## Estructura del Proyecto

### Documentation (esta feature)

```text
specs/003-authentication-and-authorization/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md
```

### Source Code (repository root)

```text
app/
├── main.py
├── api/
├── core/
├── domain/
├── schemas/
├── services/
├── repositories/
├── db/
└── middleware/

tests/
├── unit/
├── integration/
└── contract/
```

**Structure Decision**: La autenticación se implementará dentro de la misma base por capas del servicio, reutilizando `app/core/` para configuración y seguridad, `app/api/` para rutas públicas y protegidas, y `tests/` para validar emisión de token, rechazo de acceso no autorizado y protección de endpoints.

## Fases de Trabajo

### Fase 0: Investigación

- Definir el contrato exacto del endpoint de autenticación.
- Alinear claims mínimos del JWT y variables de entorno requeridas.
- Confirmar cómo se protege la API de EP-002 sin introducir autorización granular.

### Fase 1: Diseño

- Precisar configuración, validaciones y manejo de errores de seguridad.
- Definir la forma de integrar el guard de autenticación en los endpoints protegidos.
- Documentar el flujo de autenticación en `research.md`, `data-model.md`, `quickstart.md` y `contracts/`.

### Fase 2: Implementación

- Crear la emisión de JWT desde credenciales root.
- Proteger los endpoints de negocio con validación de token.
- Añadir manejo uniforme para `401 Unauthorized`.
- Cubrir el comportamiento con pruebas unitarias e integrales.

### Fase 3: Pulido

- Verificar documentación y ejemplos.
- Validar consistencia terminológica con EP-001 y EP-002.
- Confirmar que no se expongan secretos, tokens completos ni credenciales.

## Dependencias

- EP-001 ya fija el contrato fundacional y las restricciones arquitectónicas.
- EP-002 define la superficie funcional protegida por esta épica.
- Esta épica no introduce nuevos modelos de negocio; solo habilita seguridad de acceso.

## Riesgos y Mitigaciones

- **Riesgo**: Mezclar seguridad con lógica de negocio.  
  **Mitigación**: Encapsular la autenticación en componentes de seguridad reutilizables y mantener la API de solicitudes separada.

- **Riesgo**: Exponer secretos o tokens en documentación.  
  **Mitigación**: Documentar solo ejemplos sanitizados y parametrizados por entorno.

- **Riesgo**: Agregar complejidad innecesaria por roles/scopes.  
  **Mitigación**: Limitar el alcance a autenticación JWT obligatoria sin autorización granular.
