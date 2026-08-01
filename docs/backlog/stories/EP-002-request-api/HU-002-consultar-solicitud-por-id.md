# HU-002 Consultar solicitud por ID

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-002 |
| Épica | EP-002 API de solicitudes |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Servicio consumidor |

## Objetivo

Obtener el detalle de una solicitud institucional existente.

## Historia de Usuario

Como consumidor de la API
quiero consultar una solicitud por su ID
para revisar su informacion completa.

## Reglas de Negocio

## BR-001

La consulta debe devolver `200 OK` cuando exista la solicitud.

## BR-002

La consulta debe devolver `404 Not Found` cuando no exista la solicitud.

## BR-003

La respuesta no debe exponer detalles internos de persistencia.

## Criterios de Aceptacion

## CA-001

El detalle se retorna con todos los campos de negocio visibles.

## CA-002

Si la solicitud no existe, el sistema informa el error de negocio correspondiente.

