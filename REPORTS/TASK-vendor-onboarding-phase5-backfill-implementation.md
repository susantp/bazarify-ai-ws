# Phase 5 Backfill Idempotence Implementation

## Problem statement

Phase 5 requires evidence that the vendor onboarding backfill can be rerun safely before production-like execution or schema tightening.

## Confirmed facts

- vendor:backfill-onboarding already supports transactional dry-run mode and JSON reporting.
- Existing uniqueness is based on onboarding phone and user UUID.
- The command reports created, updated, unchanged, state counts, and anomalies.

## Assumptions

- Existing command semantics remain authoritative for reconciling legacy vendor/store/category facts.
- PostgreSQL constraint changes must wait until production-like anomaly review.

## Root cause analysis

The command had coverage for dry-run creation and readiness derivation but no regression proof that a second committed run preserves the same onboarding row without writes.

## Affected modules

- Backend: Modules/Vendor/tests/Feature/BackfillVendorOnboardingCommandTest.php
- Command under verification: Modules/Vendor/app/Console/BackfillVendorOnboarding.php

## Solution strategy

Add a focused feature test that runs the command twice, verifies UUID stability, verifies the second report records one unchanged row, and confirms the reconciled state remains unchanged.

## Side effects

No production data was changed by this slice. The test database is isolated by the existing test harness.

## Verification steps

- Run containerized Pint on the changed test.
- Reload Octane.
- Run backfill, store-creation, and admin bulk-apply feature tests.
