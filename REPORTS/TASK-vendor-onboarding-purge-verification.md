# Task Report

## Problem statement

The vendor onboarding state-machine roadmap was complete except for the planned cleanup of abandoned, unverified onboarding attempts. Without bounded retention, pending OTP attempts could accumulate indefinitely and the unique phone constraint could prevent a future registration from reusing a stale attempt.

## Confirmed facts

- `VendorOnboarding` uses soft deletes and has a unique phone column.
- An abandoned attempt is safe to purge only while it remains `identity_verification_pending`, has no attached user, has no attached store, and is older than the retention cutoff.
- The Vendor service provider is the existing command-registration and module-scheduling authority.
- Product import cleanup already establishes the local pattern of a configurable day window plus daily `withoutOverlapping()->onOneServer()` scheduling.

## Assumptions

- The default 30-day retention window is appropriate for unverified OTP attempts; operators can override it for a manual run with `--days`.
- Purging eligible rows permanently is required because a soft-deleted row would continue to occupy the unique phone key.

## Root cause analysis

The state-machine implementation persisted pending attempts for replay safety but had no bounded cleanup command or scheduled invocation for attempts that were never verified or associated with a user.

## Affected modules

- `Modules/Vendor/app/Console/PurgeAbandonedVendorOnboarding.php`
- `Modules/Vendor/app/Providers/VendorServiceProvider.php`
- `Modules/Vendor/tests/Feature/PurgeAbandonedVendorOnboardingCommandTest.php`

## Solution strategy

- Add `vendor:purge-abandoned-onboarding` with `--days=30` and `--dry-run`.
- Select only old `identity_verification_pending` rows with both user and store foreign keys null.
- Use chunked iteration and `forceDelete()` so the unique phone key is released.
- Log each purged onboarding UUID and creation time.
- Schedule the command daily at 03:15 with overlap and multi-server protection.

## Side effects

- Eligible abandoned rows are permanently removed by design; verified, associated, newer, or non-pending rows are untouched.
- No migration or production data operation was run in this implementation slice.

## Verification steps and outcomes

- Backend commit: `4b2924a` (`Purge abandoned vendor onboarding attempts`).
- Backend-local runbook commit: `90a6128` (`Add backend onboarding runbook`).
- Pint: passed.
- PHPStan: passed with the repository configuration.
- Focused purge tests: 2 passed, 9 assertions.
- Related onboarding regression tests: 9 passed, 42 assertions.
- Artisan command registration: verified.
- Scheduler registration: verified at `15 3 * * *` with `withoutOverlapping` and `onOneServer` behavior.
- `git diff --check`: passed.
