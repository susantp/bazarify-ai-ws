# Product-authoring P2 readiness-fixture correction — verification

## Problem statement

Three ProductManagement authorization tests were failing with HTTP 403 because their fixtures created vendor stores that were not onboarding-ready. The failures were fixture setup defects, not authorization defects.

## Confirmed facts

- `ProductPolicy` gates vendor product access through `VendorOnboardingReadiness` and was not changed.
- A store without a READY onboarding record must have an assigned sellable category to pass the existing readiness rule.
- The broader-category test assigned a descendant with empty attributes, so that descendant was non-sellable.
- The two vendor index tests created stores without any assigned sellable category, so readiness blocked the index before store scoping/filter behavior ran.

## Root cause analysis

The test helper `createVendorWithStore()` intentionally created only a store. The affected tests used it where they needed a ready vendor/store. The broader-category test also assigned a non-sellable leaf, which prevented readiness from reaching category-authority logic.

## Affected modules

- `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php`
- No production files under `Modules/ProductManagement/app/` or `Modules/Vendor/app/` changed.

## Solution strategy

- Made the assigned leaf in the broader-category test sellable by giving it the existing test attribute.
- Added a test-only `createVendorWithReadyStore()` helper that assigns a valid sellable category using the existing `store_categories` authority.
- Used the ready-store helper only in the two vendor index tests.
- Kept `ProductPolicy`, `VendorOnboardingReadiness`, and all P3 production code unchanged.

## Side effects

The correction changes only test data setup. It does not weaken readiness, category authorization, store scoping, or request behavior.

## Verification steps

- Three corrected tests: 3 passed, 9 assertions.
- Focused ProductManagement regression suite: 34 passed, 111 assertions.
- PHPStan/Larastan: no errors.
- Containerized Pint: passed for the touched test file.
- `git diff --check`: passed.
- Production diff audit: no changes under `Modules/ProductManagement/app/` or `Modules/Vendor/app/`.

## Delivery state

- Branch: `product-authoring-pluggable-families/p2-fix-readiness-test-fixtures`
- Created from story branch `product-authoring-pluggable-families/main`.
- Backend commit `f96b078` was pushed on the corrective branch and merged into story commit `f16a91e`; the updated story branch is pushed.
- `release-next` is out of scope and remains untouched.
