---
name: api-envelope-contract
description: Enforce that client-side Zod schemas for the shared Bazarify API response envelope (`{ data: { message, payload }, metaData: { error, errorCode, executionTime } }`) AND every leaf field inside `data.payload` reflect the widest runtime shape the `backend` sibling can emit — including every branch of the global exception handler at `backend/bootstrap/app.php`, every `MetaDataDTO` path, and every backend serializer that feeds `payload`. Use whenever adding, widening, narrowing, or debugging a Zod schema that parses a response from the `backend` sibling, especially when a schema-validation failure surfaces at `metaData.*`, `data.payload`, or any nested payload leaf (e.g. `data.payload.rows[N].suggestions`). Applies to every Bazarify TypeScript sibling (`bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, and any future sibling that consumes the envelope). The `backend` sibling itself is the emitter; its repository layout is canonically defined in `CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout`.
---

# API Contract Parity — Envelope + Payload

The Bazarify backend emits every response — success or failure — through a shared envelope:

```
{ data: { message, payload }, metaData: { error, errorCode, executionTime } }
```

Client-side Zod schemas that parse this response inherit a two-layer contract:

1. **Envelope layer** (`data.message`, `data.payload`, `metaData.*`) — bound to `ResponseDTO` + `MetaDataDTO` + the global exception handler in `bootstrap/app.php`. Multi-branch; a happy-path-only schema is a correctness defect.
2. **Payload layer** (every leaf inside `data.payload`) — bound to the controller method's serializer output (`serializeImport`, `serializeRow`, `serializeStore`, ...). A Zod field whose shape is inferred from the field name, the PHP type hint, or the DB cast — rather than from the actual `$value = ...` construction site — is a correctness defect.

Both layers must be honoured in every PR. A runtime failure at either layer is a schema defect first; the backend is guilty only after the construction site has been cross-checked.

## Scope

- `bazzarify-vendor` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x vendor portal.
- `bazzarify-consumer` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x storefront.
- `bazzarify-app` — Expo SDK 54.x / React Native 0.81.x / React 19.x / TypeScript 5.9.x / Zod 4.x mobile app.
- Any future Bazarify TypeScript sibling that parses the shared envelope.

The emitter is the `backend` sibling (`/Users/apache/techbizz/bazzarify-docker/src/backend`, remote `susantp/ecommerce.git` — see `CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout`); this skill is a client-side invariant paired with that emitter. When the `backend` DTO widens, the client schemas widen in the same PR; when it narrows, the same applies.

## Authoritative Runtime Shape

### `metaData.error`

Sourced from `backend/app/DTOs/MetaDataDTO.php` (`public string|array|null $error = ''`) and the global exception handler in `backend/bootstrap/app.php` (paths rooted at the `backend` sibling). Runtime branches, non-exhaustive:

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

### `data.payload` leaves (per-endpoint)

Every leaf inside the payload maps 1:1 to the backend serializer's runtime output. Derive the Zod shape from the PHP construction site (`$arr[] = 'x'`, `$arr[$k] = ...`, `$model->col?->value`, etc.), not from the field name or the Eloquent cast declaration.

**PHP `array` is dual-shape.** The same PHP type encodes as a JSON list or a JSON object depending on whether keys are sequential integers. An empty PHP array always encodes as `[]`. A field that collects key-scoped values (`Record<string, T>`) but can also be empty will flip between `{}` and `[]` on the wire unless the server normalizes it.

Canonical PHP → Zod mapping table:

| PHP construction site | JSON wire shape | Zod shape |
| --- | --- | --- |
| `$arr[] = 'x'` (list push) | `["x"]` or `[]` | `z.array(z.string())` |
| `$arr[$key] = 'x'` (keyed assign) | `{"k":"x"}` or `[]` when empty | `z.union([z.array(z.string()), z.record(z.string(), z.string())])` |
| `$arr[$key][] = 'x'` (keyed push, accumulator) | `{"k":["x"]}` or `[]` when empty | `z.union([z.array(z.string()), z.record(z.string(), z.array(z.string()))])` |
| `$model->enumColumn?->value` (nullsafe enum) | `"value"` or `null` | `z.string().nullable()` |
| `$model->relationLoaded('x') && $model->x ? [...] : null` | `{...}` or `null` | `z.object({...}).nullable()` |
| `optional($carbon)?->toIso8601String()` | ISO string or `null` | `z.string().nullable()` |
| `(int) $model->getAttribute('col')` | `number` | `z.number().int()` |
| DB JSON column with `array` cast, stored empty map | Round-trips as `[]` | Treat as dual-shape (row above) |

When in doubt: dump a real response, walk each leaf, trace it to the PHP line that wrote it, apply the table.

## Pre-Merge Checklist (run before shipping any envelope Zod schema)

1. **DTO cross-check.** Open `backend/app/DTOs/MetaDataDTO.php` (in the `backend` sibling) and confirm every PHP type in the property signature has a matching Zod branch. `string|array|null` requires `z.string()`, a record / array branch, AND `.nullable()`.
2. **Exception-handler cross-check.** Open `backend/bootstrap/app.php` (in the `backend` sibling, or the equivalent exception-rendering surface) and enumerate every `match` arm. Each arm's `error` value must be accepted by the schema. Record unhandled arms in the schema comment.
3. **Middleware / edge-layer bypass audit.** List every middleware attached to the route (`php artisan route:list --path=<route>`) and open each one's `handle` method. Any `return new JsonResponse(...)`, `return response()->json(...)`, or direct `Response` construction that does NOT build the body from `ResponseDTO` is an envelope bypass and a bug. The middleware must either `throw` a typed exception (so `bootstrap/app.php` wraps it) or explicitly build a `ResponseDTO`. Symptom that points here: client schema failure reports `expected object, received undefined` at BOTH `data` AND `metaData` simultaneously.
4. **Real-response sample.** Before widening, fetch a real response (curl / `docker compose exec frankenphp artisan tinker`) for the failing endpoint and dump `metaData.error`. Paste it into the commit body. Never widen a schema blind.
5. **Downstream consumer audit.** `rg "\\.metaData\\.error"` across the sibling repo to enumerate every place the field is consumed; confirm the widened type is still structurally compatible. Widening `string` → `string | Record<string, unknown>` is safe only if every consumer handles both; audit for `toast.error(metaData.error)` style calls that would render `[object Object]` on the record branch and wrap them in a stringifier.
6. **Log / throw discipline.** Never log the same schema-validation event twice. If the schema fails, `throw new Error(\`\${label} [\${marker}] \${z.prettifyError(parsed.error)}\`)` and let the single outer `catch` log it. Inline `console.error` *plus* outer-catch `console.error` produces the "populated log + `{}` log" pattern that masks which record is authoritative.
7. **Payload leaf-field audit.** Open the controller method that produces the response and find its serializer (`serializeX`, `resolveX`, `buildX`, or inline array literal). For every field in the serializer: (a) trace the value to its PHP construction site, (b) map it through the PHP → Zod table above, (c) cross-check against the Zod schema field of the same name. Flag every mismatch, including wide-but-wrong (`z.record(z.string(), z.unknown())` when the backend emits `string[]`). Annotate each Zod field with a one-line comment citing the backend source (`// Backend: ProductImportPreflightValidator::addError → Record<string, string[]> or [] when empty`) so the next agent cannot re-tighten blindly.
8. **Persistent-worker reload.** If any backend file was touched in this PR (controller, serializer, DTO, middleware, route, model), reload the Octane / FrankenPHP workers BEFORE asserting the matching client schema change works end-to-end. FrankenPHP and Octane cache class bodies and serializer output between requests; source edits are NOT live until workers reload. Canonical command:
   ```
   docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp php artisan octane:reload
   ```
   Fallback when the env var is not set: `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan octane:reload`. Diagnostic signature: client schema fails at a leaf that is EMITTED in the current backend source but absent at runtime — always reload workers and re-reproduce before widening the schema defensively.
9. **Accept-gating middleware allowlist audit (binary endpoints).** For any new non-JSON endpoint (`application/zip`, `application/pdf`, `application/octet-stream`, `text/csv`, `image/*`, Office binary MIME), `rg "wantsJson|expectsJson|acceptsJson" backend/ --type php` and open every match. If a middleware short-circuits non-JSON with a 400/envelope response and the binary-endpoint exemption is path-string matched, the new path MUST be added to the allowlist in the same PR. Diagnostic signature: request returns `Content-Type: application/json` with `{"metaData":{"error":"JSON request required.","errorCode":400}}` even though `route:list` shows the route is live — the controller is never invoked. Preferred structural fix (document in the PR if time permits): migrate the middleware from path allowlist to Accept-header whitelist so every future binary endpoint works automatically.
10. **Binary transport audit.** If the endpoint returns a binary MIME type (`application/zip`, `application/pdf`, `application/octet-stream`, `image/*`, `audio/*`, `video/*`, Office/Excel binary), confirm the controller uses `response()->download($path, $filename, $headers)->deleteFileAfterSend()` (Symfony `BinaryFileResponse`) and NOT `response()->streamDownload(fn() => echo $bytes, ...)`. The latter routes bytes through PHP output buffering under Octane/FrankenPHP and corrupts non-ASCII payload. On the client side, any proxy / route handler re-emitting the binary response must buffer via `await upstream.arrayBuffer()` and return `new NextResponse(buffer, { headers: { 'Content-Length': String(buffer.byteLength), ... } })`, not pass `upstream.body` through as a `ReadableStream`. Diagnostic: `curl -s <backend-endpoint> -o /tmp/x.zip && xxd /tmp/x.zip | head -2` — expect `504b 0304` for ZIP, `2550 4446` for PDF, `8950 4e47` for PNG. If the backend bytes are already wrong, migrate the controller; if only the proxy's bytes are wrong, migrate the proxy.
11. **Producer/consumer rollout parity.** When a backend payload changes, enumerate every vendor, consumer, and mobile parser with `rg` before editing; update each schema in the same slice, then sample the response from the running producer after any worker reload. If an older producer may still be served during rollout, model only the observed compatibility shape with `optional().nullable()` and record the deployment boundary; do not use a broad `unknown` escape hatch.

All eleven checks pass = the schema may ship. Any check fails = fix in the same PR.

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
- **Intent-derived payload schema.** Declaring `z.record(z.string(), z.unknown())` because the field name (`suggestions`, `hints`, `tags`) "feels like a dict" when the backend actually emits a list. Symptom: `Invalid input: expected record, received array → at data.payload.X`. Fix: trace back to the PHP construction site (`$arr[] = 'x'` ⇒ list), not the field name.
- **PHP empty-branch blindness.** Authoring `z.record(...)` for a field that is `Record<string, T>` when populated but `[]` when empty — the moment the underlying map is empty, the schema fails. Fix: `z.union([z.array(...), z.record(...)])` or normalize server-side to always emit an object (`new \stdClass`) for empty maps.
- **Cast-declaration bias.** Trusting the Eloquent `$casts` declaration (`'col' => 'array'`) as the wire shape. The cast round-trips through `json_encode`/`json_decode`, which collapses PHP `[]` → JSON `[]` and PHP `['k'=>'v']` → JSON `{}`. The cast tells you the column type, not the wire shape. Always cross-check the actual serializer output.
- **Binary-path allowlist drift on `EnsureAcceptJson`-style middleware.** Adding a new binary download endpoint (`product-imports/catalog`, invoice PDF, receipt PDF, image export) and forgetting to add the path to the Accept-gating middleware's allowlist. The controller is never invoked, the middleware returns a 400 envelope (`Content-Type: application/json`, 100-200 bytes, `metaData.error: "JSON request required."`), and the browser tries to open those JSON bytes as the declared binary type, surfacing as "unsupported format" / "corrupt archive" / "not a PDF". Indistinguishable from a controller-level binary bug without curl-isolation. Fix: add the path (same matcher style as existing entries — `$path->contains(...)` or `$path->endsWith(...)`) in the same PR as the new route, and `curl -H 'Accept: <mime>'` to confirm magic bytes before calling the PR reviewable.
- **`streamDownload` for binary under Octane.** Returning `response()->streamDownload(fn() => echo $bytes, $filename, ['Content-Type' => 'application/zip' | 'application/pdf' | 'image/*' | 'application/octet-stream'])` from a Bazarify backend route. Under FrankenPHP + Octane the streaming callback's `echo` output goes through PHP's output buffer before re-emission; the round-trip is NOT lossless for bytes outside the ASCII / UTF-8-safe range. Symptom: the client downloads a ZIP that macOS Archive Utility refuses to open ("unsupported format"), a PDF that Preview rejects ("not a PDF"), or a corrupted image. Builder output probed in isolation via `php artisan tinker` is correct — the corruption is introduced in transport. Fix: migrate to `response()->download($path, $filename, $headers)->deleteFileAfterSend()` (Symfony `BinaryFileResponse`), which Octane forwards without running bytes through output buffering. Text payloads (CSV, plain-text, JSON-L) may continue to use `streamDownload`.
- **`ReadableStream` passthrough for binary proxies.** `return new NextResponse(upstream.body, { headers: ... })` for a binary upstream (ZIP/PDF/image). The browser or a downstream proxy may reinterpret chunk boundaries or `Content-Encoding`, shifting the bytes. Fix: `const buffer = await upstream.arrayBuffer(); return new NextResponse(buffer, { headers: { 'Content-Length': String(buffer.byteLength), ... } })`. Always set `Content-Length` explicitly on binary proxy responses so clients treat the response as non-chunked.
- **Stale Octane/FrankenPHP workers.** Editing a controller or serializer and immediately running the client against an unreloaded backend. Symptoms are indistinguishable from a contract drift — the client reports "expected object, received undefined → at data.payload.X" for a field that *is* present in the source. Fix: reload workers (`php artisan octane:reload`) BEFORE concluding the client schema is wrong. Antipattern resolution is never to make the new field `.optional()` on the client to "make it work again"; that hides the reload requirement from the next agent and re-introduces the full defect class.
- **Hardcoded taxonomy in user-facing samples/templates/examples.** `const FIELD_GUIDE = [..., 'example' => '{"Color":"Red","Size":"42"}']`, `const SAMPLE_ROWS = [..., 'category_slug' => 'mens-running-shoes', 'specifications_json' => '{"material":"mesh","fit":"regular"}']`. The live system owns the truth (what specs a category has, what attribute values are allowed); a constant captures a snapshot that silently goes stale the moment product ops rename/add/remove a value. Users who copy the template hit "X is not linked to the selected category" / "value is not valid" errors that the template itself implied were correct. Fix: the sample generator receives the actor's scope (store/tenant/org) and queries the same models the paired validator queries; admin scope gating mirrors the catalog/export endpoint's (`target_store_uuid`); frontend button disabled until the gating parameter is present; inline `FIELD_GUIDE` / on-page examples pull from the same generator as the downloadable file. Governed by `## Live-Catalog Sample Parity (2026-04-20)`.
- **Strict string-equality on user-typed taxonomy.** Validator declares `if (!in_array($userKey, $allowedKeys, true))` where `$allowedKeys` is the DB canonical casing and `$userKey` came from a hand-typed CSV/JSON. `Colors` ≠ `colors`, `Red ` (trailing whitespace) ≠ `Red`. This surfaces to users as "X is not linked to the selected category" even when the typed value semantically matches. Fix (Postel's Law): normalize on BOTH sides via `Str::lower(trim($input))` against a lookup map that preserves canonical casing (`$map[Str::lower(trim($canonical))] = $canonical`); rewrite the user's payload keys to canonical casing after the match, so downstream processors see a consistent shape. Strict equality is a UX defect, not a correctness requirement — the authoritative identifier is already a UUID-resolved value.

## Related Brain References

- `KNOWLEDGE/INVARIANTS.md#api-contract-parity--envelope--payload-2026-04-20` — the binding invariant (envelope + payload leaves).
- `KNOWLEDGE/INVARIANTS.md#diagnostic-log-serialization-2026-04-20` — the sibling invariant that governs how schema-validation failures get logged.
- `KNOWLEDGE/INVARIANTS.md#edge-layer-envelope-parity-2026-04-20` — extends the envelope contract to middleware / guards / rate limiters so they cannot bypass the handler.
- `KNOWLEDGE/INVARIANTS.md#clientserver-identifier-format-parity-2026-04-20` — client-generated identifiers (idempotency keys, correlation IDs) must match the server's validator in every runtime context.
- `KNOWLEDGE/INVARIANTS.md#persistent-worker-reload-parity-2026-04-20` — Octane/FrankenPHP source edits are not live until workers reload; payload-widening PRs must reload before verifying the client schema.
- `KNOWLEDGE/INVARIANTS.md#binary-response-discipline-under-octane-2026-04-20` — binary download endpoints must use `BinaryFileResponse` (`response()->download`), not `streamDownload`; proxies must buffer via `arrayBuffer()`, not stream-pass.
- `KNOWLEDGE/INVARIANTS.md#binary-endpoint-middleware-allowlist-parity-2026-04-20` — new binary endpoints must be added to any `Accept: application/json`-gating middleware's allowlist in the same PR, or the request is short-circuited with a 400 envelope before the controller runs.
- `KNOWLEDGE/INVARIANTS.md#live-catalog-sample-parity-2026-04-20` — templates/samples/examples must source taxonomy-owned keys from the live database, not `const` literals; validators must match user-typed taxonomy case-insensitively (Postel's Law) and rewrite to canonical casing.
- `SKILLS/deprecation-migration/SKILL.md` — parallel enforcement model for deprecated symbols whose output also collapses to `{}`.
- `SKILLS/residue-cleanup/SKILL.md` — the pre-close checklist that catches orphaned schemas left behind after a widening refactor.
- `backend` sibling -> `app/DTOs/MetaDataDTO.php` — source of truth for the envelope shape (absolute: `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php`).
- `backend` sibling -> `bootstrap/app.php` — global exception handler that produces the non-happy-path `metaData.error` shapes (absolute: `/Users/apache/techbizz/bazzarify-docker/src/backend/bootstrap/app.php`).

## Commit-Time Reminder

If you widened or authored an envelope or payload schema without: (a) the real-response sample, (b) the DTO cross-check, (c) the per-leaf walk of the backend serializer through the PHP → Zod mapping table, (d) an Octane/FrankenPHP worker reload after any backend edit, (e) for any binary-MIME endpoint, an Accept-gating-middleware allowlist audit + `BinaryFileResponse` controller + `arrayBuffer()` proxy audit + a `curl -H 'Accept: <mime>' | xxd | head -2` magic-number check, AND (f) for any endpoint that returns taxonomy-bearing samples/templates/examples, a live-catalog sample parity audit (sample generator queries the same models as the paired validator, admin scope gating mirrors the catalog/export endpoint, frontend button disabled until gating parameter is present, inline examples pull from the same generator as the downloadable file) + a Postel's-Law validator audit (case-insensitive + whitespace-trimmed matching, canonical casing rewritten into the normalized payload), the task is not closed.
