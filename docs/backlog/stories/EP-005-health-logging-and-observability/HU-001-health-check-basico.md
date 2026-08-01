# HU-001 Health check basico

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-001 |
| Épica | EP-005 Salud, logs y observabilidad |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Revisor tecnico |

## Objetivo

Exponer un endpoint de vida basico para validar que el proceso esta activo.

## Historia de Usuario

Como operador tecnico
quiero consultar el estado basico del servicio
para verificar si el proceso responde.

## Reglas de Negocio

## BR-001

`GET /health` debe responder sin depender de la base de datos.

## Criterios de Aceptacion

## CA-001

La respuesta debe indicar estado operativo del servicio.

