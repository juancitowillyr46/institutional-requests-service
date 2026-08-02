# Contrato: Flujo del consumer

## Objetivo

Documentar el comportamiento esperado del servicio consumidor al autenticarse y consumir la API protegida.

## Flujo esperado

1. Leer credenciales root desde variables de entorno.
2. Solicitar un JWT al backend.
3. Consumir un endpoint protegido usando `Authorization: Bearer <token>`.
4. Reportar éxito o fallo de forma clara.

## Errores esperados

- Error de autenticación.
- Error de conectividad.
- Timeout.
- Respuesta no exitosa del backend.
