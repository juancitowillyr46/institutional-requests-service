# Quickstart: Pruebas automatizadas

## Propósito

Validar los flujos críticos del backend, la autenticación, la persistencia, el consumer y la ejecución reproducible del stack.

## Prerrequisitos

- Python y dependencias de prueba instaladas
- Docker y Docker Compose disponibles
- PostgreSQL accesible cuando se ejecute integración completa

## Validaciones mínimas

```bash
uv run --extra dev pytest -q
uv run --extra dev pytest tests/contract -q
uv run --extra dev pytest tests/integration -q
docker compose up --build
```

## Resultado esperado

- `uv run --extra dev pytest -q` completa la suite sin fallos.
- `uv run --extra dev pytest tests/contract -q` valida los contratos críticos.
- `uv run --extra dev pytest tests/integration -q` valida los flujos críticos end-to-end.
- `docker compose up --build` levanta el stack y permite revisar la integración completa.

## Ejemplos

### Suite local

```bash
pytest
```

### Validación de integración

```bash
pytest tests/integration
```

### Validación contenedorizada

```bash
docker compose up --build
```
