# Vendor Onboarding Bootstrap Startup Implementation

## Problem statement

The vendor store-creation form correctly requires a store type with a usable starter onboarding category set, but the local deployment had no bootstrap rows. The API therefore returned no store types, the vendor selector and Submit button were disabled, and the form displayed an administrator-configuration message.

## Confirmed facts

- The vendor API resolver exposes only active store types with an active onboarding set containing at least one sellable category.
- Store creation requires `store_type_uuid` and rejects a type without an active sellable onboarding set.
- The local PostgreSQL database had 0 `store_types`, 0 onboarding sets, 0 set-category links, and 526 sellable categories.
- The existing `StoreTypeSeeder` and `StoreOnboardingCategorySetSeeder` are the intended bootstrap sources.

## Business rule

Store-type onboarding defaults are required runtime configuration, not optional demo data. They establish the initial category authority and readiness transition for a new store. Startup must validate this data before serving the API. A completely absent bootstrap may be created idempotently; a partially configured bootstrap must fail closed rather than overwrite administrator-managed configuration.

## Implementation

- Added `vendor:ensure-onboarding-bootstrap` in the backend.
- Added `VendorOnboardingBootstrapReadiness` to validate that every active store type has a usable active sellable onboarding set.
- Added a PostgreSQL transaction advisory lock for concurrent startup processes.
- The command behavior is:
  - ready data: validate and exit successfully without writes;
  - no active store types: run the two idempotent bootstrap seeders, then validate;
  - active but incomplete configuration: fail startup with an actionable error;
  - seeded data that still cannot resolve usable options: fail startup.
- Wired the command before FrankenPHP/Octane in both `docker-compose-dev.yaml` and `docker-compose.yaml`.

## Verification

- Bootstrap feature tests: 2 tests, including idempotent second run and partial-data fail-closed behavior.
- Store creation regression tests: 2 passed.
- Pint: 4 touched backend files passed.
- Focused PHPStan: new command and readiness service passed with no errors.
- API container recreated using the active `docker-compose-dev.yaml` configuration.
- Startup log: `Vendor onboarding bootstrap seeded and validated.`
- Repeat command log: `Vendor onboarding bootstrap is ready.`
- Runtime PostgreSQL readiness: 5 active store types, 5 usable store types, 5 active sets, 60 category links.
- FrankenPHP became healthy after recreation.

## Operational follow-up

Do not bypass the startup check by enabling the vendor form without store types. If the command reports partial configuration, an administrator must complete the store-type onboarding sets or an operator must repair the deployment data before restarting the API.
