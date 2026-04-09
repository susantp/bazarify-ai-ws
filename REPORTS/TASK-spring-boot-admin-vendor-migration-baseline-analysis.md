# Problem Statement
The workspace needs a governed, fact-checked migration baseline for a long-run Spring Boot transition focused on admin/vendor backend surfaces first. The baseline must respect current Bazarify invariants, confirm the actual backend shape, and prevent a brittle transition design based on Redis session sharing between Laravel and Spring.

## Confirmed Facts
- The current backend is a Laravel 12 + PHP 8.4 application using Laravel Octane and Sanctum, with the dependency set declared in `/Users/apache/techbizz/bazzarify-docker/src/backend/composer.json`.
- The current development backend runs through FrankenPHP with Octane via `php artisan octane:frankenphp` and is explicitly configured with `--workers=1` in `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`.
- The same compose file also runs a separate `queue-worker` service with Redis-backed queue processing.
- The backend codebase is already modularized into `AuthManagement`, `Consumer`, `Core`, `Marketing`, `OrderManagement`, `ProductManagement`, and `Vendor` under `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules`.
- The backend surface is material rather than thin: the repository currently contains about 1,035 PHP files, 58 controller files, 26 Form Request files, and 56 test files under the backend tree.
- Vendor and product-management routes are authenticated through Sanctum middleware today:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/api.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- Vendor frontend server actions currently depend on backend bearer authentication through `authAxiosInstance()` in `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`.
- Canonical API response shape remains `data + metaData` via:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- Distilled workspace knowledge already makes backend contracts, auth lifecycle, and vendor product/store ownership authoritative:
  - `MEMORY/distilled/api-contracts-and-canonicalization.md`
  - `MEMORY/distilled/auth-and-session-lifecycle.md`
  - `MEMORY/distilled/vendor-store-and-product-ownership.md`
- Spring Boot official docs currently show stable `4.0.5`, requiring at least Java 17 and supporting up to Java 26.
- Spring Boot official docs explicitly support virtual threads and say they require Java 21 or later, recommending Java 24+ for the best experience.
- Spring Security official docs support bearer-token validation from a custom header.
- Laravel Sanctum official docs state its SPA/session mode relies on Laravel's built-in cookie-based session authentication, not token-free Redis session interoperability with another framework.
- Laravel session docs confirm Redis is only one possible backing store; Redis usage alone does not imply cross-framework session compatibility.
- Spring Session Redis docs describe Spring-owned repository implementations and key/index behavior, which is structurally different from Laravel session handling.

## Assumptions
- The user wants to keep Laravel as the behavioral authority during the first migration slices rather than freeze feature delivery for a big-bang rewrite.
- The first migration slices should target authenticated admin/vendor surfaces, not public consumer/mobile flows.
- The immediate deliverable is architecture and planning memory, not code changes in sibling application repositories.

## Root Cause Analysis
- The original migration idea mixed two separate concerns:
  - long-run platform direction toward Spring Boot
  - short-run interoperability assumptions around shared Redis sessions
- The current backend is not a small CRUD service that can be swapped by re-installing equivalent framework packages. A large share of the effort sits in preserving Bazarify-specific behavior:
  - contract envelope semantics
  - field-keyed validation behavior
  - Sanctum/bearer/session auth boundaries
  - vendor/store/product authorization
  - queue and transactional side effects
- Shared Redis usage is an implementation coincidence, not an identity contract. Relying on Laravel session internals from Spring would couple the migration to framework-specific storage formats instead of creating an explicit trust boundary.

## Affected Modules
- Brain workspace:
  - `TASK.md`
  - `MEMORY/distilled/**`
  - `MEMORY/change-log.md`
  - `REPORTS/**`
- Sibling backend references used for analysis:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`
- Sibling frontend references used for analysis:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts`

## Solution Strategy
- Persist a separate distilled migration note focused on Spring Boot modular migration for admin/vendor surfaces.
- Record the explicit transition rule: no shared Laravel Redis session assumption; use an explicit internal identity contract instead.
- Define a first migration order that starts with authenticated vendor/admin modules before any auth-platform rewrite.
- Keep contract parity and backend-owned domain rules as the primary migration constraint.

## Side Effects
- Future migration work will have a stable architectural reference instead of re-litigating the auth/session approach in each slice.
- The brain will now favor explicit cross-stack identity assertions over Redis session interoperability.
- This direction increases up-front architecture discipline but lowers migration ambiguity and rollback risk.

## Verification Steps
- Read the required workspace bootstrap files from `AGENTS.md`.
- Inspect current backend compose/runtime, module layout, route files, response envelope classes, and vendor auth client code.
- Verify Spring Boot, Spring Security, Spring Session Redis, Laravel Sanctum, Laravel session, and Laravel Octane facts from official documentation.
