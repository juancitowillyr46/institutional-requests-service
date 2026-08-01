# Product Name

Institutional Requests Service

---

# Product Vision

`institutional-requests-service` es un servicio backend para recibir, consultar y actualizar solicitudes institucionales desde sistemas externos, con una implementacion preparada para contenerizacion, pruebas automatizadas y futura adopcion en AWS.

Su objetivo es demostrar una solucion backend mantenible, bien documentada y operable, con foco en integridad, observabilidad y resiliencia.

---

# Product Mission

Ayudar a centralizar el ciclo de vida de solicitudes institucionales en un servicio claro, auditable y facil de integrar.

---

# Problem Statement

Las solicitudes institucionales suelen gestionarse mediante herramientas dispersas o integraciones poco controladas, lo que dificulta:

- evitar duplicados,
- seguir el estado de procesamiento,
- mantener trazabilidad de intentos,
- integrar consumidores externos con contrato claro,
- operar la solucion con logs y health checks.

---

# Target Users

## Primary

- Equipo tecnico evaluador.
- Equipo de desarrollo backend.
- Sistemas externos consumidores.

## Secondary

- Operacion o soporte tecnico.

---

# Product Scope (MVP)

## Request Management

- Crear solicitudes.
- Consultar solicitudes por ID.
- Listar solicitudes con filtros.
- Actualizar estado.

## Operational Support

- Health checks.
- Logging estructurado.
- Correlation ID.

## Resilience

- Reintentos configurables en el consumer.
- Timeouts configurables.
- Rechazo de errores definitivos sin reintento.

## Delivery

- Docker Compose.
- PostgreSQL en contenedor independiente.
- Pruebas automatizadas.
- README completo.
- Documento AWS.
- Flujograma de arquitectura.

---

# User Roles

## External System

Sistema que envia solicitudes hacia la API.

Capacidades:

- Crear solicitudes.
- Consultar estado.

## Technical Reviewer

Persona que valida la prueba tecnica.

Capacidades:

- Ejecutar la solucion.
- Revisar logs.
- Verificar contratos.
- Sustentar decisiones tecnicas.

---

# Core Business Flow

1. El consumer envia solicitudes de prueba.
2. La API valida y persiste la solicitud.
3. El sistema retorna el estado inicial.
4. El consumer consulta posteriormente la solicitud.
5. La API expone health checks y logs para operacion.

---

# Out Of Scope (MVP)

- Portal web.
- Auth compleja de usuarios.
- Multi-tenant.
- Manejo de adjuntos.
- Workflows avanzados de aprobacion.
- Integracion real con AWS en esta entrega.

