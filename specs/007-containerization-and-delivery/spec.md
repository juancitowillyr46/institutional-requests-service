# Feature Specification: Contenerización y entrega

**Feature Branch**: `[007-containerization-and-delivery]`

**Created**: 2026-08-02

**Status**: Draft

**Input**: User description: "EP-007 Contenerización y entrega del servicio Institutional Requests Service."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Levantar la solución completa con Docker Compose (Priority: P1)

Como revisor técnico, quiero ejecutar la solución completa con un solo comando para validar rápidamente el entregable sin configuración manual compleja.

**Why this priority**: La prueba técnica debe poder revisarse y demostrarse de forma reproducible desde el primer intento.

**Independent Test**: Se puede validar ejecutando `docker compose up --build` y confirmando que backend, consumer y PostgreSQL quedan levantados.

**Acceptance Scenarios**:

1. **Given** un repositorio clonado, **When** se ejecuta `docker compose up --build`, **Then** los servicios principales se levantan de forma ordenada.
2. **Given** la solución levantada, **When** el revisor consulta los contenedores activos, **Then** observa backend, consumer y PostgreSQL ejecutándose.

---

### User Story 2 - Construir imágenes separadas para backend y consumer (Priority: P1)

Como equipo de desarrollo, quiero generar imágenes distintas para backend y consumer para mantener responsabilidades separadas y facilitar la ejecución local.

**Why this priority**: Las imágenes separadas reducen acoplamiento y hacen más clara la entrega técnica.

**Independent Test**: Se puede validar construyendo ambas imágenes sin depender del entorno host y revisando que cada una arranca con su propio comando.

**Acceptance Scenarios**:

1. **Given** el código fuente disponible, **When** se construyen las imágenes, **Then** backend y consumer se empaquetan en artefactos separados.
2. **Given** una imagen construida, **When** se ejecuta, **Then** arranca con la configuración esperada de su servicio.

---

### User Story 3 - Configurar entorno reproducible y documentado (Priority: P2)

Como equipo de desarrollo, quiero definir variables de entorno y documentación de arranque para que el entorno local sea reproducible.

**Why this priority**: La solución debe poder revisarse sin secretos hardcodeados ni pasos ambiguos.

**Independent Test**: Se puede validar usando `.env.example`, la documentación de ejecución y el arranque sin editar el código fuente.

**Acceptance Scenarios**:

1. **Given** un archivo `.env.example`, **When** el revisor lo usa como referencia, **Then** identifica las variables necesarias para levantar la solución.
2. **Given** la documentación del proyecto, **When** se sigue el flujo de arranque, **Then** el entorno se levanta de forma consistente.

---

### User Story 4 - Asegurar arranque ordenado y disponibilidad operativa (Priority: P2)

Como equipo de desarrollo, quiero que PostgreSQL arranque antes del backend y que el backend espere disponibilidad para evitar fallos de inicio.

**Why this priority**: Un orden de arranque claro evita errores intermitentes y mejora la experiencia de validación.

**Independent Test**: Se puede validar observando que la base queda disponible antes de que backend y consumer empiecen su flujo normal.

**Acceptance Scenarios**:

1. **Given** PostgreSQL aún no está listo, **When** el backend intenta arrancar, **Then** espera hasta que la base esté disponible.
2. **Given** la base está disponible, **When** el backend y el consumer inician, **Then** continúan el arranque sin intervención manual.

---

### Edge Cases

- ¿Qué pasa si la base de datos tarda más de lo esperado en iniciar?
- ¿Qué pasa si una variable de entorno obligatoria no está definida?
- ¿Qué pasa si el comando de arranque se ejecuta en un entorno sin Docker?
- ¿Qué pasa si una imagen se construye correctamente pero el contenedor falla al iniciar?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema DEBE poder levantarse con un solo comando de Docker Compose.
- **FR-002**: El sistema DEBE ejecutar backend, consumer y PostgreSQL en contenedores separados.
- **FR-003**: El sistema DEBE proporcionar Dockerfiles separados para backend y consumer.
- **FR-004**: El sistema DEBE definir variables de entorno documentadas para configuración de ejecución.
- **FR-005**: El sistema DEBE incluir un archivo `.env.example` con las variables requeridas para levantar la solución.
- **FR-006**: El sistema DEBE asegurar que PostgreSQL use volumen persistente.
- **FR-007**: El sistema DEBE respetar un orden de arranque donde PostgreSQL esté disponible antes de que el backend opere.
- **FR-008**: El sistema DEBE documentar el flujo de ejecución local en el README raíz del proyecto.
- **FR-009**: El sistema DEBE evitar exponer secretos, credenciales o configuraciones sensibles en imágenes o documentación.
- **FR-010**: El sistema DEBE mantenerse alineado con la arquitectura por capas y con las decisiones del backlog del proyecto.

### Key Entities *(include if feature involves data)*

- **Docker Compose**: Representa la definición de servicios, redes, volúmenes y orden de arranque de la solución.
- **Imagen del backend**: Representa el artefacto ejecutable del servicio API.
- **Imagen del consumer**: Representa el artefacto ejecutable del servicio consumidor.
- **Variables de entorno**: Representan la configuración externa requerida para ejecutar la solución.
- **Volumen de PostgreSQL**: Representa la persistencia local de los datos de la base.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Un revisor puede iniciar toda la solución con un único comando sin pasos manuales adicionales.
- **SC-002**: El backend, el consumer y PostgreSQL se ejecutan como servicios separados y verificables.
- **SC-003**: La configuración de ejecución puede reproducirse desde la documentación y el archivo de variables de ejemplo.
- **SC-004**: La base de datos conserva sus datos entre reinicios del stack local.
- **SC-005**: La solución no depende de secretos hardcodeados para arrancar.

## Assumptions

- El backend, el consumer y PostgreSQL forman parte de la entrega local obligatoria.
- La implementación de negocio de solicitudes ya existe o se desarrollará en otras épicas.
- El entorno de ejecución local utilizará Docker y Docker Compose.
- La documentación raíz del proyecto debe explicar el flujo de arranque de forma directa y verificable.
