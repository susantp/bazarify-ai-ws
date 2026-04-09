# Problem Statement
Define the governed migration plan for moving Bazarify admin/vendor backend capability toward Spring Boot without breaking current auth, contract, or ownership invariants.

## Confirmed Facts
- Admin/vendor routes are already bounded behind authenticated server-side flows.
- Vendor product/store ownership is already governed as backend-owned and store-scoped.
- Vendor frontend actions are contract-sensitive but narrower in actor scope than consumer/mobile surfaces.
- Spring Security can validate bearer tokens from custom headers, which makes an internal proxy/gateway identity contract viable.

## Assumptions
- The migration will initially reuse the current database/schema rather than redesign data and platform at the same time.
- The team can introduce a trusted internal routing boundary between the vendor/admin frontend and the active backend owner for a module.

## Root Cause Analysis
- The riskiest migration failure modes are:
  - drifting API envelope or validation behavior
  - splitting backend-owned domain rules between Laravel and Spring
  - inventing implicit auth/session coupling between frameworks

## Affected Modules
- Admin/vendor route ownership in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/api.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- Vendor proxy/auth client:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`

## Solution Strategy
- Phase 0: Migration foundation
  - Keep Laravel as login/session authority.
  - Define an internal identity contract for Spring-owned module requests.
  - Preserve `data + metaData` response envelope semantics and field-keyed validation errors.
  - Keep the shared database/schema as the initial persistence model.
- Phase 1: First Spring slice
  - Migrate a bounded vendor/admin read-heavy surface first.
  - Preferred first slice: vendor/admin `ProductManagement` read endpoints and authoring-context reads.
  - Secondary option: `Marketing` or store-onboarding admin reads if the team wants an even narrower pilot.
- Phase 2: Controlled mutations
  - Migrate the corresponding write flows only after read contract parity is proven.
  - Keep backend-owned authorization and store/category invariants explicit in Spring services.
- Phase 3: Async jobs and operational parity
  - Move queue-backed or long-running work for already-migrated modules once request/response parity is stable.
- Phase 4: Auth platform review
  - Re-evaluate whether auth should remain Laravel-owned long-term or become its own Spring migration program.

## Side Effects
- Spring slices will be forced to mirror Laravel behavior closely at first instead of redesigning contracts opportunistically.
- Some framework batteries may stay in Laravel longer than the migrated business modules; that is acceptable during transition.

## Verification Steps
- For each future slice, verify:
  - route ownership
  - auth trust path
  - contract parity
  - validation parity
  - authorization parity
  - transactional side effects
  - rollback path back to Laravel ownership
