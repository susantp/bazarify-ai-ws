# Behavior Anchors (Baseline)

Last initialized: 2026-02-16

## Canonical Response Envelope
- Backend canonical envelope uses `ResponseDTO` with:
  - `data: { message, payload }`
  - `metaData: { error, executionTime, errorCode }`
- Success baseline from backend helpers:
  - `metaData.error` empty string
  - `metaData.errorCode` semantic success code (`20000`) at DTO-level
- Classification rule:
  - success/failure is determined from canonical metadata values, not from the presence of `metaData`
  - client helpers that extract remote error feedback must return no error for success envelopes with `metaData.error = ""`
- Consumer BFF mirrors into edge responses and validates upstream envelopes with Zod before returning.

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/DataDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/schemas/ApiResponseSchema.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/jsonResponse.utils.ts`

## Domain Error Ownership Rule (2026-04-09)
- Business failures are defined by domain/application-owned error types.
- Controllers, exception handlers, BFF route handlers, fetch helpers, and other framework edges may only translate those errors into transport-native responses.
- Framework-native exceptions may still represent infrastructure/runtime faults, but they must not become the canonical source of business semantics.
- Practical intent:
  - domain decides what failed
  - transport decides how that failure is expressed on the wire or UI surface

Anchor files:
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`

## Module-First Hierarchical Packaging (2026-04-09)
- Organize code first by module/feature ownership, then by architectural layer, then by responsibility cluster within that layer.
- Do not let technical folders become flat dumping grounds.
- Example preferred shape:
  - `modules/<feature>/domain`
  - `modules/<feature>/application`
  - `modules/<feature>/interfaces/http`
  - `modules/<feature>/infrastructure/persistence/entity`
  - `modules/<feature>/infrastructure/persistence/repository`
  - `modules/<feature>/infrastructure/persistence/adapter`
  - `modules/<feature>/infrastructure/persistence/bootstrap`
- Equivalent structure should be applied in non-Java repos using the local language/framework conventions, while preserving the same ownership hierarchy.

Anchor files:
- `/Users/apache/techbizz/bazarify-backend/src/main/java/com/techbizz/bazarify/modules/productmanagement/`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`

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

## Search-First Selection Surfaces (2026-04-09)
- Large authenticated selection surfaces should load current selections first and fetch additional options incrementally.
- Do not preload large option universes into initial server render just to support local filtering.
- Discovery state (search results / paginated options) must remain separate from selected-state ownership so chosen items stay visible even when not present in the current result page.

Anchor files:
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/settings/store-onboarding/page.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts`

## Backend-Owned Toggle Explanation Rule (2026-04-09)
- Non-obvious vendor/admin controls should explain the boundary between actor intent and backend authority at the point of use.
- Canonical explanation shape:
  - what the actor controls manually
  - what backend still derives or enforces
- Variant availability anchor:
  - vendor controls `available`
  - backend computes `available_to_sell` from availability, stock, and reservations
  - a raw `Availability` switch alone is semantically incomplete

Anchor files:
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`

## Eloquent Column vs Appended Attribute Boundary (2026-04-12)
- Eloquent model constants are not all physical columns.
- `COL_*` constants represent database columns.
- `ATTR_*` constants may represent derived/appended/accessor-backed values that exist only after model hydration or explicit projection.
- Query builders must not place appended/accessor attributes into SQL `select(...)` clauses unless the query defines a real alias for that field.
- Canonical anchor:
  - `Variant::ATTR_AVAILABLE_TO_SELL` is an accessor/appended attribute, not a `variants.available_to_sell` column
  - selecting it directly causes SQL errors on real databases

Anchor files:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php`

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
- Status: superseded by split guest/app root tree structure (kept as fallback legacy guard rule only).

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guest/_layout.tsx`

## Mobile Auth Architecture Classification (2026-02-17)
- Current mobile auth/navigation pattern is reactive post-mount layout guards (`useFocusEffect` + `router.replace`), not conditional auth-tree mounting.
- Flicker risk anchor: guard currently resets render gate on each focus cycle before async token resolution.
- Recommended target anchor: root-level auth-resolution gate should become primary control; layout guards remain fallback checks during migration.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-auth-flow-architecture-profile-flicker.md`

## Mobile Centralized Auth Resolution (2026-02-17)
- Mobile auth eligibility is now centrally resolved into `authStatus` (`unknown|authenticated|guest`) during bootstrap.
- Root providers hold a single global loader while auth status is unknown; tab/stack trees are not rendered during unknown state.
- Layout `AuthGuard` now consumes centralized auth status and no longer reads SecureStore or resets render state on every focus.
- Segment-scoped guest redirect behavior remains enforced as fallback policy.
- Post-auth navigation to protected routes is root-transition driven (after tree activation), not directly triggered in login/register handlers.
- UI component auth decisions (CTA visibility and protected action routing) are driven by centralized auth state and no longer rely on component-level SecureStore checks.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authStatusAtom.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`

## Mobile Split Guest/App Roots (2026-02-17)
- Route tree is structurally split into top-level `(guest)` and `(app)` groups.
- Root app layout mounts only one auth tree based on centralized auth status.
- Guest/account/cart are no longer sibling tabs in one tree; auth transition behavior is structural tree swap.
- Core providers no longer perform auth-transition `router.replace` for primary flow control.
- App root switching uses separate navigator components for auth domains; it does not conditionally swap screens inside one persistent stack.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(app)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guest/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(app)/(tabs)/account/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(app)/(tabs)/cart/_layout.tsx`

## Mobile Structural Auth Ownership Completion (2026-02-17)
- Mobile auth-domain normalization no longer uses non-root `router.replace` in unauthorized/logout paths.
- Unauthorized handling now clears auth session state (storage + auth atoms) and relies on root auth tree remount.
- Legacy `AuthGuard` redirect authority is retired (inert wrapper).
- Root auth tree selection (`(app)` vs `(guest)`) remains sole auth-domain navigation authority.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`

## Mobile Auth Transition Resolver Authority (2026-02-17)
- Auth transition navigation now has a single authority: `AuthTransitionResolver`.
- Resolver runs after bootstrap readiness and only on real status transitions (not initial unknown hydration).
- Transition behavior:
  - `guest -> authenticated`: consume redirect intent, validate non-guest path, fallback `/account/profile`.
  - `authenticated -> guest`: route to `/guest/guestAccountIndex`.
- Non-resolver layers must not navigate due to auth state changes.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts`

## Mobile Public-Shell Auth Entry Model (2026-03-10)
- Mobile capability structure is now effectively two-domain:
  - `/(public)` for always-mounted public capability
  - `/(private)` for authenticated-only capability
- Auth-entry screens (`login`, `register`, password reset) are mounted inside the public shell under `/auth/*`.
- Guest state still exists in auth lifecycle (`authStatus = guest`), but it is not modeled as a third capability domain.
- Public auth-entry screens must redirect away when `authStatus = authenticated`.
- Protected intent handoff still lands in auth-entry flow first, then resolver-owned transition completes authenticated navigation after login.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/app/(public)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/login.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/PublicAuthEntryBoundary.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`

## Expo Router Mountable Auth Group Rule (2026-02-17)
- Route group must directly own its navigator (`_layout.tsx`) and route files to be mountable from root `Stack.Screen name="(<group>)"`.
- Extra nested subfolder under a route group (for the same logical auth tree) can break root auth-tree mounting and produce route-name mismatch warnings.

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`

## Root Route Ownership Anchor (2026-02-17)
- Root `/` must be explicitly owned by `/Users/apache/techbizz/bazzarify-app/app/index.tsx` redirect logic.
- Auth tree split requires canonical entry redirect to avoid implicit root/default route competition.

## Mobile OAuth Redirect + Resolver Ownership (2026-02-18)
- OAuth redirect URI generation in mobile uses AuthSession redirect URI builder with runtime app scheme and non-screen callback path.
- OAuth token extraction accepts either `result.params` or callback URL query params.
- Root index route is auth-neutral loader-only; it does not perform auth-based redirects.
- Auth transition navigation remains exclusive to `AuthTransitionResolver`.
- Guest path classification for redirect-intent filtering uses route-group semantics (`/(guest)` and `/(guest)/*`).

Anchor files:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts`
- `/Users/apache/techbizz/bazzarify-app/app/index.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`

## OAuth Return Data-Only Cross-Repo Contract (2026-02-18)
- Consumer OAuth return endpoints now emit app-scheme callback URI that is non-route (`bazzarify://oauth-native-callback`), aligned with mobile AuthSession callback URI.
- Consumer no longer emits `bazzarify://guest/login` in OAuth return flow.
- OAuth completion remains resolver-owned for final auth-domain landing; callback URL is treated as transport payload entry, not auth-screen route destination.

Anchor files:
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/redirect/route.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`

## Transport -> Domain Normalization Ownership (2026-02-18)
External transport data must be converted into domain-safe structures before entering business logic.
Auth state mutations may only consume normalized domain values, never raw URL or request params.

## Capability-Based Route Ownership (2026-02-18)
- Mobile route ownership is capability-scoped by route groups:
  - `/(public)` for public browsing
  - `/(private)` for authenticated-only sensitive flows
  - `/(guest)` for auth-entry flows
- Core provider mount policy:
  - always mount public
  - mount private only when authenticated
  - mount guest only when guest
- Resolver guest default landing points to public home, not guest account entry.

## Store-Category-Product Foundation Anchors (Phase A, 2026-02-22)
- Additive schema anchors:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_22_120000_add_store_and_leaf_category_to_products_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2026_02_22_120100_create_store_categories_table.php`
- Backfill authority anchor:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Console/BackfillStoreCategoryProductFoundation.php`
- Command registration anchor:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Providers/VendorServiceProvider.php`
- Runtime report anchor (sample run):
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/storage/app/reports/store-category-product-foundation-backfill-report-20260223-000620.json`

## Store-Category-Product Enforcement Anchors (Phase 2, 2026-02-23)
- Product policy authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Providers/ProductManagementServiceProvider.php`
- Product controller policy usage + vendor scope:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`
- Vendor assigned category tree endpoint:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php`
- Admin store-category assignment endpoints:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/store.php`
- Product ownership field persistence anchors:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductCreateData.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductUpdateData.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- Exception envelope auth-deny mapping anchor:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/bootstrap/app.php`
- Vendor UI category endpoint anchor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/category.ts`

## Product SKU Hard Enforcement Anchors (Phase 3, 2026-02-22)
- Store counter + store-scoped unique migration:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_23_030000_create_store_product_sku_counters_and_store_scoped_sku_unique.php`
- SKU allocator authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/StoreProductSkuAllocator.php`
- Product create SKU resolution authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- Store-scoped create request uniqueness:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`

## Product SKU Global Correction Anchors (2026-02-22)
- Global uniqueness corrective migration:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_23_040000_correct_product_sku_to_global_unique.php`
- Global allocator authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/GlobalProductSkuAllocator.php`
- Product create global uniqueness validation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- Product create global SKU assignment:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
