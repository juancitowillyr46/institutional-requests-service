# EP-002 API de solicitudes

## Objetivo

Implementar la API principal para registrar, consultar, listar y actualizar solicitudes institucionales.

## Problema que Resuelve

La organizacion necesita un servicio backend REST para recibir solicitudes desde un sistema externo y permitir su consulta posterior.

## Valor de Negocio

Centraliza el flujo de solicitudes y habilita integracion con otros sistemas.

## Actores

Servicio consumidor
Usuario tecnico o integrador

## Dominios Involucrados

Request

## Reglas de Negocio Relacionadas

- La API debe permitir crear una solicitud.
- La API debe permitir consultar una solicitud por ID.
- La API debe permitir listar solicitudes con filtros.
- La API debe permitir actualizar el estado de una solicitud.
- Los filtros deben poder combinarse.

## Flujo de Negocio

1. El consumidor envia una solicitud valida.
2. La API valida el payload.
3. La API persiste la solicitud.
4. La API expone consultas y filtros.
5. La API permite actualizar solo el estado.

## Historias Candidatas

- Crear solicitud institucional.
- Consultar solicitud por ID.
- Listar solicitudes con filtros y paginacion.
- Actualizar estado de solicitud.
- Exponer manejo coherente de errores HTTP.

## Base Tecnica de Referencia

- FastAPI.
- Pydantic.
- Capa de servicios.
- Capa de repositorios.

## Metricas de Exito

- CRUD funcional minimo alineado con la prueba.
- Respuestas HTTP consistentes.

## Fuera de Alcance

- Edicion parcial de campos distintos al estado.
- Borrado fisico de solicitudes.

## Preguntas Abiertas

- ¿La lista debera ordenar por fecha descendente como default?

## MVP

Si.

## Estado

Pendiente.

