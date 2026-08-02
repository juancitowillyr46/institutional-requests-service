# Plan de Implementación: Servicio consumidor

**Branch**: `[004-consumer-service]` | **Date**: 2026-08-02 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/004-consumer-service/spec.md`

## Resumen

Implementar un servicio consumidor independiente que obtenga JWT desde el backend, consuma la API protegida de solicitudes y permita validar la integración operativa del stack completo.

## Contexto Técnico

**Lenguaje/Versión**: Python 3.12+

**Dependencias Principales**: Python standard library (`urllib`), Docker, Docker Compose, Pytest

**Almacenamiento**: No aplica para el consumer; usa la API y el backend como sistema externo

**Pruebas**: Validación operativa del flujo consumidor-backend

**Plataforma Objetivo**: Linux / desarrollo local contenedorizado

**Tipo de Proyecto**: web-service auxiliar

**Objetivos de Rendimiento**: Respuestas simples y claras ante éxito, timeout o error, con fallo inmediato y sin reintentos automáticos

**Restricciones**: consumer independiente, sin secretos en código, sin lógica de negocio duplicada, container-first, alineado con JWT y con los endpoints protegidos de EP-002, usando `urllib` con timeout corto y sin reintentos automáticos

**Escala/Alcance**: Un servicio auxiliar que valida la integración del stack local

## Verificación de Constitución

*PUERTA: Debe aprobarse antes de la investigación de la Fase 0. Revalidar después del diseño de la Fase 1.*

- Desarrollo guiado por spec: aprobado
- Entrega container-first: aprobado
- Arquitectura backend por capas: aprobado
- Seguridad por defecto: aprobado
- Integridad de base de datos primero: aprobado
- Observabilidad por diseño: aprobado
- Pruebas como puerta de entrega: aprobado
- Simplicidad sobre ceremonia: aprobado
- La documentación forma parte del producto: aprobado

## Estructura del Proyecto

### Documentación (esta feature)

```text
specs/004-consumer-service/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md
```

### Código Fuente (raíz del repositorio)

```text
consumer/
├── main.py
├── client.py
├── config.py
└── logging.py
```

**Decisión de Estructura**: Esta feature vive en un servicio separado que consume el backend existente y se entrega dentro de Docker Compose como componente independiente.

## Seguimiento de Complejidad

No hay violaciones de constitución que requieran justificación para esta feature.
