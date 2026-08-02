# Plan de Implementación: Contenerización y entrega

**Branch**: `[007-containerization-and-delivery]` | **Date**: 2026-08-02 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/007-containerization-and-delivery/spec.md`

## Resumen

Empaquetar backend, consumer y PostgreSQL en una entrega reproducible mediante Docker Compose, con imágenes separadas, variables de entorno documentadas, volumen persistente y arranque ordenado basado en salud del servicio de base de datos.

## Contexto Técnico

**Language/Version**: Python 3.12+

**Primary Dependencies**: Docker, Docker Compose, FastAPI, Pytest, Uvicorn, PostgreSQL 16+

**Storage**: PostgreSQL con volumen persistente

**Testing**: Validación manual de Compose y pruebas automatizadas de arranque

**Target Platform**: Linux server / desarrollo local contenedorizado

**Project Type**: web-service

**Performance Goals**: Arranque reproducible con un solo comando y validación operativa inmediata

**Constraints**: backend, consumer y base de datos en contenedores separados; configuración por variables de entorno; sin Kubernetes; sin infraestructura como código; salud como mecanismo de orden de arranque

**Scale/Scope**: Un backend independiente, un consumer de apoyo y una instancia de PostgreSQL para revisión técnica local

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Desarrollo guiado por spec: aprobado
- Entrega container-first: aprobado
- Arquitectura backend por capas: aprobado
- Seguridad por defecto: aprobado
- Integridad de base de datos primero: aprobado
- Observabilidad por diseño: aprobado
- Pruebas como puerta de entrega: aprobado
- Simplicidad sobre ceremonia: aprobado
- La documentación forma parte del producto: aprobado
- Lenguaje canónico en español para narrativa del proyecto: aprobado

## Estructura del Proyecto

### Documentation (esta feature)

```text
specs/007-containerization-and-delivery/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md
```

### Source Code (repository root)

```text
Dockerfile
docker-compose.yml
.env.example
app/
├── main.py
├── api/
├── core/
├── domain/
├── schemas/
├── services/
├── repositories/
├── db/
└── middleware/

consumer/
├── main.py
├── client.py
├── config.py
└── logging.py

tests/
├── unit/
├── integration/
└── contract/
```

**Structure Decision**: La entrega se resolverá en la raíz del repositorio con Dockerfiles separados, `docker-compose.yml` y `.env.example`, manteniendo la estructura por capas del backend y el servicio consumidor como componentes independientes de despliegue.

## Fases de Trabajo

### Fase 0: Investigación

- Confirmar nombres de servicios, variables mínimas y puertos expuestos.
- Definir el orden de arranque mediante `healthcheck` y `depends_on`.
- Alinear el README con el flujo de ejecución local.

### Fase 1: Diseño

- Precisar la composición del stack local.
- Documentar variables de entorno obligatorias y ejemplos de uso.
- Alinear el flujo de contenedores con la arquitectura y con EP-003.

### Fase 2: Implementación

- Crear Dockerfile del backend.
- Crear Dockerfile del consumer.
- Crear `docker-compose.yml`.
- Crear `.env.example`.
- Añadir `healthcheck` para PostgreSQL y dependencias de arranque para backend y consumer.

### Fase 3: Pulido

- Verificar que `README.md` documente el arranque completo.
- Confirmar que no existan secretos en imágenes o documentación.
- Ajustar ejemplos de ejecución y validación.

## Dependencias

- EP-002 define la API que se ejecutará dentro del backend.
- EP-003 define la seguridad que debe funcionar dentro del contenedor backend.
- Esta épica no redefine la lógica de negocio, solo su entrega operativa.

## Riesgos y Mitigaciones

- **Riesgo**: Hacer el arranque demasiado complejo.  
  **Mitigación**: Usar solo `healthcheck` y `depends_on` para el orden de inicio.

- **Riesgo**: Exponer secretos en archivos de entorno o logs.  
  **Mitigación**: Documentar placeholders y mantener credenciales fuera de ejemplos reales.

- **Riesgo**: Acoplar la entrega a infraestructura no pedida.  
  **Mitigación**: Mantener el alcance en Docker Compose local y evitar Kubernetes o IaC.
