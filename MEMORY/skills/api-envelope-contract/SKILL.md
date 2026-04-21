---
name: api-envelope-contract
description: Enforce that client-side Zod schemas for the shared Bazarify API response envelope (`{ data: { message, payload }, metaData: { error, errorCode, executionTime } }`) reflect the widest runtime shape the backend can emit — including every branch of the global exception handler at `bazzarify-docker/src/backend/bootstrap/app.php` and every exception-handler path of the `MetaDataDTO` in `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php`. Use whenever adding, widening, narrowing, or debugging a Zod schema that parses a response from the Bazarify backend, especially when a schema-validation failure surfaces at `metaData.*` or `data.payload`. Applies to every Bazarify TypeScript sibling (`bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling that consumes the envelope).
---

# API Envelope Contract

The Bazarify backend emits every response — success or failure — through a shared envelope:

```
{ data: { message, payload }, metaData: { error, errorCode, executionTime } }
```

Every client-side Zod schema that parses this envelope inherits a contract that spans more than the happy path: the same envelope carries Laravel validation errors, authentication/authorization errors, business-rule errors, and raw exception messages, each with different `metaData.error` shapes. A schema that only covers the happy path is a correctness defect — at runtime it will fail on the first exception-handler response, hide the real error, and surface instead as a schema-validation failure the user cannot recover from.

## Scope

- `bazzarify-vendor` — Next.js vendor portal.
- `bazzarify-consumer` — Next.js storefront.
- `bazzarify-app` / `bazzarify-new-app` — React Native / Expo mobile apps.
- Any future Bazarify TypeScript sibling that parses the shared envelope.

The backend emitter lives in `bazzarify-docker/src/backend/`; this skill is a client-side invariant paired with that emitter. When the backend DTO widens, the client schemas widen in the same PR; when it narrows, the same applies.

## Authoritative Runtime Shape

### `metaData.error`

Sourced from `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` (`public string|array|null $error = ''`) and the global exception handler in `bazzarify-docker/src/backend/bootstrap/app.php`. Runtime branches, non-exhaustive:

| Source | Shape | Example |
| --- | --- | --- |
| Success (DTO default) | `string` (empty) | `""` |
| `ValidationException` → `$e->errors()` | `Record<string, string[]>` | `{ "store_uuid": ["A store_uuid query parameter is required..."] }` |
| `AuthenticationException` | `string` | `"Unauthorized"` |
| `AuthorizationException` | `string` | `"Forbidden"` |
| `QueryException` | `string` | `"Query Exception"` |
| `HttpException` | `string` | exception message |
| Default exception handler | `string` | exception message |
| Business-rule envelope (e.g. `assertNoActiveImportForStore`) | `Record<string, unknown>` (heterogeneous values) | `{ "store_uuid": ["msg"], "active_import": { "uuid": "...", "status": "..." } }` |
| Absent / not set | `null` | — |

Minimum-correct Zod union covering every branch:

```ts
error: z
  .union([z.string(), z.record(z.string(), z.unknown())])
  .nullable(),
```

Tightening the value side to `z.string()` is a defect — it rejects both validation-error arrays and heterogeneous business-rule records. If a specific endpoint has a narrower contract, wrap it in a per-endpoint schema but keep the shared `MetaDataSchema` at the widest shape.

### `metaData.errorCode`

`int|string` per the DTO (`errorCode: int|string`, default `self::SUCCESS_CODE` = `20000`). Client schemas typically accept `z.number().nullable()`; if a string code is observed, widen to `z.union([z.number(), z.string()]).nullable()` and log the observation in the commit body.

### `data.payload`

`payloadItem.nullable()` in `ApiResponseSchema`. The shared envelope always sends `payload: null` on exception-handler responses. Never author an envelope parser that assumes `payload` is non-null before inspecting `metaData.error`.

## Pre-Merge Checklist (run before shipping any envelope Zod schema)

1. **DTO cross-check.** Open `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` and confirm every PHP type in the property signature has a matching Zod branch. `string|array|null` requires `z.string()`, a record / array branch, AND `.nullable()`.
2. **Exception-handler cross-check.** Open `bazzarify-docker/src/backend/bootstrap/app.php` (or the equivalent exception-rendering surface) and enumerate every `match` arm. Each arm's `error` value must be accepted by the schema. Record unhandled arms in the schema comment.
3. **Middleware / edge-layer bypass audit.** List every middleware attached to the route (`php artisan route:list --path=<route>`) and open each one's `handle` method. Any `return new JsonResponse(...)`, `return response()->json(...)`, or direct `Response` construction that does NOT build the body from `ResponseDTO` is an envelope bypass and a bug. The middleware must either `throw` a typed exception (so `bootstrap/app.php` wraps it) or explicitly build a `ResponseDTO`. Symptom that points here: client schema failure reports `expected object, received undefined` at BOTH `data` AND `metaData` simultaneously.
4. **Real-response sample.** Before widening, fetch a real response (curl / `docker compose exec frankenphp artisan tinker`) for the failing endpoint and dump `metaData.error`. Paste it into the commit body. Never widen a schema blind.
5. **Downstream consumer audit.** `rg "\\.metaData\\.error"` across the sibling repo to enumerate every place the field is consumed; confirm the widened type is still structurally compatible. Widening `string` → `string | Record<string, unknown>` is safe only if every consumer handles both; audit for `toast.error(metaData.error)` style calls that would render `[object Object]` on the record branch and wrap them in a stringifier.
6. **Log / throw discipline.** Never log the same schema-validation event twice. If the schema fails, `throw new Error(\`\${label} [\${marker}] \${z.prettifyError(parsed.error)}\`)` and let the single outer `catch` log it. Inline `console.error` *plus* outer-catch `console.error` produces the "populated log + `{}` log" pattern that masks which record is authoritative.

All six checks pass = the schema may ship. Any check fails = fix in the same PR.

## Known Canonical Mapping (extend on first encounter)

- `MetaDataSchema.error`: `z.union([z.string(), z.record(z.string(), z.unknown())]).nullable()`.
- `ApiResponseSchema(payload).data.payload`: `payload.nullable()`.
- Envelope narrowing in handlers: `if (parsed.data.metaData.error || parsed.data.data.payload === null)` — the string-coerced truthiness covers empty string (success), record (truthy), null (falsy → payload check catches it).

## Antipatterns

- **Happy-path schema.** `z.record(z.string(), z.string())` for `metaData.error` when Laravel's `ValidationException` emits `Record<string, string[]>`.
- **Missing null branch.** Omitting `.nullable()` when the DTO default is the stringified empty string but the Spatie serializer can emit `null` for some paths.
- **Duplicate logging.** `console.error(marker, prettifyError(...))` at the inline branch AND `console.error(marker, errorObject)` at the outer catch. One record will always be the source of truth; the other is noise that can render as `{}`.
- **Narrow-then-cast.** `metaData.error as string` to satisfy a `toast.error` call site, silently crashing or rendering `[object Object]` on the array branch.
- **Blind widening.** Widening a schema without sampling the real backend response, producing a type that is wider than needed and hides actual shape regressions.
- **Edge-layer envelope bypass.** Middleware / guards / rate limiters returning `new JsonResponse(['message' => '...'], 400)` directly. The body has no `data` / `metaData` and the schema cannot parse it. Client screens blow up with `Invalid input: expected object, received undefined → at data` and `→ at metaData`. Fix in the middleware (throw a typed exception so `bootstrap/app.php` wraps it), not in the client schema.
- **Client/server identifier format drift.** Client generates an identifier (idempotency key, correlation ID, pre-allocated UUID) using a generator whose output format diverges from the server's validator under some runtime condition (e.g. `crypto.randomUUID` fallback on non-secure contexts). Surfaces as a 4xx from the middleware with a non-envelope body. Fix the generator to always emit valid output, or omit the header when generation fails.

## Related Brain References

- `MEMORY/invariants.md#api-envelope-schema-contract-2026-04-20` — the binding invariant.
- `MEMORY/invariants.md#diagnostic-log-serialization-2026-04-20` — the sibling invariant that governs how schema-validation failures get logged.
- `MEMORY/invariants.md#edge-layer-envelope-parity-2026-04-20` — extends the envelope contract to middleware / guards / rate limiters so they cannot bypass the handler.
- `MEMORY/invariants.md#clientserver-identifier-format-parity-2026-04-20` — client-generated identifiers (idempotency keys, correlation IDs) must match the server's validator in every runtime context.
- `MEMORY/skills/deprecation-migration/SKILL.md` — parallel enforcement model for deprecated symbols whose output also collapses to `{}`.
- `MEMORY/skills/residue-cleanup/SKILL.md` — the pre-close checklist that catches orphaned schemas left behind after a widening refactor.
- `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` — backend source of truth for the envelope shape.
- `bazzarify-docker/src/backend/bootstrap/app.php` — backend global exception handler that produces the non-happy-path `metaData.error` shapes.

## Commit-Time Reminder

If you widened or authored an envelope schema without the real-response sample and the DTO cross-check recorded, the task is not closed.
