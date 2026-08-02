# Research: Propuesta AWS y diagrama de arquitectura

## Decision 1: Punto de entrada

- **Decision**: Usar **ALB** como punto de entrada único de la propuesta.
- **Rationale**: Mantiene la entrada HTTPS centralizada, encaja con una arquitectura web/API clásica y evita complejidad adicional innecesaria para esta prueba técnica.
- **Alternatives considered**: API Gateway como entrada principal; combinación ALB + API Gateway.

## Decision 2: Segmentación de red

- **Decision**: Separar la arquitectura en una zona pública y una zona privada.
- **Rationale**: El punto de entrada y los componentes de borde deben estar expuestos de forma controlada; backend, consumer y base de datos deben permanecer privados.
- **Alternatives considered**: Todo público; red plana sin separación.

## Decision 3: Servicios AWS sugeridos

- **Decision**: Proponer una base con ALB, ECS Fargate, RDS PostgreSQL, Secrets Manager, CloudWatch Logs y redes/VPC con subredes públicas y privadas.
- **Rationale**: La combinación cubre entrada segura, ejecución de contenedores, persistencia, secretos y observabilidad sin sobrediseñar.
- **Alternatives considered**: EKS, EC2 autogestionado, API Gateway, almacenamiento externo de secretos.

## Decision 4: Secretos y configuración sensible

- **Decision**: Mantener secretos fuera de imágenes y del texto de la propuesta, y ubicarlos en un servicio de gestión de secretos.
- **Rationale**: La constitución exige seguridad por defecto y no exponer credenciales, tokens o valores internos en ejemplos.
- **Alternatives considered**: Variables de entorno planas en instancias; secretos embebidos en archivos de configuración.

## Decision 5: Observabilidad

- **Decision**: Incluir logs centralizados y trazabilidad básica como parte de la propuesta.
- **Rationale**: La revisión técnica debe poder entender cómo se observan fallos y cómo se depura el sistema futuro.
- **Alternatives considered**: Sin observabilidad explícita; logging local únicamente.

## Decision 6: Alcance del entregable

- **Decision**: Entregar solo una propuesta documental y un diagrama, no una implementación cloud.
- **Rationale**: La épica pide criterio arquitectónico y preparación para evolución futura, no despliegue real.
- **Alternatives considered**: Implementar infraestructura como código; configurar cuentas o entornos AWS.
