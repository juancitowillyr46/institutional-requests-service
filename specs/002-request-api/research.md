# Investigación: API de solicitudes

## Decisión 1: La API expone el contrato funcional de EP-001

- **Decisión**: Los endpoints de esta épica materializan el contrato fundacional ya aprobado.
- **Razón**: Mantiene trazabilidad entre la base canónica y la API operativa.
- **Alternativas consideradas**: Redefinir contratos a nivel de endpoint, pero eso rompería el vínculo con EP-001.

## Decisión 2: El contrato de respuesta debe ser consistente

- **Decisión**: La API debe responder con un patrón consistente para éxito y error.
- **Razón**: La evaluación técnica necesita respuestas predecibles y fáciles de validar.
- **Alternativas consideradas**: Respuestas ad-hoc por endpoint, pero eso dificulta consumo y pruebas.

## Decisión 3: Filtros y paginación deben ser estables

- **Decisión**: Los listados soportarán filtros combinables por estado, tipo y prioridad, con paginación estable.
- **Razón**: Es el comportamiento esperado para una consulta operativa segura y controlada.
- **Alternativas consideradas**: Listados sin paginación, pero eso no escala bien y complica consumo.

## Decisión 4: La unicidad de `external_id` se protege a nivel de base

- **Decisión**: La API debe depender de la base de datos para impedir duplicados concurrentes.
- **Razón**: Así se evita una condición de carrera entre validación previa e inserción.
- **Alternativas consideradas**: Solo validar antes de insertar, pero eso no es suficiente bajo concurrencia.

## Decisión 5: JWT protege los endpoints de negocio

- **Decisión**: Los endpoints de negocio requerirán JWT, mientras que los endpoints operativos básicos pueden permanecer simples.
- **Razón**: La postura de seguridad ya fue definida en docs y la API debe respetarla.
- **Alternativas consideradas**: Hacer pública toda la API, pero eso contradice la estrategia aprobada.
