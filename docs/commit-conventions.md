# Commit Conventions

Este proyecto debe construir un historial de Git legible, auditable y facil de revisar durante la sustentacion.

La recomendacion es usar Conventional Commits con alcance corto y mensajes orientados a intencion.

---

## Format

```text
type(scope): short description
```

### Example

```text
feat(api): add request creation endpoint
```

---

## Allowed Types

- `feat` nueva funcionalidad.
- `fix` correccion de bug.
- `docs` cambios de documentacion.
- `test` pruebas automatizadas.
- `refactor` reordenamiento sin cambio funcional.
- `build` cambios de build o dependencias.
- `ci` cambios de integracion continua.
- `chore` tareas de mantenimiento.
- `perf` mejora de rendimiento.
- `security` cambios orientados a seguridad.

---

## Suggested Scopes

- `architecture`
- `contracts`
- `database`
- `docker`
- `api`
- `consumer`
- `security`
- `tests`
- `docs`
- `backlog`

---

## Writing Rules

- Usar verbo en imperativo.
- Mantener la descripcion corta, idealmente bajo 72 caracteres.
- Un commit debe representar una unica intencion clara.
- Evitar mezclar refactor, feature y docs en el mismo commit salvo que sea inevitable.
- El alcance debe ser real y especifico, no genérico.

---

## Recommended History Flow

1. `docs(backlog): add project backlog structure`
2. `docs(architecture): define layered architecture`
3. `docs(database): define request data model`
4. `docs(contracts): define api principles and reference`
5. `docs(domains): define request domain overview`
6. `docs(product): add product vision and scope`
7. `security(api): define jwt-based access model`
8. `build(docker): add compose and service images`
9. `feat(api): implement request endpoints`
10. `test(api): add request coverage`
11. `docs(readme): complete project guide`

---

## Examples by Situation

### New feature

```text
feat(api): create request status update endpoint
```

### Fix

```text
fix(database): handle duplicate external id conflict
```

### Documentation

```text
docs(readme): describe local execution flow
```

### Security

```text
security(api): enforce jwt authentication
```

---

## Review Standard

Antes de mergear, revisar:

- titulo claro,
- sin cambios mezclados innecesarios,
- sin archivos generados accidentalmente,
- sin secretos,
- sin diffs confusos.

