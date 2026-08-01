# Guía Rápida: Fundamentos y especificación del servicio de solicitudes

## Propósito

Validar que la fundación del servicio se entiende antes de comenzar la implementación.

## Prerrequisitos

- Leer `docs/product/product-vision.md`
- Leer `docs/domains/domain-overview.md`
- Leer `docs/security.md`
- Leer `docs/architecture.md`
- Leer `docs/contracts/api-reference.md`
- Leer `specs/001-request-foundations/spec.md`

## Pasos de Validación

1. Revisar la spec y confirmar que la fundación de la solicitud se limita al contrato base.
2. Confirmar que los catálogos son cerrados y que el estado inicial es `RECEIVED`.
3. Confirmar que el contrato de error evita fugas de detalles de base de datos.
4. Confirmar que las restricciones de arquitectura son container-first y están alineadas con JWT.
5. Confirmar que EP-002 sigue siendo responsable del comportamiento concreto de los endpoints.

## Resultado Esperado

- Un revisor puede explicar el contrato fundacional de la solicitud.
- La siguiente spec puede escribirse sin ambigüedad sobre límites de alcance.
- El equipo de implementación tiene un punto de partida estable para planear.
