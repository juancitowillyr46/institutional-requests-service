# EP-003 Persistencia e integridad

## Objetivo

Persistir solicitudes en PostgreSQL con integridad consistente, migraciones y manejo correcto de duplicados concurrentes.

## Problema que Resuelve

Sin restricciones de base y control de transacciones, el sistema puede aceptar duplicados o fallar de forma no deterministica bajo concurrencia.

## Valor de Negocio

Garantiza datos confiables y una base tecnica segura para escalar el servicio.

## Actores

API de solicitudes
Base de datos PostgreSQL

## Dominios Involucrados

Persistence
Request

## Reglas de Negocio Relacionadas

- `external_id` debe ser unico.
- `status`, `type` y `priority` deben indexarse para consultas frecuentes.
- Los metadatos auditables deben generarse desde el sistema.

## Flujo de Negocio

1. Se define el modelo relacional.
2. Se crean migraciones.
3. Se aplican restricciones unicas e indices.
4. Se capturan errores de integridad.
5. Se responde con conflicto cuando hay duplicados.

## Historias Candidatas

- Definir modelo SQLAlchemy de solicitud.
- Crear migracion inicial con Alembic.
- Crear indice unico sobre `external_id`.
- Crear indices para filtros frecuentes.
- Manejar duplicados concurrentes con `IntegrityError`.

## Base Tecnica de Referencia

- PostgreSQL en contenedor independiente.
- SQLAlchemy.
- Alembic.
- Volumen persistente.

## Metricas de Exito

- Datos persistentes tras reinicio.
- Duplicados bloqueados por la base.

## Fuera de Alcance

- Cache distribuida.
- Replicacion de base de datos.

## Preguntas Abiertas

- ¿Se usara UUID o entero autoincremental como PK interna?

## MVP

Si.

## Estado

Pendiente.

