# Notas de OpenAPI

Esta feature establece las expectativas base del contrato del servicio sin definir los endpoints operativos concretos.

## Cualidades Esperadas de OpenAPI

- API versionada bajo `/api/v1`
- Nombres consistentes en requests y responses
- Respuestas de error documentadas
- Valores de catálogo documentados
- Operaciones de negocio protegidas con JWT en épicas posteriores
- Endpoints de salud y readiness documentados como superficies operativas

## Límites

- Esta épica no enumera el comportamiento CRUD completo de endpoints.
- Los payloads detallados de request y response pertenecen a la épica de API.
- La base de OpenAPI debe permanecer compatible con la arquitectura por capas y el modelo de seguridad documentado.
