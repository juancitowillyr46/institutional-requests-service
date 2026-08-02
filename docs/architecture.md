# Arquitectura del Servicio

Este documento define la arquitectura base del servicio `institutional-requests-service` antes de entrar al spec funcional.

La propuesta prioriza simplicidad operativa, claridad de responsabilidades y facilidad de evaluacion para la prueba tecnica.

---

## Objetivo Arquitectonico

Construir una API backend en Python que permita crear, consultar y actualizar solicitudes institucionales, con persistencia en PostgreSQL, un servicio consumidor independiente y una base operativa apta para contenerizacion.

La solucion nace desde el inicio como un sistema contenerizado. No se considera un paso posterior ni una fase de empaquetado final.

---

## Arquitectura en Capas

La solucion se implementa con una arquitectura en capas ligera.

```text
app/
├── main.py
├── api/
│   ├── routes/
│   └── dependencies/
├── core/
│   ├── config.py
│   ├── logging.py
│   └── exceptions.py
├── domain/
│   ├── enums.py
│   ├── models.py
│   └── rules.py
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
```

### Responsabilidades por capa

#### `api`

- Expone endpoints HTTP.
- Traduce requests y responses.
- Valida dependencias de entrada.
- No contiene reglas de negocio complejas.
- Protege los endpoints de negocio mediante dependencias de autenticacion.

#### `services`

- Contiene la logica de negocio.
- Orquesta validaciones de dominio.
- Coordina transacciones y manejo de errores.
- Define el comportamiento funcional de la solicitud.

#### `repositories`

- Encapsula acceso a datos.
- Ejecuta consultas SQLAlchemy.
- Aisla la capa de negocio de los detalles de persistencia.

#### `domain`

- Define entidades de dominio, enums y reglas.
- Centraliza catalogos y restricciones de negocio.
- Evita que los valores del dominio queden dispersos por el codigo.

#### `schemas`

- Define contratos Pydantic de entrada y salida.
- Representa el contrato estable de la API.

#### `db`

- Gestiona engine, sesiones y base declarativa.
- Centraliza configuracion de PostgreSQL.

#### `core`

- Maneja configuracion, excepciones y logging.
- Reune decisiones transversales del servicio.
- Centraliza tambien la emision y validacion de JWT.

#### `middleware`

- Inyecta correlation ID.
- Estandariza trazabilidad entre peticiones.

#### `consumer`

- Simula un sistema externo.
- Ejecuta timeouts cortos.
- En el caso base falla de forma inmediata sin reintentos automáticos.
- Propaga `X-Request-ID` para trazabilidad.

---

## Flujo de Peticion

```text
HTTP Request
  -> API Route
  -> Schema Validation
  -> Service Layer
  -> Repository Layer
  -> PostgreSQL
  -> Response Mapping
```

---

## Principios de Diseno

- Separacion clara entre transporte, negocio y persistencia.
- Reglas de negocio concentradas en servicios y dominio.
- Persistencia protegida por restricciones de base de datos.
- Errores funcionales traducidos a respuestas HTTP coherentes.
- Autenticacion JWT stateless para los endpoints protegidos.
- Logging estructurado y trazable.
- Configuracion por variables de entorno.

---

## Stack de Desarrollo

### Backend principal

- Python 3.12+
- FastAPI
- Pydantic
- SQLAlchemy 2.x
- Alembic
- Uvicorn

### Base de datos

- PostgreSQL 16+

### Servicio consumidor

- Python 3.12+
- HTTP client con soporte de timeout corto
- Sin reintentos automáticos en el caso base
- Logging estructurado

### Pruebas

- Pytest
- httpx o TestClient para integracion HTTP
- Fixtures compartidas para autenticacion, API, persistencia, health y consumer
- Cobertura por contrato e integracion para los flujos criticos

### Infraestructura local

- Docker
- Docker Compose
- Dockerfiles separados por servicio
- Volumen persistente para PostgreSQL
- Red interna para comunicacion entre servicios

### Observabilidad

- Logs estructurados en stdout
- Correlation ID por request
- Health checks `/health` y `/health/ready`

---

## Decisiones Tecnicas

### 1. Arquitectura simple por capas

No se usara una Clean Architecture pesada. Para la prueba tecnica basta una separacion razonable y explicable entre rutas, servicios y repositorios.

### 2. Unicidad garantizada por base de datos

El campo `external_id` se protege con constraint `UNIQUE` en PostgreSQL. La validacion previa en aplicacion no reemplaza la proteccion en base.

### 3. Duplicados concurrentes

La aplicacion capturara `IntegrityError` y lo convertira en conflicto HTTP `409`.

### 4. Readiness separada de liveness

- `/health` verifica que el proceso responde.
- `/health/ready` verifica conectividad con PostgreSQL.

### 5. Consumidor con resiliencia

El servicio consumidor aplicara:

- timeout configurable,
- fallo inmediato ante indisponibilidad o timeout,
- sin reintentos automaticos en el caso base,
- propagacion de `X-Request-ID` para trazabilidad.

---

## Servicios y Contenedores

La solucion estara compuesta por:

```text
api
consumer
db
```

Cada servicio tendra su propio contenedor y su propia configuracion de entorno.

### Imagenes

- `api`
- `consumer`
- `postgres:16`

### Comando Canonico de Ejecucion

```bash
docker compose up --build
```

### Orden de Arranque

1. PostgreSQL inicia con volumen persistente.
2. Backend construye imagen y espera la base.
3. Se aplican migraciones o inicializacion de esquema.
4. Consumer construye imagen y ejecuta su flujo.
5. La suite automatizada valida API, auth, persistencia, health, observabilidad y consumer.

---

## Estrategia de Pruebas

La suite automatizada vive en `tests/` y se organiza por contrato, integracion y validacion del consumer.

Ejecucion recomendada:

```bash
uv run --extra dev pytest -q
uv run --extra dev pytest tests/contract -q
uv run --extra dev pytest tests/integration -q
```

Cobertura prioritaria:

- flujos criticos de la API de solicitudes,
- autenticacion JWT,
- persistencia e integridad,
- health y observabilidad basica,
- consumer de integracion,
- ejecucion reproducible en local y Docker Compose.

### Reglas de Contenerizacion

- El backend no debe depender del entorno host.
- El consumer debe correr dentro de su propio contenedor.
- La configuracion sensible debe vivir en variables de entorno.
- Los puertos expuestos deben ser minimos y explicitamente declarados.
- La red interna de Compose debe conectar API, consumer y PostgreSQL.
- PostgreSQL no debe exponerse como dependencia publica fuera del stack local.

---

## Flujo Operativo Esperado

1. Docker Compose levanta PostgreSQL.
2. Se ejecutan migraciones.
3. El backend expone API y health checks.
4. El consumer ejecuta sus solicitudes.
5. Los logs quedan visibles con `docker compose logs -f`.

---

## Estrategia de Implementacion Inicial

La primera fase del proyecto debe crear inmediatamente:

- `Dockerfile` del backend.
- `Dockerfile` del consumer.
- `docker-compose.yml`.
- `.env.example`.
- estrategia de health checks.
- entrypoint o comando de arranque para migraciones y servicio.

---

## JWT Security Flow

El backend validara el JWT en cada endpoint protegido.

```mermaid
sequenceDiagram
    autonumber
    participant C as Consumer
    participant A as API
    participant S as Security Layer
    participant D as Database

    C->>A: POST /api/v1/requests (Authorization: Bearer JWT)
    A->>S: Validate token signature, exp, roles
    S-->>A: Token valid
    A->>D: Persist request
    D-->>A: Insert OK
    A-->>C: 201 Created
```

```mermaid
sequenceDiagram
    autonumber
    participant C as Consumer
    participant A as API
    participant S as Security Layer

    C->>A: GET /api/v1/requests/{id} (Authorization: Bearer JWT)
    A->>S: Validate token
    S-->>A: Token expired or invalid
    A-->>C: 401 Unauthorized
```

Esto permite que el spec, los tests y la implementacion ya nazcan sobre la misma base ejecutable.
