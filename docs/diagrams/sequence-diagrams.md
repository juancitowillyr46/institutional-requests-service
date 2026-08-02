# Sequence Diagrams

Este documento resume los flujos principales de la API con JWT.

---

## Issue Token

```mermaid
sequenceDiagram
    autonumber
    participant U as External System / Consumer
    participant API as FastAPI
    participant SEC as Auth Service

    U->>API: POST /api/v1/auth/token
    API->>SEC: Validate root credentials
    SEC-->>API: JWT issued
    API-->>U: 200 OK + access_token
```

---

## Create Request

```mermaid
sequenceDiagram
    autonumber
    participant U as External System / Consumer
    participant API as FastAPI
    participant SEC as JWT Validator
    participant SVC as Request Service
    participant REP as Repository
    participant DB as PostgreSQL

    U->>API: POST /api/v1/requests
    API->>SEC: Validate Bearer token
    SEC-->>API: Token valid
    API->>SVC: Build request command
    SVC->>REP: Create request
    REP->>DB: INSERT requests
    DB-->>REP: row inserted
    REP-->>SVC: created entity
    SVC-->>API: response DTO
    API-->>U: 201 Created
```

---

## Get Request By ID

```mermaid
sequenceDiagram
    autonumber
    participant U as External System / Consumer
    participant API as FastAPI
    participant SEC as JWT Validator
    participant SVC as Request Service
    participant REP as Repository
    participant DB as PostgreSQL

    U->>API: GET /api/v1/requests/{id}
    API->>SEC: Validate Bearer token
    SEC-->>API: Token valid
    API->>SVC: Fetch request by id
    SVC->>REP: Query request
    REP->>DB: SELECT by id
    DB-->>REP: result or empty
    REP-->>SVC: entity / none
    SVC-->>API: response DTO or not found
    API-->>U: 200 OK or 404 Not Found
```

---

## Update Status

```mermaid
sequenceDiagram
    autonumber
    participant U as External System / Consumer
    participant API as FastAPI
    participant SEC as JWT Validator
    participant SVC as Request Service
    participant REP as Repository
    participant DB as PostgreSQL

    U->>API: PATCH /api/v1/requests/{id}/status
    API->>SEC: Validate Bearer token
    SEC-->>API: Token valid
    API->>SVC: Update status command
    SVC->>REP: Load request
    REP->>DB: SELECT by id
    DB-->>REP: request found
    REP-->>SVC: entity
    SVC->>REP: Persist status update
    REP->>DB: UPDATE requests
    DB-->>REP: update OK
    REP-->>SVC: updated entity
    SVC-->>API: response DTO
    API-->>U: 200 OK
```

---

## Readiness Check

```mermaid
sequenceDiagram
    autonumber
    participant O as Operator
    participant API as FastAPI
    participant DB as PostgreSQL

    O->>API: GET /api/v1/health/ready
    API->>DB: Connection check
    DB-->>API: OK / error
    API-->>O: ready / not ready
```
