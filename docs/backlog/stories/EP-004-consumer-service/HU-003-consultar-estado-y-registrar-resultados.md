# HU-003 Consultar estado y registrar resultados

## Información General

| Campo | Valor |
| --- | --- |
| ID | HU-003 |
| Épica | EP-004 Servicio consumidor |
| Prioridad | Media |
| MVP | Sí |
| Estado | Pendiente |
| Actor Principal | Servicio consumidor |

## Objetivo

Consultar el estado de una solicitud creada exitosamente y registrar el resultado final de cada peticion procesada por el consumer.

## Historia de Usuario

Como servicio consumidor
quiero consultar el estado de cada solicitud creada
para validar que la API responde de forma consistente y conservar el resultado de cada intento.

## Reglas de Negocio

## BR-001

Si la solicitud se crea correctamente, el consumer puede consultar su estado posterior.

## BR-002

El consumer debe registrar el resultado final de cada solicitud procesada.

## BR-003

El consumer debe conservar la ejecucion del lote aunque una solicitud falle.

## Criterios de Aceptacion

## CA-001

El consumer consulta el estado de la solicitud cuando el flujo de creacion fue exitoso.

## CA-002

El consumer registra un resultado observable por cada peticion.

## CA-003

El consumer continua procesando el resto del lote si una peticion falla.
