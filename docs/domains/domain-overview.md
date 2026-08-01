# Domain Overview

`institutional-requests-service` es un backend enfocado en la gestion de solicitudes institucionales recibidas desde un sistema externo y consumidas por un servicio simulador para pruebas.

El dominio se mantiene intencionalmente pequeno para esta prueba tecnica y prioriza:

- validacion de datos,
- integridad de persistencia,
- trazabilidad operativa,
- resiliencia ante fallos temporales.

---

## Domain Principles

### Request-Centered Model

La entidad central es `Request`.

Todo el flujo gira alrededor de registrar, consultar, listar y actualizar una solicitud.

### Controlled Catalogs

El dominio usa catalogos cerrados para:

- tipo de solicitud,
- estado,
- prioridad.

Esto evita valores libres y facilita validacion, documentacion y pruebas.

### Persistence First Integrity

La unicidad de `external_id` se garantiza en base de datos.

La aplicacion complementa esa garantia con manejo de excepciones y respuestas HTTP correctas.

### Operational Tracing

El consumidor y la API deben dejar evidencia operativa suficiente para entender:

- que se envio,
- cuantas veces se intento,
- cuanto tardo,
- que fallo,
- que resultado final quedo registrado.

---

## Request

Representa una solicitud institucional recibida por el sistema.

### Rules

- Tiene un identificador externo unico.
- Tiene un tipo de solicitud valido.
- Tiene nombre del solicitante.
- Tiene correo valido.
- Tiene descripcion.
- Tiene prioridad.
- Tiene estado actual.
- Fecha de creacion y actualizacion son gestionadas por el sistema.

### States

- `RECEIVED`
- `IN_PROGRESS`
- `COMPLETED`
- `REJECTED`

---

## Request Type

Representa la clasificacion funcional de la solicitud.

### Values

- `ACCESS_TO_PLATFORM`
- `TECHNICAL_SUPPORT`
- `ACADEMIC`
- `ADMINISTRATIVE`

---

## Request Priority

Representa el nivel de atencion requerido.

### Values

- `LOW`
- `MEDIUM`
- `HIGH`

---

## Request Attempt Log

Representa trazabilidad tecnica de los intentos del consumidor contra la API.

### Purpose

- Registrar el numero de intento.
- Registrar codigo HTTP.
- Registrar error si ocurre.
- Registrar tiempos de respuesta.

---

## Domain Boundaries

- La API publica gestiona el contrato.
- Los servicios coordinan reglas.
- Los repositorios guardan y consultan datos.
- El consumer no forma parte del dominio de negocio, pero si del ecosistema operativo de la prueba.

