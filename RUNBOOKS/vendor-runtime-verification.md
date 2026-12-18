# Vendor Runtime Verification Runbook

Set the shell variables used below from the AI checkout as described in [Local checkout paths](../CORE/SOURCE_OF_TRUTH.md#local-checkout-paths). Stop if a lookup fails.

Date: 2026-08-20

This runbook is the repeatable local procedure for vendor browser validation. It
is intentionally local-only: seeded personas and login shortcuts must never be
enabled or copied into a production environment.

For the host-local Docker/FrankenPHP stack, its ignored overlay prerequisites,
ports, and persistent lifecycle, use the canonical
[Local Sibling Runtime](local-sibling-runtime.md#local-docker-backend-stack)
section. The Compose commands below retain the standard `.env` plus
`env/.infra/.env` setup for checkouts that provide it; do not combine the two
configurations or assume ignored local overlays exist in another clone.

## Local Preconditions

1. Confirm the local hostnames resolve before starting UI validation:

   ```bash
   grep -nE 'local-ne\.larashops\.local|test-ne\.larashops\.local|vendor\.larashops\.local' /etc/hosts
   ```

   If the entries are absent, ask the user to add the approved local mapping;
   do not edit `/etc/hosts` autonomously. The expected local mapping is:

   ```text
   127.0.0.1 local-ne.larashops.local test-ne.larashops.local larashops.local vendor.larashops.local consumer.larashops.local admin.larashops.local
   ```

2. Start only the local backend dependencies required for the current check:

   ```bash
   cd "$INFRA"
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml up -d frankenphp postgres pgbouncer redis
   ```

   Start the queue service only when validating queued work such as bulk
   import. It is not required for ordinary login, onboarding, dashboard, or
   product create/edit checks.

3. Ensure backend schema and required onboarding defaults are ready. On a new
   local database, migrations precede the checks:

   ```bash
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan migrate --force
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan vendor:ensure-onboarding-bootstrap
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan db:seed --class='Modules\Vendor\Database\Seeders\VendorVerificationPersonaSeeder' --force
   ```

   The onboarding bootstrap command is deployment data validation, not a
   serving-process hook. It must succeed before the API is exposed. The
   verification-persona seeder is idempotent and establishes the local users,
   stores, onboarding states, sellable categories, and retail profiles needed
   by browser checks.

   Before using any local login shortcut, reconcile the live database with the
   backend seeder. The backend source and wiring are authoritative for persona
   identities and credentials; frontend button labels and previously observed
   rows are not evidence that the current database is seeded. Confirm that
   `VendorVerificationPersonaSeeder` is still included by
   `VendorDatabaseSeeder`, run the seeder when the persona is absent or stale,
   and verify the expected user/store/onboarding state before opening the
   browser. An `Unauthorized` response from a canonical persona is therefore
   a seed-state recovery signal first, not proof that the persona is invalid.

   The persona seeder is idempotent but is not non-destructive: it intentionally
   removes stores owned by the admin/no-store fixture owners and resets the
   canonical store-backed fixture state. Obtain explicit approval before
   running it against a shared local database, even when the command is being
   used only for verification.

   For configurable-delivery grant checks on an existing local database,
   confirm that the `sanctum` permission registry has
   `delivery.product.configure` and `delivery.fee.configure` before trying
   the Browser control. A save that returns to Disabled can mean the registry
   definitions are missing even though migrations and the persona are current.
   Refresh the definitions with the additive permission seeder, then reload
   Octane and confirm FrankenPHP is healthy before retrying.

   ```bash
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan db:seed --class='Modules\AuthManagement\Database\Seeders\PermissionSeeder'
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan octane:reload
   docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml ps frankenphp
   ```

   The permission seeder adds definitions. Existing grants, personas, and
   orders do not need to be reset for this recovery.

4. Start the vendor portal from its source-of-truth repository:

   ```bash
   cd "$VENDOR"
   bun run dev -- --port 3001
   ```

   Validate at `http://vendor.larashops.local:3001`. The vendor API target is
   normally `http://local-ne.larashops.local:8081/api/v1`; use the repository's
   environment files as the configuration authority.

   If the in-app Browser shows `ERR_CONNECTION_REFUSED`, do not stop at the
   first failed tab. Confirm that the package-script process is still running
   and that port 3001 is listening; also verify the backend/API preconditions
   above. If the failed page is an error interstitial, discard that tab and
   open a fresh tab in the same in-app Browser binding, then retry the
   canonical URL. On 2026-09-18 a fresh tab connected to port 3001 while the
   earlier interstitial tab continued to reject navigation. If the fresh tab
   still refuses the connection, inspect the dev-server terminal output and
   `/etc/hosts` mapping, correct the runtime issue, and retry once before
   recording a verification limitation. This recovery is mandatory before
   creating or reporting any temporary Browser fixture.

## Canonical Command
From `$VENDOR` run:

```bash
bun run dev -- --port 3001
```

## Operational Rule
- Use this command when vendor changes need runtime/browser verification.
- Do not assume `tsc`, lint, or build alone are enough for route, hydration, form-flow, or interaction-sensitive work.
- Prefer running the vendor app locally before closing tasks that involve:
  - route transitions
  - auth/store prerequisite flow
  - form behavior
  - variant/image interactions
  - hydration-sensitive rendering

## Typical Use
1. `cd "$VENDOR"`
2. `bun run dev -- --port 3001`
3. Open the relevant vendor flow in the browser.
4. Verify the actual runtime behavior, not just static correctness.

## Authenticated Runtime Shortcut
- The local vendor app exposes local-only persona buttons on `/login` when
  `NEXT_PUBLIC_ENVIRONMENT` is `development`, `local`, or `dev`.
- The buttons call the same authentication boundary as ordinary login. They
  are a convenience for browser interaction, not a production authentication
  contract.
- If a click establishes the session but leaves the page at `/login`, navigate
  to `/` or reload once; then verify the resulting route and authenticated UI.
- Prefer the persona-backed CLI and browser helpers below for repeatable
  setup, and use the buttons when the scenario requires real click/submit
  behavior.

## CLI Auth Shortcut
- For authenticated HTTP and SSR verification without browser interaction, use:

```bash
bun run auth:session -- --persona vendor_no_store
bun run auth:session -- --persona vendor_incomplete
bun run auth:session -- --persona vendor_ready
```

- This helper lives at `$VENDOR/scripts/vendor-auth-session.ts`.
- It logs in through the real vendor auth endpoint, fetches the real vendor user, and produces a signed `session` cookie/header for curl-based checks.
- It automatically sends the local-only verification throttle-bypass header for the approved seeded personas.
- Use it for:
  - protected route access checks
  - redirect verification
  - rendered HTML/SSR validation
- Do not treat it as a substitute for browser verification when the task depends on client interaction or UI behavior.

## Browser Auth Shortcut
- For authenticated browser behavior checks, use:

```bash
bun run verify:browser:auth
bun run verify:browser:auth -- --persona vendor_ready --visit /products/create --no-expect-path
```

- This helper lives at `$VENDOR/scripts/vendor-browser-auth-check.ts`.
- It bootstraps a real authenticated browser session from the CLI auth helper and then verifies the requested vendor route in Playwright.
- Use browser auth when the task depends on:
  - click/submit interaction
  - client-side redirects
  - hydration-sensitive rendering
  - visible UI state after authentication
- The helper runs through Playwright. If the local Playwright browser cache is
  incomplete, provide a complete executable explicitly:

```bash
PLAYWRIGHT_EXECUTABLE_PATH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' \
VENDOR_BASE_URL=http://vendor.larashops.local:3001 \
bun run verify:browser:auth -- --persona vendor_multi_category \
  --visit /products/create --no-expect-path \
  --expect-categories 'Verification Beauty,Verification Electronics'
```

This remains Playwright-controlled. A missing bundled Chromium framework is a
verification-environment debt item, not a product failure.
- Default verification paths:
  - `vendor_no_store` visiting `/products/create` stays on that route and
    renders `Vendor store is required.` with a recovery action.
  - `vendor_incomplete` visiting `/products/create` expects the remediation or
    onboarding route and must not expose product authoring or KPI data.
  - `vendor_ready` visiting `/products/create` remains on product authoring and
    receives the canonical retail profile.
- Store-backed verification can target other paths explicitly.

## Verification Personas
- Prefer deterministic seeded verification personas for recurring vendor states.
- Canonical persona set:
  - `vendor_admin`: `techbizznepal@gmail.com`; vendor plus super-admin, no owned
    store. Use for administrative access checks only; it is not an ordinary
    vendor-readiness persona.
  - `vendor_no_store`
    - regular vendor, no store, identity verification pending; expected to use
      the store-required recovery flow.
  - `vendor_incomplete`
    - regular vendor with a store but no sellable assigned category; expected to
      use onboarding/remediation and remain blocked from authoring/KPI surfaces.
  - `vendor_ready`
    - regular vendor with assigned sellable verification categories, an active
      retail authoring profile, and ready onboarding; expected to reach the
      dashboard, product authoring, and capability profile.
  - `vendor_multi_category`
    - distinct regular vendor with its own store and both seeded sellable
      verification categories; expected to expose both category choices in the
      product-create selector.
- Backward-compatible helper aliases remain accepted:
  - `vendor_with_store_no_categories` → `vendor_incomplete`
  - `vendor_with_store_with_categories` → `vendor_multi_category`
- Use these personas for repeatable local verification before inventing temporary data.
- Persona seed authority lives in backend seeding, not ad hoc local records.
- The seeder's local verification password is intentionally not repeated in
  brain documentation; use the local-only login buttons or the repository
  helper, which is the credential source for this environment.

## Local Auth Throttle Bypass
- Vendor auth throttling remains enabled by default.
- For local verification only, the backend now allows a narrow throttle bypass when all of these are true:
  - environment is local/development
  - the request carries the explicit verification header
  - the credential belongs to one of the seeded verification personas
- The CLI helper sends this header automatically; the browser helper inherits it through the CLI session flow.
- This is verification infrastructure, not a general-purpose local auth bypass.
- If limiter state was created before this bypass existed, clear it once locally:

```bash
cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan cache:clear
```

## Ephemeral Fixture Rule
- Use ephemeral test data only when a scenario is too specific for the canonical seeded personas.
- Ephemeral fixtures must be created programmatically and cleaned up after verification.
- Do not leave ad hoc fake records behind in shared local development state unless they are intentionally promoted into seeded verification personas.

## Browser Validation Sequence

Run the personas in this order so each prerequisite boundary is tested:

1. `vendor_no_store`: open `/products/create`; verify the guarded surface stays
   on that route, renders `Vendor store is required.`, cannot author products,
   and provides the store recovery action.
2. `vendor_incomplete`: open `/`, `/onboarding`, `/products/create`, and the
   dashboard route; verify onboarding/remediation is action-oriented, product
   authoring is blocked, KPI data is not exposed, and the empty/conditional
   attention card follows the API response.
3. `vendor_ready`: verify the ready dashboard, `/vendor-capabilities`, product
   category bootstrap, profile-driven fields, distinct product/variant SKU
   behavior, image/variant interactions, and the happy-path retail create/edit
   flow.
4. `vendor_multi_category`: open `/products/create`, expand `Verification Root`,
   and verify both `Verification Beauty` and `Verification Electronics` are
   rendered. This is independent coverage, not an alias of `vendor_ready`.
5. `vendor_admin`: verify only the administrative route or permission scenario
   under test. Do not use its elevated role to claim that ordinary vendor
   readiness works.

For every persona, record the URL reached, visible readiness state, expected
redirect or rendered surface, and any browser-console/network error. Switch
personas with a fresh session or explicit logout; do not infer a persona change
from a stale tab.

## Recovery Checklist

- `Unauthorized` or missing persona: inspect the backend
  `VendorVerificationPersonaSeeder` and `VendorDatabaseSeeder` wiring, rerun
  the idempotent persona seeder, verify the expected database state, and only
  then retry authentication. Do not conclude that a canonical persona is
  unavailable from the frontend response alone.
- Store-type selector says defaults are being configured: run
  `vendor:ensure-onboarding-bootstrap`; do not bypass the fail-closed rule or
  insert ad hoc store types from the browser.
- Hostname does not resolve: stop and ask the user to add the approved
  `/etc/hosts` mapping; do not silently substitute an IP or a different domain.
- Vendor page is unavailable: verify the vendor dev server on port 3001 and
  the FrankenPHP API on port 8081 before changing application code. For
  `ERR_CONNECTION_REFUSED`, follow the fresh-tab/error-interstitial recovery
  above, inspect the package-script terminal output, and retry once before
  recording a limitation.
- A queued import never progresses: start the queue service, then repeat the
  import-specific check; ordinary browser validation does not require it.
- A previous Next dev process owns `.next` files: treat stale generated output
  as an environment issue, not as proof of a product regression; use the
  generated-cache recovery guidance below.

## Selection Rule
- Use seeded personas for common flows:
  - store prerequisite
  - post-store onboarding
  - category-authorized product authoring
- Use ephemeral fixtures for uncommon or highly specific edge cases:
  - one-off data corruption scenarios
  - temporary migration/backfill validation
  - unusual authorization combinations not meant to persist

## Relationship To Static Checks
- Static checks remain useful:
  - `bunx tsc --noEmit`
  - `bunx eslint ...`
- But runtime-sensitive vendor tasks should not be considered fully verified until local browser behavior is checked when feasible.

## Hidden Error Reveal Rule
- Apply the global hidden-error rule here too.
- For vendor routes, the most useful boundary logs are usually:
  - route page bootstrap
  - server action or fetch wrapper
  - route-local error boundary
- Prefer logs that include:
  - route identifier
  - entity uuid/slug if relevant
  - whether each bootstrap payload resolved or returned an envelope error
  - schema/contract name when relevant
  - failing issue path and expected vs received type when validation fails
  - compact payload slice instead of an undifferentiated whole-response dump
  - error digest/message/stack where available
- Then reload once and use the vendor dev-server terminal output as the primary signal.

## Related UI Guidance
- For vendor/admin UI work that benefits from `shadcn` registry discovery or canonical pattern lookup, see:
  - `$BRAIN/RUNBOOKS/vendor-shadcn-mcp-runbook.md`

## Generated Cache Recovery
- If stale Next-generated artifacts in `.next/` block verification, type generation, or route typing, it is safe to remove them.
- `.next/` is generated output, not source-of-truth application code.
- Prefer the smallest recovery first when practical:
  - remove the specific stale generated file if one path is clearly at fault
  - rerun `bunx next typegen .` to regenerate route metadata
- If the generated state is broadly inconsistent, deleting `.next/` and rerunning the relevant Next command is acceptable.
- Do not treat `.next/` cleanup as a product fix; treat it as verification-environment recovery.
