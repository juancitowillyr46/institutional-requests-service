# Investigación: Salud, logs y observabilidad

## Decisión 1: Health checks básicos y readiness separado

- **Decisión**: El backend expondrá health de vida y readiness separado.
- **Razón**: Permite distinguir proceso activo de dependencia disponible.

## Decisión 2: Logging estructurado sin herramientas pesadas

- **Decisión**: Se usarán logs estructurados simples, visibles por stdout y Docker Compose.
- **Razón**: Suficiente para la prueba técnica sin introducir complejidad innecesaria.

## Decisión 3: Correlation ID por request

- **Decisión**: Cada request relevante tendrá un identificador de trazabilidad.
- **Razón**: Facilita depuración y sustentación del flujo entre consumer y backend.

## Decisión 4: Observabilidad del consumer

- **Decisión**: El consumer también expondrá una señal operativa simple de estado.
- **Razón**: La integración completa debe ser observable en ambos extremos.

