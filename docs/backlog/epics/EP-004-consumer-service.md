# EP-004 Servicio consumidor

## Objetivo

Construir un servicio contenedor independiente que actue como sistema externo de apoyo, procese un lote de solicitudes de prueba contra la API principal y demuestre resiliencia operativa ante fallos temporales sin detener toda la ejecucion.

## Problema que Resuelve

La prueba exige demostrar integracion realista entre un consumidor externo y la API principal, con control de timeout, reintentos y continuidad de ejecucion cuando una solicitud falla.

## Valor de Negocio

Permite validar el contrato del backend desde un cliente independiente, observar la respuesta ante errores y comprobar que la solucion funciona como stack integrado.

## Actores

- Servicio externo simulado
- API de solicitudes

## Dominios Involucrados

- Consumer
- Request

## Reglas de Negocio Relacionadas

- El consumidor debe enviar varias solicitudes en una sola ejecucion.
- Cada solicitud debe procesarse de forma independiente.
- El consumidor debe consultar posteriormente el estado de la solicitud cuando la operacion haya sido exitosa.
- El consumidor debe registrar el resultado de cada peticion.
- El consumidor debe configurar timeout y numero maximo de reintentos.
- El consumidor debe reintentar errores temporales, como errores de conexion o respuestas 5xx.
- El consumidor no debe reintentar errores definitivos, como respuestas 4xx.
- El consumidor debe continuar su ejecucion aunque una solicitud falle.

## Flujo de Negocio

1. El consumidor prepara un lote de solicitudes de ejemplo.
2. Para cada solicitud, ejecuta el envio contra la API.
3. Si ocurre un fallo temporal, reintenta segun la politica configurada.
4. Si la solicitud se crea correctamente, consulta su estado posterior.
5. Registra el resultado de cada peticion y continua con la siguiente.

## Historias de Usuario

- [HU-001 Enviar solicitudes de prueba](../stories/EP-004-consumer-service/HU-001-enviar-solicitudes-de-prueba.md)
- [HU-002 Configurar timeout y reintentos](../stories/EP-004-consumer-service/HU-002-timeout-y-reintentos.md)
- [HU-003 Consultar estado y registrar resultados](../stories/EP-004-consumer-service/HU-003-consultar-estado-y-registrar-resultados.md)

## Base Tecnica de Referencia

- Contenedor independiente.
- Cliente HTTP con timeout y reintentos.
- Logging estructurado.

## Metricas de Exito

- Ejecucion continua aunque una solicitud falle.
- Trazabilidad por intento y por solicitud.
- Cada peticion queda con resultado observable.

## Fuera de Alcance

- UI del consumidor.
- Persistencia propia del consumidor.

## Preguntas Abiertas

- El lote de solicitudes de prueba puede definirse fijo en el codigo o parametrizable por configuracion.

## MVP

Si.

## Estado

Pendiente.
