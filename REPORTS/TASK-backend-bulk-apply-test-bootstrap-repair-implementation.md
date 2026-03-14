# Task Report

## Title
Backend bulk apply test bootstrap repair

## Phase
Implementation

## Implemented Changes
- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/tests/Pest.php` so module test auto-bootstrap now includes lowercase paths:
  - `../Modules/*/tests/Architecture/*`
  - `../Modules/*/tests/Feature/*`
  - `../Modules/*/tests/Unit/*`
- Kept the focused test in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/tests/Feature/AdminStoreOnboardingBulkApplyTest.php`, matching the actual Vendor module layout.
- Named the new admin onboarding routes in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/api.php`:
  - `api.v1.vendor.admin.store-onboarding.index`
  - `api.v1.vendor.admin.store-onboarding.update`
  - `api.v1.vendor.admin.store-onboarding.bulk-apply-preview`
  - `api.v1.vendor.admin.store-onboarding.bulk-apply`
- Updated the focused test to use `route(..., ['subdomain' => 'local-ne'])` instead of hardcoded absolute URLs.

## Outcome
- The original bootstrap mismatch is resolved at the test infrastructure layer instead of being worked around in one file.
- The new Vendor bulk-apply test now follows the same subdomain route pattern used elsewhere in the backend suite.
