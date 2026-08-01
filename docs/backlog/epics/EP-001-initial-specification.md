# EP-001 Fundamentos y especificacion

## Objetivo

Definir el contrato funcional y tecnico del servicio de solicitudes institucionales antes de implementar comportamiento.

## Problema que Resuelve

Sin una especificacion clara, la implementacion puede divergir en reglas de negocio, codigos HTTP, validaciones, catologos y formato de errores.

## Valor de Negocio

Asegura trazabilidad entre la prueba tecnica, la implementacion y la documentacion final.

## Actores

Equipo de desarrollo
Revisor tecnico

## Dominios Involucrados

Request
Catalog
Error Contract

## Reglas de Negocio Relacionadas

- Cada solicitud debe tener un identificador externo unico.
- El tipo de solicitud, el estado y la prioridad deben pertenecer a catalogos cerrados.
- La fecha de creacion y actualizacion se generan en el sistema.
- Los errores funcionales no deben exponer detalles internos de persistencia.

## Flujo de Negocio

1. Se define el contrato funcional.
2. Se definen catalogos y validaciones.
3. Se define el contrato OpenAPI.
4. Se documentan criterios de error y respuestas esperadas.
5. Se documentan decisiones tecnicas en ADR.

## Historias Candidatas

- Definir contrato funcional de la solicitud.
- Definir catalogos de tipos, estados y prioridades.
- Definir contrato OpenAPI del servicio.
- Definir formato de errores y codigos HTTP.
- Registrar decisiones arquitectonicas iniciales.

## Base Tecnica de Referencia

- FastAPI para documentacion automatica.
- Pydantic para contrato de entrada y salida.
- ADRs cortos en `docs/adr/`.

## Metricas de Exito

- Contrato funcional documentado.
- Contrato tecnico documentado.
- OpenAPI alineado con la prueba.

## Fuera de Alcance

- Implementacion de endpoints.
- Persistencia en base de datos.
- Integracion con el consumidor.

## Preguntas Abiertas

- ¿Se permitira cualquier transicion valida de estado o se limitara mediante maquina de estados?

## MVP

Si.

## Estado

Pendiente.

