# Institutional Requests Service Constitution

## Core Principles

### I. Spec-First Development
Every feature must be specified before implementation. The canonical order is product context, backlog, `specs/`, plan, tasks, then code. Documentation may guide discovery, but the spec governs behavior.

### II. Container-First Delivery
The project must run from the start in containers. The primary execution path is `docker compose up --build`. The backend, consumer, and PostgreSQL each run in their own container and communicate over the internal Compose network.

### III. Layered Backend Architecture
The backend must preserve clear separation between API routes, application services, repositories, domain rules, schemas, database/session infrastructure, and cross-cutting concerns such as config, logging, and exceptions.

### IV. Security by Default
The API uses JWT stateless authentication for protected endpoints. Protected endpoints must validate token signature, expiration, and format. Role-based authorization may be added in a later amendment if the product needs it, but it is not required for the current baseline. Secrets, passwords, and token internals must never appear in code, logs, or examples.

### V. Database Integrity First
PostgreSQL is the source of truth for persistent integrity. Alembic handles schema evolution, controlled catalogs are seeded explicitly, uniqueness is enforced at the database level, and `IntegrityError` must map to a business-friendly conflict response.

### VI. Observable by Design
The service must remain easy to operate and debug. Structured logs, correlation IDs, health and readiness endpoints, and visible logs through Docker Compose are mandatory.

### VII. Testing as a Delivery Gate
Critical behavior must be covered by automated tests before a feature is considered complete. Minimum coverage includes valid creation, invalid payload rejection, duplicate handling, query by id, status update, health checks, and consumer retry behavior.

### VIII. Simplicity Over Ceremony
Prefer explicit rules over hidden magic. Avoid overengineering. Use the smallest abstraction that preserves clarity and defendability during review.

### IX. Documentation Is Part of the Product
The canonical documentation must describe product vision, domain, API contract, database model, security model, architecture, backlog, delivery path, AWS proposal, sequence diagrams, and audit checklist. If implementation changes a documented decision, the documentation must be updated.

### X. Canonical Documentation Language
Canonical documentation, specs, and operational notes should use Spanish as the default narrative language for project-specific content. English technical terms, identifiers, and code-related tokens may remain when they are canonical or improve precision.

## Additional Constraints

- The service is not multi-tenant.
- JWT payloads do not need tenant claims.
- The consumer is part of the delivery stack, not the business domain.
- Public endpoints should be minimal.
- All runtime configuration must come from environment variables.
- Passwords, secrets, and tokens must never appear in examples or logs.
- The project must remain runnable and reviewable in a clean local environment.

## Development Workflow

1. Align architecture and product context.
2. Derive the spec from the documented decision set.
3. Define plan and tasks.
4. Implement the smallest safe slice.
5. Add tests with the feature.
6. Verify container execution.
7. Update current-state and related docs.

When ambiguity appears, resolve it at the spec level before coding.

## Governance

This constitution is the highest local process authority for the project.

- All spec-driven work must comply with this constitution.
- Any exception must be explicitly documented.
- Major deviations require updating this file first.
- If a rule conflicts with a lower-level document, this constitution wins unless a later amendment changes it.

**Version**: 1.0.0 | **Ratified**: 2026-08-01 | **Last Amended**: 2026-08-01
