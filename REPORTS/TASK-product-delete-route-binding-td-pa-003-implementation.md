# TD-PA-003 — Product delete UUID route binding

Date: 2026-08-21  
Status: implemented and verified on an isolated backend maintenance branch

## Objective

Correct the vendor product DELETE endpoint so a UUID route value is implicitly
bound to `ProductController::destroy()` as a `Product`, without changing
product authorization, readiness, P5, the story branch, or `release-next`.

## Confirmed root cause

The ProductManagement route is domain-scoped and supplies `{subdomain}` before
the `{product}` path parameter. Laravel was already resolving the UUID to a
`Product`, but `destroy(Product $product)` omitted the domain argument. The
controller therefore received `('local-ne', Product)` positionally and PHP
raised a type error because the string was assigned to `$product`.

This was a controller route-argument contract defect, not a missing UUID model
binding or an authorization defect.

## Implementation

Backend branch:

`product-authoring-pluggable-families/td-pa-003-product-delete-route-binding`

Backend commit: `2ef0c4a`

Changed only:

- `Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  now declares `destroy(string $subdomain, Product $product)` so the domain
  argument is consumed before the implicitly bound UUID model.
- `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php`
  adds focused success, cross-store forbidden, and unknown-UUID not-found
  coverage.

The existing `ProductPolicy::delete()` call remains unchanged. It still
delegates to the existing product ownership check: the owning vendor may
delete, a foreign-store vendor receives 403, and an unknown UUID is rejected by
implicit binding with 404. No `ProductPolicy`, `VendorOnboardingReadiness`,
P5, vendor, infrastructure, story-branch, or `release-next` files changed.

## Verification evidence

- Before the fix, the new success test reproduced HTTP 500 with the confirmed
  `destroy('local-ne', Product)` argument mismatch.
- Focused TD-PA-003 tests: 3 passed, 6 assertions.
- ProductManagement feature regression: 81 passed, 371 assertions.
- Dockerized Larastan/PHPStan: passed with no errors.
- Dockerized Pint against both changed PHP files: passed. Pint `--dirty`
  cannot run in the container because `/app` does not contain Git metadata;
  explicit-file formatting was used instead.
- `git diff --check`: passed.
- Final diff review confirmed no production authorization behavior changed.

## Continuation boundary

The branch is pushed normally. It is not merged into
`product-authoring-pluggable-families/main` and nothing was merged into
`release-next`. Merging this corrective branch remains a separate approval
boundary under the phase workflow.

## Remaining product-authoring verification debt

TD-PA-001 (retail import browser walkthrough), TD-PA-002 (clean vendor
production-build rerun), and the cross-repository release audit remain separate
items. TD-PA-003 is resolved by this branch and must not be reported as an
active delete-endpoint blocker.
