# API Contract

Esta épica materializa el contrato base en endpoints concretos.

## Base URL

```text
/api/v1
```

## Endpoints

### Create Request

```http
POST /api/v1/requests
```

### Get Request By ID

```http
GET /api/v1/requests/{id}
```

### List Requests

```http
GET /api/v1/requests
```

Supports:

- `status`
- `requestType`
- `priority`
- `page`
- `per_page`

### Update Request Status

```http
PATCH /api/v1/requests/{id}/status
```

## Contract Rules

- All business endpoints require JWT authorization.
- Validation failures use the standardized error contract.
- Duplicate `externalId` values return conflict.
- Not found requests return the expected not-found error.
- Status updates modify only the status and system-managed timestamps.

## Response Consistency

- Successful operations must return a stable and predictable JSON structure.
- Error responses must preserve the project-wide error format.
