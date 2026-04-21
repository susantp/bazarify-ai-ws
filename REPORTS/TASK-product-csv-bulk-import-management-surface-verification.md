# Bulk Import Management Surface + Idempotency — Verification

## Static

- `npx tsc --noEmit` in `bazzarify-vendor`: clean.
  - Fixed two typing issues surfaced by the new pages:
    - `actionGetProductImports` receives stringified `page` (matches its `Record<string, string | string[] | undefined>` contract).
    - `ProductImportsServerTable.columns` render returns `ReactNode` (narrow `value` before returning, cast `table` through `TServerDataTableMeta` at the page boundary).
  - The only residual diagnostic was the sandbox EPERM on `tsconfig.tsbuildinfo`, which is environmental, not a code defect.
- No lint baseline delta was expected on the backend; modifications follow existing module conventions.

## Backend tests

Ran `php artisan test --filter ProductImportControllerTest` inside the `frankenphp` container.

- Vendor list scoping — only that vendor's imports are returned.
- Admin cross-store list — all stores returned; `filter[store_uuid]` narrows correctly.
- Concurrency guard payload — `metaData.error.active_import.uuid` and `status` present on 422.
- `GET /active` — returns the single in-flight import for the caller's store.
- Idempotency replay — identical `Idempotency-Key` within 24h returns cached 2xx body without a new DB row.
- Idempotency non-cache on 4xx — vendor without a store gets 403, retry with the same key after store creation proceeds (201), proving 4xx/5xx are not cached.
- Malformed `Idempotency-Key` rejected with 400 before controller execution.

Prior bulk-import test coverage continues to pass after `source_disk` and `phone` randomization fixes.

## Manual UX flow (logical trace)

1. Vendor opens `/products/imports` → sees their store's imports only, filters and cancel action available.
2. Vendor clicks "New import" → `/products/imports/new`. `GET /active` is called server-side; if an import is already in flight the page 307-redirects to `/products/imports/:uuid?resumed=1` with a blue banner.
3. On upload:
   - Client mints a UUID `Idempotency-Key`.
   - On 201 → routed to `/products/imports/:uuid`.
   - On 422 concurrency with `active_import.uuid` → routed to that import (no dead-end).
   - On 4xx validation → key is rotated locally so the retry is a fresh attempt.
4. Detail page polls `GET /product-imports/:uuid` while `status === processing`, applies exponential backoff up to 10s, warns after 10 minutes of no terminal status.
5. Super-admin sees Store column and can operate across tenants; vendor does not.

## Risks / Watchouts

- Polling is strictly client-side; when the tab is backgrounded the backoff keeps firing slowly. Acceptable for current scale; WebSocket/SSE would be the next lever if needed.
- Redis/Cache store must be the same between app instances for the idempotency replay to work across web nodes; this matches existing cache assumptions.
- The idempotency window is 24h, matching Stripe defaults. If product wants a different SLA, change the single TTL constant in `IdempotencyKey`.
