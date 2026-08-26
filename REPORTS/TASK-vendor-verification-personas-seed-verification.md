# Task Report

## Title
Vendor verification personas seed verification

## Current naming

The original verification used the historical helper names
`vendor_with_store_no_categories` and `vendor_with_store_with_categories`.
Those aliases remain supported, but the canonical names are now
`vendor_incomplete` and `vendor_ready`. The complete local setup, hostname
precondition, container boundary, and browser sequence are maintained in
`RUNBOOKS/vendor-runtime-verification.md`.

## Verification
- Ran backend migrations in the local container because the onboarding tables were not yet present:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T -e XDEBUG_MODE=off frankenphp php artisan migrate --force
```

- Ran deterministic seeders:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T -e XDEBUG_MODE=off frankenphp php artisan db:seed --class='Modules\AuthManagement\Database\Seeders\RoleSeeder'
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T -e XDEBUG_MODE=off frankenphp php artisan db:seed --class='Modules\Vendor\Database\Seeders\VendorDatabaseSeeder'
```

- Queried the local backend state through `artisan tinker` and confirmed:
  - `techbizznepal@gmail.com` has no store
  - `vendor.store.nocategories@bazarify.local` has a store with zero categories
  - `vendor.store.categories@bazarify.local` has a store with two categories

- Verified persona-backed CLI auth:
  - `bun run auth:session -- --persona vendor_no_store`
  - `bun run auth:session -- --persona vendor_incomplete`
  - `bun run auth:session -- --persona vendor_ready`

## Result
- Persona seeding is deterministic and usable for runtime verification.
- One local environment gap was exposed and closed during verification: onboarding migrations had to be applied before seeding.

## Operational reconciliation addendum (2026-08-26)

- The seeder remains present at the backend module path and is wired through
  `Modules\\Vendor\\Database\\Seeders\\VendorDatabaseSeeder`.
- A browser check against the current live database returned `Unauthorized`
  for `vendor.no-store@bazarify.local` because the database contained older
  fixture records; the seeder had not been reconciled before the login attempt.
- This is a verification-order failure, not a missing-seeder finding. The
  canonical runtime runbook now requires source/wiring inspection, idempotent
  seeding when state is absent or stale, and database-state verification before
  browser login. At the initial checkpoint, the local seeder had not yet been
  rerun because it is idempotent but removes stores owned by the admin/no-store
  fixture owners, and therefore required explicit approval for that local
  database mutation; the approved recovery is recorded below.

## Approved recovery and browser verification (2026-08-26)

- After explicit approval, the two pending additive migrations were applied:
  `2026_08_18_101058_add_authoring_profile_to_categories_table` and
  `2026_08_20_120000_create_versioned_category_authoring_profiles`.
- `VendorVerificationPersonaSeeder` then completed successfully.
- Read-only verification confirmed:
  - `vendor.no-store@bazarify.local`: no store,
    `identity_verification_pending`;
  - `vendor.store.nocategories@bazarify.local`: one store, zero sellable
    categories, `remediation_required`;
  - `vendor.store.categories@bazarify.local`: one store, two sellable
    categories, `ready`;
  - `vendor.store.multiple-categories@bazarify.local`: one store, two sellable
    categories, `ready`.
- Browser verification then succeeded for the seeded no-store persona: local
  dev login established the session, `/onboarding` rendered identity
  verification as the next action, `/products/create` rendered the `Store
  Required` guard, and no browser console errors were recorded.
- This closes the stale-persona verification blocker; the seeder warning and
  preflight order remain durable because the command resets fixture-owned
  stores even though it is idempotent.
