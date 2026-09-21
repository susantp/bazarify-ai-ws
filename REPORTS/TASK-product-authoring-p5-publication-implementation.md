# Product Authoring P5 Publication — Implementation

## Backend

- Added `PublishProductRequest` with the product `publish` authorization
  boundary.
- Added `POST /api/v1/product-management/products/{product}/publish`.
- Added the administrator-only `ProductPolicy::publish` rule.
- Added the controller publication action, which enforces `PENDING -> ACTIVE`
  and returns the shared API envelope.
- Added a guard to the generic status action so `PENDING -> ACTIVE` must use
  the dedicated publication action.
- Added focused publication tests for administrator success, repeat rejection,
  and vendor authorization failure.

## Commits

- `3878bec` — separate publication action, pushed to the backend phase branch.
- `a3174d1` — block the direct pending-publication bypass, pushed to the same
  backend phase branch.

Approval remains non-public and the reusable ticket boundary remains unchanged.
The admin-facing vendor control is documented in the paired
`TASK-product-authoring-p5-edit-publication-ui-*` reports.
