# Modelo de Datos: API de solicitudes

## Solicitud institucional

Representa el recurso de negocio que esta API crea, consulta, lista y actualiza.

### Atributos

- `id`: identificador interno del recurso
- `externalId`: identificador externo único
- `requestType`: catálogo de tipo de solicitud
- `requesterName`: nombre del solicitante
- `requesterEmail`: correo válido del solicitante
- `description`: detalle del requerimiento
- `priority`: catálogo de prioridad
- `status`: catálogo de estado actual
- `createdAt`: fecha de creación
- `updatedAt`: fecha de actualización

### Reglas

- `externalId` debe ser único.
- `requestType`, `status` y `priority` deben pertenecer a catálogos cerrados.
- `status` inicia en `RECEIVED`.
- `createdAt` y `updatedAt` son gestionados por el sistema.
- `requesterEmail` debe ser válido.

## Filtros de consulta

Representan los criterios combinables para la consulta de solicitudes.

### Criterios

- `status`
- `requestType`
- `priority`
- paginación por página y tamaño de página

### Reglas

- Los filtros deben poder combinarse sin ambigüedad.
- La paginación debe ser estable y predecible.
- El orden de resultados debe ser consistente para evitar cambios aleatorios entre consultas.

## Contrato de Respuesta

Representa la forma esperada para las respuestas exitosas y los errores operativos.

### Respuestas Exitosas

- Creación de solicitud
- Consulta por ID
- Listado paginado
- Actualización de estado

### Reglas

- Las respuestas deben conservar consistencia de formato entre endpoints.
- Los errores deben reutilizar el contrato base definido en EP-001.
- Los mensajes no deben exponer detalles de persistencia ni stack interno.

