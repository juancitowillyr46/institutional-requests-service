# Quickstart: Contenerización y entrega

## Objetivo

Levantar la solución completa en local con Docker Compose, validando backend, consumer y PostgreSQL con un solo comando.

## Requisitos Previos

- Docker instalado
- Docker Compose disponible
- El repositorio clonado localmente

## Variables de entorno

Usa `.env.example` como referencia y completa un archivo `.env` local con los valores necesarios.

Variables esperadas para la entrega local:

- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_PORT`
- `API_PORT`
- `CONSUMER_PORT`
- `DATABASE_URL`
- `JWT_SECRET`
- `JWT_ALGORITHM`
- `JWT_ISSUER`
- `JWT_AUDIENCE`
- `JWT_EXP_MINUTES`
- `ROOT_USERNAME`
- `ROOT_PASSWORD`

## Flujo de arranque

1. Copiar o adaptar `.env.example` a `.env`.
2. Confirmar que PostgreSQL, backend y consumer tengan puertos mínimos y explícitos.
3. Ejecutar:

```bash
docker compose up --build
```

## Nombres esperados de servicios

La solución debe exponer, como mínimo, estos servicios en Compose:

- `db`
- `api`
- `consumer`

## Puertos esperados

- API: `8000`
- PostgreSQL: `5432`
- Consumer: puerto interno/documentado según la imagen del servicio, solo si aplica exposición local

## Comportamiento esperado de arranque

- PostgreSQL debe declararse saludable antes de que backend y consumer continúen su arranque normal.
- Si PostgreSQL tarda en iniciar, backend y consumer deben esperar hasta que la base esté saludable.
- Si una variable obligatoria falta, la solución debe fallar de forma visible y documentada.

## Verificación rápida

### 1. Ver contenedores

```bash
docker compose ps
```

Debes observar los tres servicios principales levantados.

### 2. Ver logs

```bash
docker compose logs -f
```

Debes ver el arranque del stack y la disponibilidad del backend una vez PostgreSQL esté listo.

### 3. Validar API

```bash
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/api/v1/health/ready
```

La API debe responder con sus endpoints de salud una vez el stack esté operativo.

## Validación de entrega

- El stack se levanta con un solo comando.
- Backend, consumer y PostgreSQL quedan separados.
- PostgreSQL conserva datos entre reinicios gracias al volumen persistente.
- No se exponen secretos ni credenciales reales en la documentación.
