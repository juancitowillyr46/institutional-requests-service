# EP-007 Contenerizacion y entrega

## Objetivo

Empaquetar backend, consumer y PostgreSQL para ejecucion completa mediante Docker Compose.

## Problema que Resuelve

La prueba exige una entrega facilmente ejecutable por cualquier revisor sin configuraciones manuales complejas.

Para evitar que la contenerizacion quede como tarea final, esta epica debe considerarse parte del arranque del proyecto.

## Valor de Negocio

Reduce friccion de despliegue y facilita validacion inmediata.

## Actores

Revisor tecnico
Equipo de desarrollo

## Dominios Involucrados

DevOps
Delivery

## Reglas de Negocio Relacionadas

- Debe existir `docker compose up --build`.
- Deben existir Dockerfiles separados para backend y consumer.
- Debe existir `.env.example`.
- Deben existir health checks y control de orden de inicio.

## Flujo de Negocio

1. Se construyen imagenes.
2. Se levantan contenedores.
3. La base inicializa.
4. La API espera readiness.
5. El consumidor ejecuta sus flujos.

## Historias Candidatas

- Crear Dockerfile del backend.
- Crear Dockerfile del consumer.
- Crear `docker-compose.yml`.
- Definir variables de entorno.
- Definir ejemplos de consumo y README de ejecucion.

## Base Tecnica de Referencia

- Docker.
- Docker Compose.
- Volumen para PostgreSQL.
- Imagen del backend.
- Imagen del consumer.
- Red interna entre servicios.

## Decision de Arranque

La solucion debe iniciarse desde el principio bajo contenedores.

El desarrollo local, las pruebas y la demo tecnica deben partir de la misma base ejecutable:

```bash
docker compose up --build
```

## Metricas de Exito

- Toda la solucion corre con un solo comando.
- El revisor puede repetir la ejecucion facilmente.

## Fuera de Alcance

- Kubernetes.
- Infraestructura como codigo.

## Preguntas Abiertas

- ¿Se incluye un script de inicializacion adicional ademas de migraciones?

## MVP

Si.

## Estado

Pendiente.
