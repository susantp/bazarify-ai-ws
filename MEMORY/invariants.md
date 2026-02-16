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

## Auth Invariants
- Sanctum token remains authentication authority.
- `x-api-token` only at mobile->consumer boundary.
- `Authorization: Bearer` for consumer/vendor to backend.
- Vendor session authority remains encrypted httpOnly `session` cookie.

## Drift Guard
- Source diff triggers verification only.
- Behavior equivalence decides correctness:
  - response schema
  - validation behavior
  - ordering
  - side effects
  - token propagation
