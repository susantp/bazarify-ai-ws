# Task Report

## Title
Backend bulk apply test bootstrap repair

## Phase
Analysis

## Problem Statement
The focused backend test for onboarding bulk apply was not participating in the normal Pest/Laravel bootstrap, leaving Chunk 7 with a verification gap.

## Confirmed Facts
- The failing file lived at `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/tests/Feature/AdminStoreOnboardingBulkApplyTest.php`.
- Backend Pest bootstrap in `/Users/apache/techbizz/bazzarify-docker/src/backend/tests/Pest.php` only auto-bound `TestCase` and `RefreshDatabase` for:
  - `../Modules/*/Tests/Feature/*`
  - `../Modules/*/Tests/Unit/*`
- The backend repo actually uses lowercase `tests` directories for modules on disk, including the Vendor module.
- That mismatch explains the earlier bootstrap error:
  - `BindingResolutionException`
  - `Target class [config] does not exist.`

## Recommended Direction
- Align Pest bootstrap with the repo’s actual lowercase module test directory layout.
- Keep the focused test in the Vendor module’s existing `tests` tree.
- Align the new test with the suite’s existing subdomain route pattern instead of relying on ad hoc absolute URLs.
