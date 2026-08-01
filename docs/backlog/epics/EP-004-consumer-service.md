# EP-004 Servicio consumidor

## Objetivo

Construir un servicio contenedor que simule un sistema externo y ejerza la API principal con reintentos y control de fallos.

## Problema que Resuelve

La prueba exige demostrar integracion realista y resiliencia ante errores temporales sin interrumpir la ejecucion completa.

## Valor de Negocio

Permite validar el contrato del backend y probar el comportamiento ante carga y errores.

## Actores

Servicio externo simulado
API de solicitudes

## Dominios Involucrados

Consumer
Request

## Reglas de Negocio Relacionadas

- El consumidor debe enviar varias solicitudes.
- Debe consultar posteriormente su estado.
- Debe registrar el resultado de cada intento.
- Debe reintentar errores temporales.
- No debe reintentar errores 4xx.

## Flujo de Negocio

1. El consumidor prepara una lista de solicitudes.
2. Envía cada solicitud a la API.
3. Si hay error temporal, reintenta segun politica.
4. Si la solicitud se crea, consulta el estado.
5. Registra el resultado final.

## Historias Candidatas

- Enviar solicitudes de prueba a la API.
- Reintentar fallos temporales con timeout configurable.
- No reintentar errores definitivos.
- Consultar posteriormente el estado de la solicitud.
- Registrar el resultado de cada peticion.

## Base Tecnica de Referencia

- Contenedor independiente.
- Cliente HTTP con timeout y reintentos.
- Logging estructurado.

## Metricas de Exito

- Ejecucion continua aunque una solicitud falle.
- Trazabilidad por intento.

## Fuera de Alcance

- UI del consumidor.
- Persistencia propia del consumidor.

## Preguntas Abiertas

- ¿El consumidor trabajara con data fija o leera un archivo de ejemplo?

## MVP

Si.

## Estado

Pendiente.

