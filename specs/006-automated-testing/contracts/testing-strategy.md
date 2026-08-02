# Testing Strategy Contract

## Scope

Esta guía define qué comportamientos debe validar la suite automatizada del servicio.

## Covered Areas

- API de solicitudes.
- Autenticación JWT.
- Persistencia e integridad.
- Health checks y observabilidad básica.
- Consumer de integración.

## Validation Expectations

- Cada flujo crítico debe tener cobertura positiva y negativa.
- Los errores esperados deben producir resultados claros y reproducibles.
- La suite debe poder ejecutarse sin preparación manual de datos.

## Execution

- La documentación de prueba debe explicar cómo correr la suite en local y en contenedores.
- Los resultados deben ser fáciles de interpretar por un revisor técnico.
