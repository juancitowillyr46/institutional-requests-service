# Tasks: Servicio consumidor

**Input**: Design documents from `/specs/004-consumer-service/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Fase 1: Preparación (Infraestructura Compartida)

**Propósito**: Preparar la base documental y operativa del consumer.

- [x] T001 Confirmar la estructura del feature en `specs/004-consumer-service/` y verificar que existan `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` y `tasks.md`.
- [x] T002 Sincronizar `.specify/feature.json` con el directorio canónico `specs/004-consumer-service`.
- [x] T003 Alinear la documentación del consumer con `docs/contracts/api-reference.md`, `docs/security.md`, `README.md` y `docs/architecture.md`.

## Fase 2: Fundacional (Prerrequisitos Bloqueantes)

**Propósito**: Establecer la base mínima para autenticar y consumir la API.

**⚠️ CRÍTICO**: Ninguna historia debe implementarse hasta que esta fase esté lista.

- [x] T004 Definir la configuración del consumer en `consumer/config.py` para leer variables de entorno.
- [x] T005 Definir cliente HTTP y manejo de respuestas en `consumer/client.py`.
- [x] T006 Definir la ejecución principal del consumer en `consumer/main.py`.
- [x] T007 Definir contrato de datos mínimo para autenticación y consumo en `specs/004-consumer-service/data-model.md`.
- [x] T008 Definir el contrato documental del flujo del consumer en `specs/004-consumer-service/contracts/`.

**Punto de Control**: El consumer tiene la base mínima para autenticar y consumir endpoints protegidos.

## Fase 3: Historia de Usuario 1 - Obtener JWT (Prioridad: P1)

**Objetivo**: Permitir que el consumer obtenga un JWT válido desde el backend.

**Prueba Independiente**: Se puede autenticar con credenciales root válidas y obtener un token utilizable.

- [x] T009 [US1] Definir el flujo de obtención de token en `consumer/client.py`.
- [x] T010 [US1] Implementar la lectura de credenciales root desde variables de entorno en `consumer/config.py`.
- [x] T011 [US1] Documentar el flujo de autenticación del consumer en `specs/004-consumer-service/quickstart.md`.

## Fase 4: Historia de Usuario 2 - Consumir API protegida (Prioridad: P1)

**Objetivo**: Permitir que el consumer invoque endpoints protegidos del backend.

**Prueba Independiente**: Se puede validar una llamada exitosa a la API protegida con el JWT obtenido.

- [x] T012 [US2] Implementar el consumo de un endpoint protegido en `consumer/client.py`.
- [x] T013 [US2] Alinear la respuesta del consumer con el contrato esperado del backend.
- [x] T014 [US2] Verificar que el consumer use `Authorization: Bearer <token>`.

## Fase 5: Historia de Usuario 3 - Manejar errores operativos (Prioridad: P2)

**Objetivo**: Permitir que el consumer informe fallos de red, autenticación y respuesta.

**Prueba Independiente**: Se puede provocar un fallo y confirmar que el mensaje es claro.

- [x] T015 [US3] Implementar manejo de timeout y conectividad en `consumer/client.py`.
- [x] T016 [US3] Implementar mensajes de error claros en `consumer/main.py`.
- [x] T017 [US3] Verificar que los fallos no expongan secretos ni credenciales reales.
- [x] T018 [US3] Verificar que `urllib` falle de forma inmediata ante timeout o backend no disponible, sin reintentos automáticos, en `consumer/client.py`.

## Fase 6: Historia de Usuario 4 - Ejecutarse como servicio independiente (Prioridad: P2)

**Objetivo**: Permitir ejecutar el consumer como servicio separado dentro de Docker Compose.

**Prueba Independiente**: Se puede levantar el consumer como contenedor y conectarlo al backend por red interna.

- [x] T019 [US4] Alinear el arranque del consumer con `consumer/Dockerfile` y `docker-compose.yml`.
- [x] T020 [US4] Asegurar que el consumer use configuración por entorno.
- [x] T021 [US4] Verificar que el consumer no dependa del host para operar normalmente.

## Fase 7: Historia de Usuario 5 - Documentación de uso (Prioridad: P3)

**Objetivo**: Hacer evidente cómo ejecutar y validar el consumer.

**Prueba Independiente**: Un revisor puede seguir la guía y entender el propósito del consumer.

- [x] T022 [US5] Completar `specs/004-consumer-service/quickstart.md` con un flujo de uso verificable.
- [x] T023 [US5] Alinear `README.md` con el propósito del consumer y su rol en la entrega.
- [x] T024 [US5] Alinear la documentación de ejemplo en `docs/` con la salida esperada del consumer.

## Fase 8: Pulido y Temas Transversales

**Propósito**: Cerrar coherencia transversal, trazabilidad y validación operativa.

- [x] T025 [P] Revisar consistencia terminológica entre `spec.md`, `plan.md`, `research.md`, `data-model.md` y `contracts/`.
- [x] T026 [P] Validar que `specs/004-consumer-service/quickstart.md` describa un flujo completo y verificable.
- [x] T027 [P] Confirmar que no se expongan secretos, tokens completos ni credenciales en `docs/` ni en ejemplos de despliegue.
