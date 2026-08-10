# Tenant-Scoped Dashboard Envelope

Triage for "overview" / "dashboard" read surfaces that aggregate across orders, products, imports, stores, or users.

Related invariant: `KNOWLEDGE/INVARIANTS.md` -> `Tenant-Scoped Summary Envelope`.

Scope: backend `Modules/Dashboard` (`DashboardController`, `DashboardService`, `DashboardScope`, `OrdersAggregator`, `ProductsAggregator`, `ImportsAggregator`, `TenantsAggregator`, `AttentionBuilder`, `KpiPayload`); frontend `bazzarify-vendor/src/modules/dashboard`.

## Eight-Rule Contract

### 1. One Endpoint, One Envelope
Summary reads are a single `GET /api/v1/dashboard/summary?window=7d|30d|90d` (windows enum-validated in a FormRequest). Response rides the canonical envelope (`data.payload.summary`); the payload shape is schema-validated on the consumer with `z.safeParse` — validation failure returns `{ error }`, never silently falls back to a partial UI.

### 2. Scope Resolved Once Per Request
A readonly `DashboardScope` value object collapses the authenticated user to `{ kind: 'vendor'|'global', storeUuids }` in a single call site (`DashboardScope::fromUser`). Aggregators accept `DashboardScope` and apply tenant predicates exactly once per query.

Phase 1: admin + super-admin collapse to `global` until a store-allowlist model exists. That divergence is documented at the scope call site, not silently behind role checks inside each aggregator.

### 3. No Cross-Tenant Leak
Vendor order revenue joins `order_items.store_uuid` and sums `order_items.row_total` restricted to that store, NOT the order's `grand_total`, because a single order may contain items from multiple stores.

A feature test seeding two stores and asserting vendor totals omit the other store is merge-blocking.

### 4. Uniform KPI Shape
Every tile is `KpiPayload { value, previous, deltaPct, sparkline }`.

- `deltaPct = null` when previous is 0 AND current is 0 (no signal).
- `deltaPct = 100.0` when previous is 0 AND current > 0.
- Otherwise two-decimal percentage.

Sparkline length equals the window's day count. Consumers render the delta pill's direction and color strictly from `deltaPct`; never infer trend from `value` alone.

### 5. Period Is URL-First
Window lives in the query string, not body or client state. Frontend period toggle updates the URL via `router.replace` inside a `useTransition` so the server component refetches once. No client-side cache of the summary payload.

### 6. Attention Queue Is Composed, Not Queried
`AttentionBuilder` owns zero database queries; it derives items from aggregator outputs plus a small set of user/scope signals (vendor without store, failed/partial imports, stale drafts, stuck-confirmed orders).

Adding a new attention kind: add an aggregator-level counter first, then a builder branch — never a direct query in the builder.

### 7. Cache Keyed On Scope Identity
```
Cache::remember("dashboard:summary:{scope->cacheKey()}:{window}:vN", 60, ...);
```
Vendor cache keys include the sorted store UUID set; global keys are a single `global` token. Cache-store failure falls through to uncached computation, never to an error page.

### 8. Default Column / Global Scope Interaction
Raw `GROUP BY` aggregations over `Product` (or any model with a `DefaultColumn`-style scope that appends primary/status columns to explicit selects) must call `->withoutGlobalScope(DefaultColumn::class)` before the aggregation. Otherwise Postgres strict mode rejects the query at runtime.

Applies to any future aggregator that joins/groups over these models.

## Composes With

- `KNOWLEDGE/INVARIANTS.md` -> `API Contract Parity` — shape parity between controller and consumer schema.
- `KNOWLEDGE/INVARIANTS.md` -> `Contract And Envelope` — canonical `data + metaData`.
