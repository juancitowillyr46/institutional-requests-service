# HU-002 Manejo de duplicados concurrentes

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-002 |
| Épica | EP-003 Persistencia e integridad |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | API de solicitudes |

## Objetivo

Evitar que dos peticiones concurrentes con el mismo identificador externo creen registros duplicados.

## Historia de Usuario

Como sistema backend
quiero bloquear duplicados concurrentes
para preservar la integridad de los datos.

## Reglas de Negocio

## BR-001

La verificacion previa no es suficiente por si sola.

## BR-002

La base de datos debe imponer la unicidad.

## BR-003

La aplicacion debe capturar el error de integridad y traducirlo a `409 Conflict`.

## Criterios de Aceptacion

## CA-001

Dos inserciones concurrentes con el mismo `external_id` no crean dos filas.

## CA-002

Una peticion obtiene exito y la otra recibe conflicto.

