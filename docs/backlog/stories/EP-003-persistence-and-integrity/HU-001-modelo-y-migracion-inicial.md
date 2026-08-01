# HU-001 Modelo y migracion inicial de solicitudes

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-001 |
| Épica | EP-003 Persistencia e integridad |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | API de solicitudes |

## Objetivo

Definir el modelo relacional de solicitudes y crear la migracion inicial para PostgreSQL.

## Historia de Usuario

Como equipo de desarrollo
quiero definir el modelo de base de datos de solicitudes
para persistir la informacion de forma consistente.

## Reglas de Negocio

## BR-001

`external_id` debe ser unico.

## BR-002

`status`, `type` y `priority` deben persistirse como valores validos del dominio.

## BR-003

La tabla debe incluir auditoria basica de creacion y actualizacion.

## Criterios de Aceptacion

## CA-001

La tabla se crea mediante migracion.

## CA-002

La tabla contiene indice unico en `external_id`.

## CA-003

La tabla contiene indices para `status`, `type` y `priority`.

