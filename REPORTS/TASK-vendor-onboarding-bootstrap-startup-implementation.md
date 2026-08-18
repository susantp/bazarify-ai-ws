# Vendor Onboarding Bootstrap Deployment Contract

## Architecture correction

The original implementation embedded `php artisan vendor:ensure-onboarding-bootstrap` in the FrankenPHP entrypoints in `docker-compose-dev.yaml` and `docker-compose.yaml` through Docker/infra commit `c423912`. That coupled backend business-data initialization to one deployment platform and repeated deployment-only work on every serving-container or worker restart.

The correction restores serving-only FrankenPHP/Octane entrypoints in Docker/infra. The backend command, readiness service, seeders, and tests remain in the backend repository. Deployment orchestration must invoke the backend command as a one-shot release/init/pre-deploy step and must not expose the API until it succeeds.

## Problem statement

The vendor store-creation form correctly requires a store type with a usable starter onboarding category set, but the local deployment had no bootstrap rows. The API therefore returned no store types, the vendor selector and Submit button were disabled, and the form displayed an administrator-configuration message.

## Confirmed facts

- The vendor API resolver exposes only active store types with an active onboarding set containing at least one sellable category.
- Store creation requires `store_type_uuid` and rejects a type without an active sellable onboarding set.
- The local PostgreSQL database had 0 `store_types`, 0 onboarding sets, 0 set-category links, and 526 sellable categories.
- The existing `StoreTypeSeeder` and `StoreOnboardingCategorySetSeeder` are the intended bootstrap sources.

## Business rule

Store-type onboarding defaults are required deployment configuration, not optional demo data. They establish the initial category authority and readiness transition for a new store. The backend owns the readiness check and bootstrap command. A release/init job must validate this data after migrations and before exposing the API. A completely absent bootstrap may be created idempotently; already-ready data causes no writes; partially configured administrator-managed data must fail closed rather than be overwritten.

## Implementation

- Added `vendor:ensure-onboarding-bootstrap` in the backend.
- Added `VendorOnboardingBootstrapReadiness` to validate that every active store type has a usable active sellable onboarding set.
- Added a PostgreSQL transaction advisory lock for concurrent startup processes.
- The command behavior is:
  - ready data: validate and exit successfully without writes;
  - no active store types: run the two idempotent bootstrap seeders, then validate;
  - active but incomplete configuration: fail startup with an actionable error;
  - seeded data that still cannot resolve usable options: fail startup.
- Added the platform-independent deployment contract in the backend runbook `runbook/vendor-onboarding-bootstrap-deployment.md`.
- Prepared the normal no-rewrite revert of Docker/infra commit `c423912`, restoring serving-only FrankenPHP/Octane startup. The revert commit is held for the Verification Gate.
- Documented local Docker, CI/CD/release-job, and generic production/container invocation paths.

## Verification

- Bootstrap feature tests: 2 tests, including idempotent second run and partial-data fail-closed behavior.
- Store creation regression tests: 2 passed.
- Pint: 4 touched backend files passed.
- Focused PHPStan: new command and readiness service passed with no errors.
- API container was previously recreated using the bootstrap-enabled compose configuration.
- One-shot command log: `Vendor onboarding bootstrap seeded and validated.`
- Repeat command log: `Vendor onboarding bootstrap is ready.`
- Runtime PostgreSQL readiness: 5 active store types, 5 usable store types, 5 active sets, 60 category links.
- FrankenPHP became healthy after recreation.

## Architecture-correction verification

Passed before the commit gate:

- Focused backend onboarding/bootstrap/store-creation/onboarding-surface suite: 6 tests, 27 assertions.
- Bootstrap idempotency and partial administrator-managed configuration fail-closed tests passed.
- Containerized Pint passed for the bootstrap command, readiness service, and focused test.
- Focused PHPStan passed for the bootstrap command and readiness service with a 512 MB CLI memory limit.
- `docker compose -f docker-compose-dev.yaml config --quiet` passed with serving-only FrankenPHP entrypoints.
- One-shot local Docker invocation completed successfully and reported `Vendor onboarding bootstrap is ready.` without writes.
- FrankenPHP was force-recreated after the infra revert preparation; the container became healthy and returned `{"status":"ok","version":"1.0.0"}`.
- The active FrankenPHP command is the normal Octane serving command; bootstrap is no longer embedded in the serving entrypoint.

The normal Docker revert commit and backend/docs commits remain held for the Verification Gate as explicitly required by the task.

## Operational follow-up

Do not bypass the release bootstrap check by enabling the vendor form or exposing the API before the command succeeds. If the command reports partial configuration, an administrator must complete the store-type onboarding sets or an operator must repair the deployment data, then rerun the release/init command. Serving-container restarts must not be used as a substitute for the deployment step.
