# EP-008 Documentacion AWS

## Objetivo

Explicar una propuesta de despliegue en AWS y acompañarla con un flujograma de arquitectura.

## Problema que Resuelve

La prueba solicita una vision de como llevar la solucion a un entorno cloud real, con redes privadas, seguridad y trazabilidad.

## Valor de Negocio

Demuestra criterio de arquitectura y preparacion para evolucion futura.

## Actores

Revisor tecnico
Arquitecto de solucion

## Dominios Involucrados

Cloud Architecture
Security
Observability

## Reglas de Negocio Relacionadas

- La propuesta debe caber en maximo dos paginas.
- Debe incluir servicios AWS, redes, secretos, logs, escalabilidad y entrada segura.
- Debe incluir un flujograma de arquitectura.

## Flujo de Negocio

1. Se seleccionan servicios AWS.
2. Se define entrada por HTTPS.
3. Se segmentan componentes publicos y privados.
4. Se define seguridad, secretos y trazabilidad.
5. Se documenta el diagrama final.

## Historias Candidatas

- Redactar documento AWS de maximo dos paginas.
- Dibujar flujograma de arquitectura.
- Explicar redes, balanceo, secretos y observabilidad.

## Base Tecnica de Referencia

- AWS ECS o EKS.
- RDS PostgreSQL privado.
- ALB o API Gateway segun decision.

## Metricas de Exito

- Propuesta coherente y sustentable.
- Diagrama alineado con la implementacion futura.

## Fuera de Alcance

- Despliegue real en AWS.

## Preguntas Abiertas

- ¿Se usara ALB, API Gateway o ambos como punto de entrada?

## MVP

Si.

## Estado

Pendiente.

