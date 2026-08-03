# HU-002 Configurar timeout y reintentos

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-002 |
| Épica | EP-004 Servicio consumidor |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Servicio consumidor |

## Objetivo

Configurar timeout y numero maximo de reintentos para que el consumidor pueda recuperarse de fallos temporales sin reintentar errores definitivos.

## Historia de Usuario

Como servicio consumidor
quiero configurar timeout y reintentos
para intentar de nuevo solo cuando el fallo sea temporal.

## Reglas de Negocio

## BR-001

El consumidor debe aceptar un timeout configurable para sus llamadas HTTP.

## BR-002

El consumidor debe aceptar un numero maximo de reintentos configurable.

## BR-003

El consumidor debe reintentar errores de conexion y respuestas 5xx.

## BR-004

El consumidor no debe reintentar respuestas 4xx.

## Criterios de Aceptacion

## CA-001

El consumidor falla rapido cuando la API no responde dentro del timeout configurado.

## CA-002

El consumidor reintenta solo errores temporales hasta el limite configurado.

## CA-003

El consumidor detiene los reintentos cuando recibe un error definitivo 4xx.
