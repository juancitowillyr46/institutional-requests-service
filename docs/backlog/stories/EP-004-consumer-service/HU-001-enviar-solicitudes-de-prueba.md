# HU-001 Enviar solicitudes de prueba

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-001 |
| Épica | EP-004 Servicio consumidor |
| Prioridad | Alta |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Servicio consumidor |

## Objetivo

Ejecutar un lote de peticiones de ejemplo contra la API principal y continuar aunque una de ellas falle.

## Historia de Usuario

Como servicio consumidor
quiero enviar varias solicitudes de prueba
para simular un sistema externo real sin detener toda la ejecucion si una falla.

## Reglas de Negocio

## BR-001

El consumidor debe trabajar con varias solicitudes en la misma ejecucion.

## BR-002

El consumidor debe continuar aunque una peticion falle.

## BR-003

Cada solicitud debe poder registrarse de forma independiente en el resultado final.

## Criterios de Aceptacion

## CA-001

El consumidor emite varias peticiones a la API en una sola ejecucion.

## CA-002

El consumidor registra el resultado de cada envio y no detiene el lote por una sola falla.
