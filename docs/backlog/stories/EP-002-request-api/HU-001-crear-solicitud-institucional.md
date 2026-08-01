# HU-001 Crear solicitud institucional

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-001 |
| Épica | EP-002 API de solicitudes |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Servicio consumidor |

## Objetivo

Registrar una nueva solicitud institucional a traves de la API REST.

## Historia de Usuario

Como sistema institucional
quiero registrar una solicitud
para iniciar su procesamiento.

## Reglas de Negocio

## BR-001

Todos los campos obligatorios deben validarse.

## BR-002

El identificador externo no puede repetirse.

## BR-003

El sistema debe generar fechas de creacion y actualizacion.

## BR-004

La respuesta exitosa debe ser `201 Created`.

## Criterios de Aceptacion

## CA-001

Cuando el payload es valido, el sistema crea la solicitud.

## CA-002

Cuando el identificador externo ya existe, el sistema responde `409 Conflict`.

## CA-003

Cuando faltan campos obligatorios, el sistema responde `422 Unprocessable Entity`.

