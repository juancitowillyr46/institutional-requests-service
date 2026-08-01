# Investigación: Fundamentos y especificación del servicio de solicitudes

## Decisión 1: El alcance fundacional se mantiene por debajo de la implementación de endpoints

- **Decisión**: EP-001 define solo el dominio base y el contrato base. No define el comportamiento concreto de los endpoints de request/response.
- **Razón**: Esto evita solapamiento con EP-002 y mantiene la primera spec estable como fundación canónica.
- **Alternativas consideradas**: Incluir todo el comportamiento de endpoints en EP-001, pero eso duplicaría el trabajo posterior de API y difuminaría los límites entre épicas.

## Decisión 2: El servicio permanece container-first

- **Decisión**: El servicio debe diseñarse alrededor de Docker Compose desde el inicio.
- **Razón**: La evaluación exige que la solución final corra con `docker compose up --build`, así que la fundación debe alinearse con ese modelo de entrega.
- **Alternativas consideradas**: Empezar con ejecución local nativa, pero eso generaría desviación innecesaria entre desarrollo y entrega.

## Decisión 3: JWT es una restricción de seguridad, no una feature de esta épica

- **Decisión**: EP-001 referencia JWT como restricción del proyecto, pero no define un flujo de login o emisión de tokens.
- **Razón**: La mecánica de autenticación pertenece a la implementación y a la API posterior, mientras que esta épica solo necesita respetar la postura de seguridad aprobada.
- **Alternativas consideradas**: Agregar una spec de autenticación aquí, pero eso movería el alcance lejos del contrato fundacional.

## Decisión 4: PostgreSQL impone unicidad y reglas de persistencia

- **Decisión**: La identidad única y la integridad de catálogos se impondrán mediante restricciones de PostgreSQL y migraciones versionadas en épicas posteriores.
- **Razón**: La evaluación valora el manejo correcto de duplicados e integridad de persistencia; esto se garantiza mejor en la base de datos.
- **Alternativas consideradas**: Dedupe solo a nivel de aplicación, pero eso no es seguro bajo concurrencia.

## Decisión 5: La documentación permanece como fuente canónica de verdad

- **Decisión**: La documentación existente en `docs/` y el nuevo directorio `specs/` forman juntos la línea base de decisiones.
- **Razón**: Esto reduce ambigüedad y da al desarrollo un solo lugar para consultar decisiones de producto, dominio, seguridad y arquitectura.
- **Alternativas consideradas**: Confiar solo en el backlog, pero el backlog no es lo mismo que una spec canónica.
