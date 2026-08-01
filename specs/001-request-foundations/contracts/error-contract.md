# Contrato de Error

Esta feature define la forma de error fundacional esperada en todo el servicio.

## Forma Estándar del Error

```json
{
  "type": "https://api.institutional-requests/errors/validation",
  "title": "Validation Error",
  "status": 422,
  "detail": "Invalid request payload",
  "instance": "/api/v1/requests"
}
```

## Categorías Base de Error

- **Error de validación**
  - Se usa cuando los datos de entrada violan campos requeridos, pertenencia a catálogos o formato de correo.
- **Error de conflicto**
  - Se usa cuando se duplica un identificador de negocio único.
- **Error de no encontrado**
  - Se usa cuando un recurso solicitado no existe.
- **Error de no autorizado**
  - Se usa cuando falta JWT o es inválido.
- **Error de prohibido**
  - Se usa cuando el token es válido pero no está autorizado para la acción.
- **Error de servidor**
  - Se usa cuando ocurre una falla inesperada.

## Reglas del Contrato

- No incluir detalles del proveedor de base de datos en mensajes públicos.
- Mantener mensajes estables y comprensibles por humanos.
- Preservar una estructura predecible para pruebas automatizadas y revisión.
