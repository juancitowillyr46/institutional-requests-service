# Backlog Index

Este indice organiza el backlog del servicio `institutional-requests-service` por prioridad funcional y tecnica.

## Priorizacion Recomendada

1. [`EP-001`](./epics/EP-001-initial-specification.md) Fundamentos y especificacion
2. [`EP-002`](./epics/EP-002-request-api.md) API de solicitudes
3. [`EP-003`](./epics/EP-003-persistence-and-integrity.md) Persistencia e integridad
4. [`EP-004`](./epics/EP-004-consumer-service.md) Servicio consumidor
5. [`EP-005`](./epics/EP-005-health-logging-and-observability.md) Salud, logs y observabilidad
6. [`EP-006`](./epics/EP-006-automated-testing.md) Pruebas automatizadas
7. [`EP-007`](./epics/EP-007-containerization-and-delivery.md) Contenerizacion y entrega
8. [`EP-008`](./epics/EP-008-aws-proposal-and-architecture-diagram.md) Documentacion AWS

## Regla de Nomenclatura

- Las epicas se guardan en `docs/backlog/epics/` con el formato `EP-###-slug.md`.
- Cada epica tiene una carpeta homologa en `docs/backlog/stories/` con el formato `EP-###-slug/`.
- Cada historia usa correlativo local por epica: `HU-001-...md`, `HU-002-...md`, etc.
- El correlativo debe mantenerse estable aunque cambie el titulo visible.

## Regla de Uso

- `docs/backlog/epics/` contiene la vision funcional y tecnica de alto nivel.
- `docs/backlog/stories/` contiene las historias atomizadas y priorizadas.
- Si una historia cambia de alcance, se actualiza su archivo y no se renombra salvo que cambie el contrato.
- Si aparecen mejoras no incluidas en el MVP, se registran en una seccion de futuro alcance.

## Trazabilidad de Entrega

- La relacion entre entregables del PDF, epicas y artefactos operativos se mantiene en [`docs/delivery-traceability.md`](../delivery-traceability.md).
- La validacion de cumplimiento global vive en [`docs/audit-checklist.md`](../audit-checklist.md).
