# Domain
Spring Boot Admin Vendor Migration

## Summary
Bazarify can migrate to Spring Boot incrementally, but the safe transition shape is module-by-module with Laravel retained as the initial auth and behavioral authority. Admin/vendor surfaces are the preferred first slices because they are authenticated, bounded, and easier to route through a trusted internal contract than public consumer/mobile flows.

## Architectural Invariant
- During migration, backend-owned domain rules remain authoritative and must not fragment between Laravel and Spring.
- Shared Redis usage does not authorize shared session interoperability between Laravel and Spring.
- Cross-stack trust must use an explicit identity contract, not framework-internal session storage assumptions.
- Contract parity remains mandatory:
  - preserve canonical `data + metaData` response envelope semantics
  - preserve field-keyed validation errors
  - preserve store/product ownership and authorization behavior
- The first Spring slices should prefer authenticated vendor/admin modules before auth-platform replacement or public consumer/mobile routes.

## Common Failure Modes
- Treating Redis as a cross-framework auth layer because both stacks can store sessions there.
- Letting Spring and Laravel become competing authorities for vendor/store/product rules during transition.
- Migrating write flows before read-contract parity is proven.
- Rewriting contracts while also rewriting platform, making regressions hard to isolate.
- Trying to move auth too early and expanding the blast radius of the first slice.

## Recommended Migration Shape
- Keep Laravel as login/session authority initially.
- Introduce a trusted internal identity contract for Spring-owned module requests.
  - Prefer a short-lived signed assertion or bearer token validated by Spring.
  - Include actor identity and authorization context needed for module decisions:
    - user id
    - store id when applicable
    - role/permission claims
    - issued-at and expiry
    - request correlation id
- Keep the current database/schema as the first persistence authority unless a later slice justifies divergence.
- Start with admin/vendor module reads, then controlled mutations, then async jobs, then any auth-platform review.

## Phase 0 Contract Direction
- Preferred trust mechanism:
  - one short-lived signed internal JWT per request
- Preferred transport:
  - a trusted internal header carrying a bearer token value
  - recommended form: `X-Bazzarify-Internal-Auth: Bearer <jwt>`
- Spring responsibilities:
  - validate signature
  - validate issuer and audience
  - validate `iat` and `exp`
  - reject requests missing required actor/scope claims
- Recommended claims:
  - `sub`
  - `jti`
  - `iss`
  - `aud`
  - `iat`
  - `exp`
  - `roles`
  - `permissions` when needed for admin cases
  - `store_uuid` for vendor-scoped product behavior
  - `user_type`
  - `trace_id`
- Transition rule:
  - Laravel or the trusted vendor server boundary may issue the internal assertion during migration
  - browsers must not mint or supply this assertion directly
  - do not forward raw Laravel session internals to Spring

## First Slice Recommendation
- Preferred first Spring slice:
  - vendor/admin `ProductManagement` read endpoints and category/product authoring-context reads
- Acceptable narrower pilot:
  - admin store-onboarding reads
  - admin/vendor marketing reads
- Defer:
  - auth-platform rewrite
  - public consumer/mobile surfaces
  - shared-session interoperability experiments

## First Read Slice Inventory
- `GET /product-management/products`
- `GET /product-management/products/{uuid}`
- `GET /product-management/products/{uuid}/edit`
- `GET /product-management/categories/assigned`
- `GET /product-management/categories/{uuid}/view-parent-recursive`
- `GET /product-management/categories/{uuid}/specifications`
- Keep out of the first slice:
  - product create/update/delete
  - category create/update
  - imports and queue-backed flows
  - image mutation flows
  - global admin specification/attribute CRUD

## Current Bazarify Anchors
- Laravel auth/runtime authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/composer.json`
  - `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`
- Vendor/admin route surfaces:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/api.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- Canonical contract envelope:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- Vendor frontend auth boundary:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`
- Ownership invariants:
  - `/Users/apache/techbizz/bazarify-ai-ws/KNOWLEDGE/distilled/vendor-store-and-product-ownership.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/KNOWLEDGE/distilled/api-contracts-and-canonicalization.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/KNOWLEDGE/distilled/auth-and-session-lifecycle.md`

## Source References
- `REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-analysis.md`
- `REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-plan.md`
- `REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-analysis.md`
- `REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-plan.md`
- `KNOWLEDGE/distilled/api-contracts-and-canonicalization.md`
- `KNOWLEDGE/distilled/auth-and-session-lifecycle.md`
- `KNOWLEDGE/distilled/vendor-store-and-product-ownership.md`
- `KNOWLEDGE/INVARIANTS.md`
- `MAP/behavior-map.md`
- Spring Boot system requirements:
  - `https://docs.spring.io/spring-boot/system-requirements.html`
- Spring Boot virtual threads:
  - `https://docs.spring.io/spring-boot/reference/features/spring-application.html#features.spring-application.virtual-threads`
- Spring Security bearer token resolution:
  - `https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/bearer-tokens.html`
- Spring Security custom JWT resource server:
  - `https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html`
- Spring Session Redis:
  - `https://docs.spring.io/spring-session/reference/3.5/configuration/redis.html`
- Laravel Sanctum:
  - `https://laravel.com/docs/12.x/sanctum`
- Laravel session:
  - `https://laravel.com/docs/12.x/session`
- Laravel Octane:
  - `https://laravel.com/docs/12.x/octane`
