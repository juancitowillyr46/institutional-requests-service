# Investigación: Servicio consumidor

## Decisión 1: El consumer actúa como cliente externo de integración

- **Decisión**: El consumer no implementa dominio propio; solo consume la API protegida del backend.
- **Razón**: La épica debe demostrar integración real sin duplicar lógica de negocio.

## Decisión 2: El consumer obtiene JWT desde el backend

- **Decisión**: El consumer solicitará un JWT al endpoint de autenticación del backend usando credenciales root por entorno.
- **Razón**: Permite validar el flujo completo de acceso protegido.

## Decisión 3: Los errores se reportan de forma clara y simple

- **Decisión**: El consumer mostrará fallos de autenticación, timeout y conectividad sin ocultar el motivo operativo.
- **Razón**: La revisión técnica necesita señales claras para diagnosticar el stack.

## Decisión 4: El consumer se entrega como servicio separado

- **Decisión**: El consumer correrá en su propio contenedor y en la misma red de Docker Compose.
- **Razón**: Asegura aislamiento, reproducibilidad y validación de integración.

## Decisión 5: La documentación operativa será parte de la entrega

- **Decisión**: Quickstart y README explicarán el propósito y el flujo de uso del consumer.
- **Razón**: La facilidad de revisión es parte del valor de la prueba técnica.
