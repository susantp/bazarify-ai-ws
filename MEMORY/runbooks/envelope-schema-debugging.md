# Envelope Schema Debugging

Triage for client-side Zod schema failures against the shared Bazarify API envelope.

Related invariants: `MEMORY/invariants.md` -> `API Contract Parity`, `Edge-Layer Envelope Parity`.
Related skill: `MEMORY/skills/api-envelope-contract/SKILL.md`.

## Runtime Shape Authority

Backend source of truth:
(All paths below root at the `backend` sibling — see `GOVERNANCE.md` -> `Sibling Repository Layout`; absolute root: `/Users/apache/techbizz/bazzarify-docker/src/backend`.)
- `backend/app/DTOs/MetaDataDTO.php` — `$error` signature is `string|array|null`.
- `backend/app/DTOs/ResponseDTO.php` — `data + metaData` envelope.
- `backend/bootstrap/app.php` — global exception handler; every branch produces envelope output.

Emitted error shapes at runtime include:
- `ValidationException` -> `metaData.error = Record<string, string[]>`.
- `AuthenticationException` / `AuthorizationException` / `QueryException` / `HttpException` -> `metaData.error = string`.
- Business-rule errors emitting heterogeneous maps (example: `{ field_name: string[], active_import: { uuid, status } }`).
- DTO default -> `string | array | null`.

Client schemas must accept every branch. Happy-path-only schemas are a correctness defect.

## PHP -> Zod Mapping

PHP `array` is a dual-shape type. `$x = []` JSON-encodes as `[]` (empty list); `$x = ['k' => 'v']` encodes as `{"k":"v"}` (object). Any backend field that can be empty will flip between the two unless the server normalizes it.

| PHP construction | Zod shape |
|---|---|
| `$arr[] = 'x'` (list push) | `z.array(z.string())` |
| `$arr[$k] = 'x'` (keyed assign) | `z.record(z.string(), z.string())` |
| `$arr[$k][] = 'x'` (keyed push) | `z.record(z.string(), z.array(z.string()))`; empty is `[]` -> pair with `z.union([z.array(z.string()), z.record(...)])` when empty rows are possible |
| `$model->enumColumn?->value` | `z.string().nullable()` |
| `$model->relationLoaded(...) ? [...] : null` | `z.object(...).nullable()` |

## Pre-Merge Checklist

1. Widen envelope schemas (`MetaDataSchema.error`, any payload leaf) to the widest branch the backend can emit, derived from the PHP construction site — not from field name, PHP type hint, or Eloquent cast.
2. Cross-check every leaf inside `data.payload` against the serializer's `$var = ...` construction site.
3. Audit middleware / guards / filters / rate limiters for direct `JsonResponse(...)` returns; replace with typed exception throws so `bootstrap/app.php` wraps them. See `Edge-Layer Envelope Parity`.
4. Comment the widened schema field with the backend source (`file + method or class + property`) that produced the shape so the next agent cannot tighten it back "for stricter typing".
5. Never re-log the same schema-validation event twice. Embed `z.prettifyError(parsed.error)` in the thrown `Error.message` and let a single outer catch surface it.
6. On any envelope failure whose root cause is elsewhere, reload Octane workers before concluding — see `MEMORY/runbooks/octane-reload.md`.

## Diagnostic Signatures

- `Invalid input at metaData.error` — usually client `MetaDataSchema.error` union is too narrow for the current backend emission.
- `expected object, received undefined at data` AND `at metaData` simultaneously — edge-layer bypass (middleware returned bare JSON, 404 HTML fallback, proxy page, empty body). Inspect the middleware stack, not the controller.
- Leaf type mismatch (`expected record received array`) — PHP `array` dual-shape bit. Union the schema or server-normalize.
- Failure at a leaf that exists in current backend source but missing at runtime — worker staleness (`MEMORY/runbooks/octane-reload.md`), not contract drift. Do not mask by making the field `.optional()`.
