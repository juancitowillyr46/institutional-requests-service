# Guía Rápida: API de solicitudes

## Propósito

Validar la primera API operativa del servicio de extremo a extremo.

## Prerrequisitos

- Leer `specs/001-request-foundations/spec.md`
- Leer `specs/002-request-api/spec.md`
- Leer `docs/architecture.md`
- Leer `docs/security.md`
- Leer `docs/contracts/api-reference.md`

## Escenarios de Validación

1. Crear una solicitud institucional válida.
2. Consultar la solicitud recién creada por ID.
3. Listar solicitudes con filtros y paginación.
4. Actualizar el estado de una solicitud existente.
5. Confirmar que los errores de validación, conflicto, no encontrado y autorización siguen el contrato esperado.

## Resultado Esperado

- La API permite crear, consultar, listar y actualizar solicitudes.
- La respuesta es consistente en todos los endpoints.
- JWT protege los endpoints de negocio.
- EP-001 se respeta como contrato base sin redefinirlo.

