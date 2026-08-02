# Research: Pruebas automatizadas

## Decision 1: Priorizar flujos backend críticos

- Decision: Cubrir primero creación, consulta, listado y actualización de solicitudes, autenticación JWT y persistencia.
- Rationale: Son los flujos de mayor riesgo funcional y los más expuestos a regresión.
- Alternatives considered: Empezar por pruebas del consumer o por observabilidad, pero eso deja sin cobertura el contrato principal.

## Decision 2: Incluir el consumer en la base de pruebas

- Decision: Incluir el flujo principal del consumer como parte de la suite base.
- Rationale: El consumer forma parte del stack de entrega y demuestra integración real.
- Alternatives considered: Dejar el consumer solo para validación manual, pero eso reduce la garantía de extremo a extremo.

## Decision 3: Usar una suite simple y reproducible

- Decision: Mantener la estrategia de pruebas con Pytest y escenarios claros, sin dependencias pesadas innecesarias.
- Rationale: La prueba técnica valora claridad, reproducibilidad y mantenibilidad.
- Alternatives considered: Introducir herramientas más complejas de cobertura o runners especializados, pero aportan poco valor para este alcance.
