# Quickstart: Propuesta AWS y diagrama de arquitectura

## Prerrequisitos

- Tener el repositorio clonado.
- Contar con la documentación previa del proyecto disponible.
- Revisar la spec de EP-008 y el epic de backlog correspondiente.

## Validación rápida

1. Abrir [spec.md](/home/juan-rodas/projects/playertech/institutional-requests-service/specs/008-aws-proposal-and-architecture-diagram/spec.md).
2. Confirmar que la propuesta está limitada a dos páginas.
3. Confirmar que la entrada segura está definida como **ALB**.
4. Revisar que la propuesta distinga zona pública y zona privada.
5. Revisar que se describan secretos, logs y trazabilidad.
6. Abrir [diagrams/architecture.mmd](/home/juan-rodas/projects/playertech/institutional-requests-service/specs/008-aws-proposal-and-architecture-diagram/diagrams/architecture.mmd) y validar en el visor Mermaid que el flujo vaya de `Usuario / Revisor` a `ALB HTTPS` y desde ahí a los componentes privados.

## Criterios visibles de validación

- La propuesta no describe despliegue real.
- El texto es legible para revisión técnica rápida.
- El diagrama muestra el punto de entrada, los componentes públicos, los privados y la persistencia.
- La propuesta no contradice decisiones ya documentadas del proyecto.

## Resultado esperado

- El revisor técnico puede entender la estrategia cloud propuesta sin contexto adicional extenso.
- El diagrama sirve como referencia para una futura implementación en AWS.
