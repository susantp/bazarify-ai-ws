# Product-authoring P8.1 — activation-readiness implementation

## Problem statement

P8 needs a backend-owned safety boundary before a category/profile can be
considered for operational activation. Wholesale import is intentionally
disabled and the existing import processor remains retail-specific; flipping a
profile flag without a readiness audit could route incomplete family data into
the wrong persistence path.

## Confirmed facts

- Backend story baseline: `ca807fa`.
- Wholesale profile support exists, but its `IMPORT` capability is false with
  the reason `Wholesale import is not available yet.`
- Existing retail import behavior is unchanged by this slice.
- Versioned profiles and immutable product profile references already exist.

## Assumptions

- Readiness must be administrator-only and category-scoped.
- The first P8 slice should be read-only; activation mutation and family import
  contracts require later independently verified slices.

## Root cause analysis

Profile resolution, strategy registration, import capability, and family
extension integrity were available as separate seams, but no single service
reported whether they were simultaneously safe for a category. The absence of
that gate made direct profile activation unsafe.

## Affected modules

- `Modules/ProductManagement/app/Services/CategoryAuthoringReadiness.php`
  evaluates category, profile, strategy, import, product-profile, and family
  extension checks.
- `Modules/ProductManagement/app/Http/Controllers/Category/CategoryAuthoringReadinessController.php`
  exposes an administrator-only response envelope.
- `Modules/ProductManagement/routes/api.php` registers the additive readiness
  route.
- Focused ProductManagement unit and feature tests cover the contract.

## Solution strategy

The service resolves the active immutable profile through the existing
`CategoryAuthoringProfileResolver`, checks strategy support through
`ProductStrategyResolver`, verifies import capability, checks every product in
the category against the active profile UUID, and validates wholesale MOQ
extension rows. It returns stable check codes, pass/fail messages, category and
profile identity, and a summary. The controller performs no mutation and
rejects non-admin callers.

## Side effects

- No existing import headers, parser, processor, product strategy, profile
  definitions, or client contracts changed.
- No category/profile/product data is written by the new endpoint.
- Wholesale import and activation remain blocked until later P8 gates pass.

## Verification steps

- Focused unit/feature tests added before implementation and passing.
- ProductManagement regression suite, PHPStan, Pint, architecture tests, and
  Octane reload run after implementation.
- Residue scan performed before closeout; no aliases, TODO/FIXME entries,
  stubs, or unconsumed exported symbols were introduced.

