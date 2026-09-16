# Product-authoring P8.4 — guarded activation implementation

Status: **implemented and verified on backend phase branch**

P8.4 closes the mutation boundary left by P8.1–P8.3. The backend now exposes
administrator-only activation and rollback actions for a category's immutable
authoring profile. Activation is transactional and idempotent, validates the
candidate against readiness plus the registered family import contract, and
records a structured activation event. Rollback restores a prior profile
pointer without rewriting products; it fails closed when products already use
the active profile.

## Changes

- Extended `CategoryAuthoringReadiness` with candidate evaluation that checks
  sellability, profile status, strategy registration, import capability,
  contract registration, product/profile integrity, and family extension
  integrity.
- Added validated activation and rollback request objects.
- Added `CategoryAuthoringActivationService` with row locks, transaction
  boundaries, idempotent activation/rollback behavior, immutable profile
  version creation, and structured `[product-authoring-activation]` logs.
- Added administrator-only controller endpoints and route registration.
- Added feature coverage for successful activation/rollback, reprofile
  protection, and vendor authorization denial.

Retail authoring and import behavior remain unchanged. No category is seeded
or broadly activated for wholesale by this slice.

