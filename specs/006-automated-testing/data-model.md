# Data Model: Pruebas automatizadas

## Test Scope Entities

### 1. Caso de prueba
- Purpose: Representa una validación concreta del sistema.
- Key attributes:
  - `name`
  - `scope`
  - `preconditions`
  - `expected_result`
- Validation rules:
  - Debe ser ejecutable sin intervención manual.
  - Debe tener un resultado verificable.

### 2. Suite de pruebas
- Purpose: Agrupa pruebas unitarias, de integración y end-to-end.
- Key attributes:
  - `name`
  - `category`
  - `execution_target`
  - `coverage_goal`
- Validation rules:
  - Debe cubrir flujos críticos antes que escenarios accesorios.
  - Debe ser reproducible en local y contenedor.

### 3. Flujo end-to-end
- Purpose: Conecta backend, seguridad, persistencia y consumer.
- Key attributes:
  - `backend_request`
  - `jwt_auth`
  - `database_interaction`
  - `consumer_result`
- Validation rules:
  - Debe terminar en un resultado observable claro.
  - Debe fallar de forma explícita si una dependencia crítica no responde.
