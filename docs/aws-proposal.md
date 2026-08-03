# Propuesta AWS

## Objetivo

Esta propuesta describe cómo evolucionar el servicio Institutional Requests Service hacia un entorno AWS seguro, observable y mantenible, sin convertir esta épica en una implementación real ni en una guía de despliegue paso a paso.

## Propuesta

El frontend se asume como un cliente existente o futuro dentro del ecosistema, no como un entregable de esta prueba. La propuesta describe como el backend se integra con ese frontend mediante un punto de entrada controlado, autenticacion JWT y politicas de red seguras.

La solución debe desplegarse con una entrada segura única mediante **ALB** sobre HTTPS. Desde ese punto de entrada, el tráfico se enruta hacia el backend y el servicio consumidor, ambos en una zona privada. La base de datos debe permanecer privada y separada de la exposición pública.

La arquitectura sugerida es simple y defendible:

- **ALB** como punto de entrada único.
- **ECS Fargate** para ejecutar backend y consumer en contenedores administrados.
- **RDS PostgreSQL** como base de datos privada.
- **Secrets Manager** para credenciales y secretos operativos.
- **CloudWatch Logs** para centralizar los logs.
- **VPC** con subredes públicas para el borde y subredes privadas para los componentes internos.

La superficie expuesta debe ser mínima: el ALB es el único componente público. Backend, consumer y base de datos permanecen privados, con secretos fuera de imágenes y repositorios.

La ruta pública se resuelve por DNS hacia un **WAF** delante del ALB cuando se requiera endurecer tráfico malicioso, rate limiting o reglas de bloqueo. El WAF no reemplaza al ALB: lo complementa como capa de protección.

## Entrada, seguridad y operación

La entrada pública usa un **listener HTTPS** con certificado administrado por AWS y reglas simples de enrutamiento: la API va al backend, los health checks validan los target groups y PostgreSQL nunca se expone. El consumer queda como servicio privado de apoyo.

Los **target groups** deben separarse por servicio para aislar backend y consumer, y cada uno debe tener health checks propios antes de recibir trafico productivo.

La autenticación del frontend y entre servicios sigue el modelo JWT ya definido. El frontend consume la API a través del punto de entrada controlado y recibe/usa el token emitido por el backend. Entre servicios, el acceso se mantiene en red privada y con credenciales administradas. La entrada pública debe incluir **CORS** restringido y **rate limiting** en el borde.

Reglas de acceso:

- el frontend solo llega al ALB;
- el ALB solo enruta a servicios backend permitidos;
- backend y consumer se comunican internamente sin exposición pública;
- PostgreSQL acepta tráfico solo desde backend y solo en red privada;
- secretos nunca viajan en imágenes Docker ni en variables públicas del repositorio.

La observabilidad debe centralizarse con **CloudWatch Logs** y métricas mínimas para latencia, 4xx/5xx, health checks y disponibilidad de base. La propuesta también debe dejar claro el uso de un registry administrado para imágenes, despliegue por versión y reversión, sin diseñar un pipeline completo.

La estrategia de escalabilidad y despliegue puede resolverse con servicios versionados en ECS, aumento/disminucion de tareas segun demanda y despliegues blue/green o rolling update para habilitar reversión controlada.

Servicios y función:

- **ALB**: entrada HTTPS, balanceo y punto de control público.
- **WAF**: protección adicional frente a tráfico malicioso y reglas básicas de borde.
- **ECS Fargate**: ejecución administrada de backend y consumer.
- **RDS PostgreSQL**: persistencia privada administrada.
- **Secrets Manager**: secretos, credenciales y configuración sensible.
- **CloudWatch Logs/Metrics**: logs centralizados, alertas y trazabilidad.
- **ECR o registry administrado**: almacenamiento y versionado de imágenes.

La propuesta también debe dejar claro que los servicios backend pueden incorporar nuevos consumidores o backends sin exponer directamente la base de datos, manteniendo el principio de mínimo privilegio.

## Diagrama

```mermaid
flowchart LR
  U[Usuario / Revisor] --> F[Frontend existente]
  F -->|HTTPS + Token| H[ALB HTTPS]
  H --> B[Backend API]
  H --> C[Consumer]
  B --> S[(Secrets Manager)]
  C --> S
  B --> L[CloudWatch Logs]
  C --> L
  B --> R[(RDS PostgreSQL privado)]
  C --> R

  subgraph Publica[Zona pública]
    F
    H
  end

  subgraph Privada[Zona privada]
    B
    C
    R
    S
    L
  end
```

## Cierre

La propuesta es deliberadamente breve. El objetivo es demostrar criterio arquitectónico: entrada segura, segmentación de red, secretos protegidos, observabilidad, persistencia administrada y un camino razonable para despliegue y reversión futura.
