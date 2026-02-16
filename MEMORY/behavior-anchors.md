# Behavior Anchors (Baseline)

Last initialized: 2026-02-16

## Canonical Response Envelope
- Backend canonical envelope uses `ResponseDTO` with:
  - `data: { message, payload }`
  - `metaData: { error, executionTime, errorCode }`
- Success baseline from backend helpers:
  - `metaData.error` empty string
  - `metaData.errorCode` semantic success code (`20000`) at DTO-level
- Consumer BFF mirrors into edge responses and validates upstream envelopes with Zod before returning.

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/DataDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/schemas/ApiResponseSchema.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/jsonResponse.utils.ts`

## Auth Authority And Propagation
- Authority: backend Sanctum token.
- Mobile -> Consumer: `x-api-token` header.
- Consumer/Vendor -> API: `Authorization: Bearer <token>`.
- Vendor session authority: encrypted httpOnly `session` cookie containing token + user UUID.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/user/route.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`

## Route Namespace Contracts
- Backend auth: `/api/v1/auth/*` and `/api/v1/auth/vendor/*`.
- Backend consumer: `/api/v1/consumers/*`.
- Backend product management: `/api/v1/product-management/*`.
- Backend order management: `/api/v1/order-management/*`.
- Backend marketing: `/api/v1/marketing/*`.
- Backend vendor: `/api/v1/vendor/*`.

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/*/app/Providers/RouteServiceProvider.php`

## Communication Path Anchors
- Mobile talks to Consumer BFF paths (`/api/v1/...`) configured through Expo app config.
- Consumer BFF proxies to backend module routes and validates contracts at edge.
- Vendor server actions call backend with Bearer token from encrypted session cookie.
- Vendor caches authenticated user context in Redis using prefixed keys.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/configs/app.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/**/route.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/data/lib/auth-lib.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/domain/actions/actionRedis.ts`

## Drift-Sensitive Legacy Risks (Observed)
- Hardcoded bearer token default in consumer axios defaults.
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`
- Local-environment credential override in backend credential login controller.
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/CredentialsLoginController.php`

These are treated as high-risk anchors: changes here require explicit behavioral verification.

## Cart Merge Identity Canonicalization (2026-02-16)
- Cart line merge now uses canonical variant UUID extraction across accepted DTO shapes.
- Canonical extractor reads variant UUID from either:
  - `variant_attributes.uuid` (add DTO shape), or
  - `variant_attrs.uuid` (update DTO shape).
- Merge equality invariant in cart service:
  - product UUID equality, and
  - canonical variant UUID equality (null-safe).

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CartMergeIdentityTest.php`

## Container Command Runbook (2026-02-16)
- Backend PHP commands are executed inside infra container, not host shell.
- Preferred execution root:
  - `cd /Users/apache/techbizz/bazzarify-docker/src/backend`
- Preferred test command:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test --filter=<TestName> --compact`
- Preferred formatter command:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp vendor/bin/pint --dirty --format agent`
- Core API runtime is FrankenPHP Octane.
- After backend PHP code/config changes, run Octane reload inside container:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan octane:reload`
- Reason: host environment may not have `php`; runtime authority is containerized infra.

## Frontend/Mobile Command Runbook (Consumer/Vendor/App) (2026-02-16)
- `consumer`, `vendor`, and `app` (`mobile`) use Bun as default package manager/runtime.
- Evidence anchors:
  - `/Users/apache/techbizz/bazzarify-consumer/bun.lock`
  - `/Users/apache/techbizz/bazzarify-vendor/bun.lock`
  - `/Users/apache/techbizz/bazzarify-app/bun.lock`
- Preferred execution roots:
  - `cd /Users/apache/techbizz/bazzarify-consumer`
  - `cd /Users/apache/techbizz/bazzarify-vendor`
  - `cd /Users/apache/techbizz/bazzarify-app`
- Preferred command pattern:
  - `bun install`
  - `bun run <script>`
- Do not default to `npm` for these repos unless explicitly required by a task constraint.

## Delivery Destination Canonicalization (2026-02-17)
- Order placement destination is canonicalized in core API before persistence.
- Core API supports three input modes for destination normalization:
  - saved address (`saved_address_id`)
  - typed destination fields
  - map destination fields (lat/lng + address text)
- Persistence invariant:
  - operational relational address in `order_addresses`
  - immutable snapshot copy in `orders.shipping_information`
  - both are identical at order creation time.

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Order/DeliveryDestinationData.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/DeliveryDestinationNormalizer.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Order/PlaceOrderRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderAddress.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/DeliveryDestinationNormalizerTest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php`

## Mobile AuthGuard Route-Scope (2026-02-17)
- Mobile `AuthGuard` guest redirect must be route-scoped.
- `!requireAuth && token` redirect to `/account/profile` is valid only when active pathname is within guest base path.
- Guard must not preempt in-flight navigation to account routes from cart/order flows.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/_layout.tsx`
