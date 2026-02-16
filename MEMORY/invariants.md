# Architectural Invariants

Last initialized: 2026-02-16

## Ownership
- `api` owns business-critical mutation logic, RBAC, validation, persistence, pricing/totals, status transitions, and token issuance.
- `consumer`, `vendor`, and `mobile` orchestrate and validate at boundaries only.

## Allowed Communication
- `mobile -> consumer`
- `consumer -> api`
- `vendor -> api` (server-side only)
- `vendor -> redis` (session-user cache)

## Forbidden Patterns
- Direct `mobile -> api` for consumer flows.
- Client-side vendor code calling backend with secrets.
- Frontend/BFF ownership of business-critical mutation logic.
- Dummy/hardcoded auth token defaults.
- Environment-sensitive auth credential overrides.
- Committed runtime secrets.

## Contract And Envelope
- Backend DTO + FormRequest + controller behavior are canonical.
- Consumer/Vendor/Mobile schemas mirror backend contracts.
- Preserve response envelope semantics (`data` + `metaData`) end-to-end.
- Order destination must be canonicalized in core API and persisted as both operational relational address and immutable snapshot.
- When extending core API persistence, evolve existing Laravel domain models and tables instead of creating parallel entities unless the domain truly does not exist.

## Auth Invariants
- Sanctum token remains authentication authority.
- `x-api-token` only at mobile->consumer boundary.
- `Authorization: Bearer` for consumer/vendor to backend.
- Vendor session authority remains encrypted httpOnly `session` cookie.
- Mobile guard redirects must be scoped to active route segment; guest guard may redirect authenticated users only while on guest routes and must not preempt transitions targeting `/account/*`.

## Drift Guard
- Source diff triggers verification only.
- Behavior equivalence decides correctness:
  - response schema
  - validation behavior
  - ordering
  - side effects
  - token propagation
