Workspace path authority: `CORE/SOURCE_OF_TRUTH.md`. Current repositories live under `/Users/apache/techbizz/bazzarify`; historical evidence may retain the old roots and is not an operational path authority. See `REPORTS/TASK-workspace-layout-migration-implementation.md` for the migration checkpoint and rollback mapping.

# Behavior Map

Last initialized: 2026-02-16
Last merged: 2026-04-24 (absorbed `MEMORY/behavior-anchors.md`; shape retained as "file pattern -> behavior to verify"; every anchor preserved; overlapping entries deduplicated into the same section).

## Auth Boundary Behavior

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/**`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/utils/axios.util.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/lib/utils.session.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/lib/utils.axios.ts`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/AuthManagement/**`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/user/route.ts`

Behavior to verify:
- Token source and propagation headers (Sanctum is authority).
  - `Mobile -> Consumer` uses `x-api-token`.
  - `Consumer / Vendor -> API` uses `Authorization: Bearer <token>`.
  - Vendor session authority is an encrypted httpOnly `session` cookie containing token + user UUID.
- Auth middleware access level.
- Unauthorized handling and redirect / session clear semantics.
- Vendor selected workspace is stored server-side and forwarded as `X-Bazarify-Tenant` only for tenant routes; backend membership and store validation remains authoritative. Sidebar switching immediately refreshes the current server-rendered workspace/dashboard and preserves the choice on a fresh request; the initial workspace chooser redirects into the dashboard. Platform and buyer routes use explicit non-tenant contexts. Slice C proof: `REPORTS/TASK-multi-tenant-slice-c-verification.md`; Slice G Browser proof: `REPORTS/TASK-multi-tenant-slice-g-verification.md`.
- Tenant-host routing: the vendor resolves the selected workspace from the request host using the backend-provided active domain list and forwards that host as `X-Bazarify-Tenant-Host`; the backend resolves exact active, verified domain records and still requires active membership. The backend API host remains the configured internal/API route host. Slice F proof: `REPORTS/TASK-multi-tenant-slice-f-verification.md`.
- Application-role subdomains are not tenant identifiers: `vendor.*` serves the Vendor app and `admin.*` serves the Admin app. Both are neutral hosts, so tenant selection remains an explicit membership-authorized choice; even a conflicting session `domains[]` entry cannot make either app host resolve a tenant. Tenant-host selection still requires an exact active, verified registered tenant domain. Slice E proof: `REPORTS/TASK-tenant-store-commerce-operations-verification.md`.

## Consumer Domain API Surface

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/consumers/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Consumer/routes/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Consumer/app/Http/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/routes/api.php`

Behavior to verify:
- Response payload shape for home / search / product / vendor / cart / order endpoints.
- Cart / order side effects and status ordering.
- Protected route token requirements.

## Tenant Store Commerce — Store Assignment and Order Attribution (2026-09-28)

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Tenancy/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/**`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/auth/**`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/order.management/**`

Behavior to preserve:
- Tenant owns stores; `assigned_vendor_user_uuid` is the current vendor assignment authority and assignment events are audit history. Operator assignment remains a separate operator-to-store authority.
- A vendor's product-author UUID captured on an order item is immutable audit provenance. It does not establish current vendor access or seller authority. `store_uuid` scopes seller and operational actions. Do not project the creator as `vendor`, add an OrderItem `vendor()` relation, or substitute the store's current assignee for historical product authorship.
- Solo onboarding, tenant membership validation, tenant-created unassigned stores, vendor acceptance/reassignment, store categories and onboarding readiness remain aligned across backend and vendor API/UI.
- COD refunds are scoped to a specific order item and its store allocation. A vendor may request only for an assigned store; tenant authority decides and confirms returned cash. Refunded quantity and buyer-facing payment state change only after return evidence is confirmed. Buyer projections omit staff decision and receipt evidence; COD is the only operational collection/refund method.
- Delivery is represented by tenant/store-scoped delivery units and append-only events beneath the buyer order. Store policy selects vendor-managed or tenant-managed assignment; tenant runs can group authorized stores without crossing tenant boundaries. Preparation, hand-off, delivery assignment, and buyer per-store tracking remain distinct. COD remains the only operational payment method; delivery does not imply online collection or settlement.

Evidence: `REPORTS/TASK-tenant-store-commerce-operations-implementation.md` and `REPORTS/TASK-tenant-store-commerce-operations-verification.md`.

## Vendor / Admin API Surface

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/**/routes/**`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/**/actions/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Marketing/**`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/**`

Behavior to verify:
- Namespace / path alignment (`/product-management`, `/marketing`, `/order-management`, `/vendor`).
- RBAC / auth middleware constraints.
- Data management semantics for products / categories / orders / sliders / store.

## Administrator Ticket Review Boundary (2026-09-19)

Intent:
- Decouple administrator review work from product create/edit/publish screens
  so product review is the first reusable ticket type and future admin work
  can share search, filters, assignment, urgency, status, and comments.

Must preserve:
- Vendor review submission creates or reopens one active `product_review`
  ticket for the draft subject and never publishes a product.
- Ticket status transitions project only supported review state back to the
  draft; publication remains a separate authorized operation.
- Ticket reads and mutations remain administrator-only, while vendor draft
  submission stays store- and author-scoped.
- The legacy `product_draft_reviews` table is not used by runtime code. Its
  migration history remains replayable, and the live table is renamed with a
  guarded reversible migration to `DEPRECATED_product_draft_reviews`.

Implementation:
- Backend ticket module: `/Users/apache/techbizz/bazzarify/src/backend/Modules/AdminWorkflow/**`
- Product-draft adapter: `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Listeners/ProjectAdminTicketStatusToProductDraft.php`
- Vendor queue/detail: `/Users/apache/techbizz/bazzarify/src/vendor/src/app/(auth)/products/reviews/**` and `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/admin/workflow/**`

Proof:
- Backend commit `6b79e6e` and vendor commit `b107a91` are pushed on
  `codex/product-authoring-resumable-mutation-p2`.
- Full Pint and PHPStan pass; focused ticket/draft/workflow tests pass at
  7 tests / 51 assertions; vendor type-check, lint, format, and production
  build pass.
- In-app Browser verifies the administrator queue and ticket detail surface
  with no console errors; the temporary fixture was removed after verification.

## Product Authoring Resume and Publication Boundary (2026-09-21)

Intent:
- Keep private create/edit drafts resumable while separating administrator
  review approval from the final public publication action.

Must preserve:
- Edit approval updates the existing product identity through the common
  finalizer and leaves the resulting product `PENDING`.
- The vendor draft index returns the owner's active edit draft, target product,
  current step, and saved payload so a resumed edit can reopen its last step.
- Only administrators see and can invoke `PENDING -> ACTIVE` Publish; the
  generic status route cannot bypass the dedicated publication endpoint.
- Review, create/edit, and publication remain separate boundaries. No
  standalone state-machine framework is introduced.

Implementation:
- Backend edit regression:
  `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductDraftControllerTest.php`
- Vendor publication action/view:
  `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/actions/product.ts`
  and `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/components/client/product/ProductInspectionView.tsx`

Proof:
- Backend `d2303af`/`22f5f28` and vendor `bed070a` are pushed on
  `codex/product-authoring-resumable-mutation-p2`; the verified phase is merged
  into backend story `product-authoring-pluggable-families/main` at `2a85bcf`
  and vendor story `product-authoring-pluggable-families` at `9df96cb`.
- ProductManagement passed 164 tests / 731 assertions; vendor TypeScript,
  ESLint, Prettier, and production build passed.
- In-app Browser verified admin publication success and non-admin Publish
  hiding. The edit UI advanced through Steps 1–4 and backend resume/index
  assertions passed. A fresh second Browser tab reopened the exact edit URL
  after hydration and showed Step 2 current, the saved setup summary, `Step 2
  of 5 · 1 completed · 4 remaining`, and `Draft resumed`; console errors were
  zero after the check.
- After story-branch merge, ProductManagement passed 164 tests / 731
  assertions; Pint passed 667 files; PHPStan reported no errors; and vendor
  TypeScript, ESLint, Prettier, and production build passed before the approved
  release promotion below.
- The approved release promotion is complete: backend `release-next` is at
  `c532c40` and vendor `release-next` is at `811550d`. Post-promotion backend
  tests (164 / 731) and vendor production build passed.

## Product Image Storage and Serving

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/backend/config/filesystems.php`
- `/Users/apache/techbizz/bazzarify/infra/docker-compose-dev.yaml`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/ui/ImageUploader.tsx`

Behavior to verify:
- `IMAGE_DRIVER` selects local versus remote image storage; local development uses local storage and production asset serving remains deployment-specific.
- Local Docker creates Laravel's `public/storage` link through a one-shot helper before FrankenPHP and queue startup.
- The serving process must not perform deployment-only initialization on every restart.
- Vendor “Image unavailable” indicates the preview request failed; verify the database image row, storage object, public URL, and HTTP content type separately.

## Vendor Onboarding State Machine

Intent:
- Make vendor onboarding lifecycle explicit, persisted, transactional, and configuration-independent across registration, verification, store setup, category readiness, and admin visibility.

Must preserve:
- The four canonical states are identity verification pending, store setup pending, remediation required, and ready.
- Replays remain idempotent: one onboarding attempt per phone/user, repeated store creation does not duplicate stores or transitions, and backfill reruns leave reconciled rows unchanged.
- Invalid or expired OTP attempts do not advance identity or onboarding state.
- Product authorization remains owned by runtime store-category assignments; onboarding readiness gates access but does not replace category authority.
- The canonical read projection is store.onboarding with uuid, state, next_action, and product_authoring_ready.
- Vendor session and admin user-detail payloads do not reintroduce removed category_count or top-level product_authoring_ready compatibility fields. Product-import target-store readiness is a separate contract.

Implementation:
- Backend state and transitions: /Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Models/VendorOnboarding.php and Modules/Vendor/app/Onboarding/Domain/States/*
- Coordination and projection: /Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Services/VendorOnboardingCoordinator.php
- Backfill: /Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Console/BackfillVendorOnboarding.php
- Vendor guards and schemas: /Users/apache/techbizz/bazzarify/src/vendor/src/modules/vendor/domain/storeRequirementNavigation.ts and src/modules/vendor/domain/schemas/store.ts
- Operational procedure: /Users/apache/techbizz/bazzarify/brain/RUNBOOKS/vendor-onboarding-state-machine.md

Proof:
- Backend branch commits a97a34e and 394b132; vendor branch commits 7e46ca6 and 65f011e.
- Focused backend verification passed: 11 tests and 85 assertions after compatibility removal.
- Backfill dry-run found zero anomalies; local apply created three rows and committed rerun reported three unchanged.
- PostgreSQL primary key, unique phone/user, status index, and user/store foreign-key constraints were verified.
- Phase roadmap and implementation/verification reports: KNOWLEDGE/distilled/vendor-onboarding-state-machine-roadmap.md and REPORTS/TASK-vendor-onboarding-phase5-backfill-verification.md.

## Route Namespace Contracts

Backend namespaces:
- `/api/v1/auth/*` and `/api/v1/auth/vendor/*`
- `/api/v1/consumers/*`
- `/api/v1/product-management/*`
- `/api/v1/order-management/*`
- `/api/v1/marketing/*`
- `/api/v1/vendor/*`

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/*/app/Providers/RouteServiceProvider.php`

## Response Envelope And DTO Contract

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/backend/app/DTOs/ResponseDTO.php`
- `/Users/apache/techbizz/bazzarify/src/backend/app/DTOs/DataDTO.php`
- `/Users/apache/techbizz/bazzarify/src/backend/app/DTOs/MetaDataDTO.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- `/Users/apache/techbizz/bazzarify/src/backend/app/Http/Middleware/MeasureExecutionTime.php`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/schemas/**`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/schemas/ApiResponseSchema.ts`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/utils/jsonResponse.utils.ts`

Behavior to verify:
- Canonical envelope shape: `data: { message, payload }`, `metaData: { error, executionTime, errorCode }`.
- Success baseline: `metaData.error = ""` (empty string); `metaData.errorCode = 20000` at DTO level.
- Classification rule: success / failure is determined from canonical metadata values, not from envelope existence. Client helpers that extract remote error feedback return no error for success envelopes with `metaData.error = ""`.
- Consumer BFF mirrors upstream envelopes into edge responses and validates with Zod before returning.
- Presence / shape of `data` and `metaData`.
- `metaData.error / errorCode` semantics.
- `executionTime` attachment behavior.

## Domain Error Ownership (2026-04-09)

Business failure semantics originate from domain / application-owned error types. Controllers, exception handlers, BFF route handlers, fetch helpers, and other framework edges translate those errors into transport-native responses only. Framework-native exceptions may still represent infrastructure / runtime faults but do not own business semantics.

Anchor files:
- `/Users/apache/techbizz/bazzarify/brain/KNOWLEDGE/INVARIANTS.md`
- `/Users/apache/techbizz/bazzarify/brain/GOVERNANCE.md`

## Module-First Hierarchical Packaging (2026-04-09)

Organize code first by module / feature ownership, then by architectural layer, then by responsibility cluster within that layer. Do not let technical folders become flat dumping grounds.

Preferred shape (language-appropriate equivalents in non-Java repos):
- `modules/<feature>/domain`
- `modules/<feature>/application`
- `modules/<feature>/interfaces/http`
- `modules/<feature>/infrastructure/persistence/entity`
- `modules/<feature>/infrastructure/persistence/repository`
- `modules/<feature>/infrastructure/persistence/adapter`
- `modules/<feature>/infrastructure/persistence/bootstrap`

Anchor files:
- `/Users/apache/techbizz/bazarify-backend/src/main/java/com/techbizz/bazarify/modules/productmanagement/`
- `/Users/apache/techbizz/bazzarify/brain/KNOWLEDGE/INVARIANTS.md`

## Search-First Selection Surfaces (2026-04-09)

Large authenticated selection surfaces load current selections first and fetch additional options incrementally. Do not preload large option universes into initial server render for local filtering. Discovery state (search results / paginated options) stays separate from selected-state ownership so chosen items remain visible across result pages.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/vendor/src/app/(auth)/settings/store-onboarding/page.tsx`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/vendor/domain/store-actions.ts`

## Backend-Owned Toggle Explanation (2026-04-09)

Non-obvious vendor / admin controls explain the boundary between actor intent and backend authority at point of use. Canonical shape: what the actor controls manually + what backend still derives or enforces.

Variant availability anchor:
- Vendor controls `available`.
- Backend computes `available_to_sell` from availability, stock, and reservations.
- A raw `Availability` switch alone is semantically incomplete.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/ui/VariantGrid.tsx`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Models/Variant.php`

## Eloquent Column vs Appended Attribute (2026-04-12)

Eloquent model constants are not all physical columns. `COL_*` constants represent database columns; `ATTR_*` constants may represent derived / appended / accessor-backed values that exist only after model hydration or explicit projection. Query builders must not place appended / accessor attributes into SQL `select(...)` unless the query defines a real alias.

Canonical example: `Variant::ATTR_AVAILABLE_TO_SELL` is an accessor / appended attribute, not a `variants.available_to_sell` column; selecting it directly causes SQL errors on real databases.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Models/Variant.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Consumer/app/Services/ProductService.php`

## Cross-Service Communication Graph

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/configs/app.ts`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/**`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/**/route.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/lib/redis.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/domain/actions/actionRedis.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/auth/data/lib/auth-lib.ts`

Behavior to verify:
- Graph remains `mobile -> consumer -> api` for consumer flows.
- Mobile talks to Consumer BFF paths (`/api/v1/...`) configured via Expo app config.
- Consumer BFF proxies to backend module routes and validates contracts at edge.
- Vendor server actions call backend with Bearer token from encrypted session cookie.
- Vendor caches authenticated user context in Redis using prefixed keys.
- Vendor Redis usage remains session-user cache adjunct only.
- No direct consumer `mobile -> api` path is introduced.

## Drift-Sensitive Legacy Risks (Observed)

Changes here require explicit behavioral verification:
- Hardcoded bearer token default in consumer axios defaults: `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/utils/axios.util.ts`
- Local-environment credential override in backend credential login controller: `/Users/apache/techbizz/bazzarify/src/backend/Modules/AuthManagement/app/Http/Controllers/CredentialsLoginController.php`

## Cart Merge Identity Canonicalization (2026-02-16)

Cart line merge uses a canonical variant UUID extractor across accepted DTO shapes:
- Add DTO shape: `variant_attributes.uuid`
- Update DTO shape: `variant_attrs.uuid`

Merge equality invariant in cart service: product UUID equality AND canonical variant UUID equality (null-safe).

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/app/Services/Cart.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/tests/Unit/Services/CartMergeIdentityTest.php`

## Delivery Destination Canonicalization (2026-02-17)

Order placement destination is canonicalized in core API before persistence. Core API accepts three input modes:
- Saved address (`saved_address_id`).
- Typed destination fields.
- Map destination fields (lat/lng + address text).

Persistence invariant:
- Operational relational address in `order_addresses`.
- Immutable snapshot copy in `orders.shipping_information`.
- Both identical at order creation time.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/app/Data/Order/DeliveryDestinationData.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/app/Services/Order/DeliveryDestinationNormalizer.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Consumer/app/Http/Requests/Order/PlaceOrderRequest.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/app/Models/OrderAddress.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/tests/Unit/Services/DeliveryDestinationNormalizerTest.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php`

## Configurable Delivery, Checkout Fees and Saved Promises (2026-11-28)

- **Intent.** Tenant admins configure delivery defaults and store overrides. An assigned vendor can override product preparation, eligibility or per-item surcharge only with the relevant active tenant grant.
- **Must preserve.** Product delivery settings inherit missing values, stay private in drafts, and affect published products only through the existing approval boundary. Product estimates depend on the chosen destination. Checkout requires a current server-confirmed quote for the actual buyer, cart, and address. Apply the base fee once per store, retain a single order-wide COD fee, and preserve order, line and allocation reconciliation. Later settings changes leave each delivery unit's saved promise intact. Authorized views expose only the public estimate window and timezone, or null when no valid snapshot exists.
- **Implementation.** Tenant policy and grant controllers own configuration. Product draft workflow and authoring services own the delivery step. Backend product and cart quote services and the order creator own pricing and snapshot persistence. The order projector and tracking and delivery endpoints expose the authorized promise. Consumer forwards the contract and Mobile and Vendor render the allowed fields.
- **Proof.** See the [configurable-delivery verification report](../REPORTS/TASK-configurable-delivery-verification.md) for tenant and storefront scope, browser draft replay, native quote and checkout, and persisted totals.

## Vendor Store Ownership And Product Scope (2026-02-22)

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Models/Product.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2025_04_03_093850_create_products_table.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2025_03_30_223624_create_categories_table.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Models/Store.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/actions/product.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/vendor/domain/store-actions.ts`

Behavior to verify:
- Product / category ownership authority is store-scoped (target), not fragmented user-scoped checks.
- Vendor product mutation requires a resolvable vendor store context.
- Admin override is explicit and centralized in one authorization authority.

## Store-Category Assignment Contract (2026-02-22)

Mapped files / patterns:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/routes/v1/store.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/routes/api.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2025_04_20_071519_create_categorizables_table.php`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/actions/category.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useCategory.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useCreateProduct.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/ViewAuthoringContextController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/CategoryAuthoringContextBuilder.php`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/components/client/product/Create.tsx`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/components/client/product/Edit.tsx`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/utils/productAuthoring.ts`

Behavior to verify:
- Store-category assignment persistence exists and remains FK-constrained.
- Admin assignment endpoint exists and remains role-gated.
- Vendor category fetch in product flow remains store-scoped server-side via the assigned-category endpoint.
- Product create / update continues enforcing selected category in the store-assigned set.
- Store creation onboarding may bootstrap `store_categories`, but product / runtime authority still resolves from `store_categories`, not from onboarding-set tables directly.

## Multi-Tenant Product Resource Scope (2026-09-26)

- Product, draft, import, media, assigned-category, and store-selection access derives from the validated selected tenant context and its authorized store UUIDs. The client tenant header is a selector that the backend validates against active membership; it is never authority by itself.
- Tenant administrator, sales manager, and operator product access is read-only and limited to stores authorized by the selected membership. Operators see assigned stores only. Product writes and category assignment retain their existing vendor/platform policy boundaries.
- Vendor drafts remain private to their author and authorized store. Review projections and raw platform review-ticket authority remain separated; tenant staff do not receive raw ticket access.
- Categories, attributes, specifications, and authoring profiles remain platform-scoped metadata. Store use of a category continues to come from `store_categories`.
- Backup-product restoration requires an explicitly selected destination store; it must not infer a store from the product owner.
- Implementation and verification evidence: `REPORTS/TASK-multi-tenant-slice-d1-implementation.md` and `REPORTS/TASK-multi-tenant-slice-d1-verification.md`.
- Queued product-import processing carries the tenant UUID of its persisted target store, verifies that the queued scope still matches the store, runs under that Spatie team, and resets to platform scope even on failure. Sequential tenant jobs must not inherit each other's permission scope. Proof: `REPORTS/TASK-multi-tenant-queue-context-closure-verification.md`.
- Vendor store setup surfaces only store types that have an active onboarding set with categories.
- Store creation snapshots the selected store type's active onboarding categories synchronously.
- Store-scoped product-authoring entry uses prerequisite interruption flow regardless of host, instead of intent-losing redirect.
- Product-authoring readiness is distinct from store existence: no-store users route to `/store-required`; zero-category stores route to remediation; only stores with assigned runtime categories can stay in product authoring.
- Variant create / update flow preserves stable draft identity across hydration, editing, and payload serialization.
- Product edit bootstrap must not depend on post-mount server-action fan-out for category specifications / attributes.
- Category authoring context should be loaded through one backend contract and reused by both create and edit flows.

## Store-Category-Product Foundation (Phase A, 2026-02-22)

Additive schema anchors:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2026_02_22_120000_add_store_and_leaf_category_to_products_table.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/database/migrations/2026_02_22_120100_create_store_categories_table.php`

Backfill authority:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Console/BackfillStoreCategoryProductFoundation.php`

Command registration:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Providers/VendorServiceProvider.php`

Sample runtime report:
- `/Users/apache/techbizz/bazzarify/src/backend/storage/app/reports/store-category-product-foundation-backfill-report-20260223-000620.json`

## Store-Category-Product Enforcement (Phase 2, 2026-02-23)

Product policy authority:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Providers/ProductManagementServiceProvider.php`

Product controller policy usage + vendor scope:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/EditProduct.php`

Vendor assigned category tree endpoint:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/routes/api.php`

Admin store-category assignment endpoints:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/Vendor/routes/v1/store.php`

Product ownership field persistence:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Data/Product/ProductCreateData.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Data/Product/ProductUpdateData.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`

Exception envelope auth-deny mapping:
- `/Users/apache/techbizz/bazzarify/src/backend/bootstrap/app.php`

Vendor UI category endpoint:
- `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/product.management/config/routes/category.ts`

## Product SKU Hard Enforcement (Phase 3, 2026-02-22)

Store counter + store-scoped unique migration:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2026_02_23_030000_create_store_product_sku_counters_and_store_scoped_sku_unique.php`

SKU allocator authority:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/StoreProductSkuAllocator.php`

Product create SKU resolution authority:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`

Store-scoped create request uniqueness:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`

## Product SKU Global Correction (2026-02-22)

Global uniqueness corrective migration:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/database/migrations/2026_02_23_040000_correct_product_sku_to_global_unique.php`

Global allocator authority:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/GlobalProductSkuAllocator.php`

Product create global uniqueness validation:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`

Product create global SKU assignment:
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`

## Mobile Auth Architecture (2026-02-17 -> 2026-03-10)

Evolution is captured chronologically; later anchors supersede earlier where they conflict.

### Mobile AuthGuard Route-Scope (2026-02-17, superseded)
- `AuthGuard` guest redirect must be route-scoped: `!requireAuth && token` redirect to `/account/profile` is valid only when active pathname is within guest base path.
- Guard must not preempt in-flight navigation to account routes from cart / order flows.
- Status: superseded by the split guest/app root tree structure; retained as fallback legacy guard rule only.

### Mobile Auth Architecture Classification (2026-02-17, legacy)
- Original pattern was reactive post-mount layout guards (`useFocusEffect` + `router.replace`), not conditional auth-tree mounting.
- Flicker risk anchor: guard originally reset render gate on each focus cycle before async token resolution.
- Recommended target anchor (since realized): root-level auth-resolution gate as primary control; layout guards as fallback only during migration.

### Mobile Centralized Auth Resolution (2026-02-17)
- Mobile auth eligibility is centrally resolved into `authStatus` (`unknown | authenticated | guest`) during bootstrap.
- Root providers hold a single global loader while auth status is `unknown`; tab / stack trees are not rendered during unknown state.
- Layout `AuthGuard` consumes centralized auth status and no longer reads SecureStore or resets render state on every focus.
- Segment-scoped guest redirect behavior remains enforced as fallback policy.
- Post-auth navigation to protected routes is root-transition-driven (after tree activation), not directly triggered in login / register handlers.
- UI component auth decisions (CTA visibility, protected action routing) are driven by centralized auth state, not component-level SecureStore checks.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/atoms/authStatusAtom.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/boot/tokenTask.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/utils/index.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/hooks/useLoginHook.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(tabs)/guest/register.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/user/components/DeliveryAddressPicker.tsx`

### Mobile Split Guest / App Roots (2026-02-17)
- Route tree is structurally split into top-level `(guest)` and `(app)` groups.
- Root app layout mounts only one auth tree based on centralized auth status.
- Guest / account / cart are no longer sibling tabs in one tree; auth transition behavior is structural tree swap.
- Core providers do not perform auth-transition `router.replace` for primary flow control.
- App root switching uses separate navigator components for auth domains; does not conditionally swap screens inside one persistent stack.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/components/AppLayout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(app)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(guest)/guest/_layout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(app)/(tabs)/account/_layout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(app)/(tabs)/cart/_layout.tsx`

### Mobile Structural Auth Ownership Completion (2026-02-17)
- Auth-domain normalization no longer uses non-root `router.replace` in unauthorized / logout paths.
- Unauthorized handling clears auth session state (storage + auth atoms) and relies on root auth tree remount.
- Legacy `AuthGuard` redirect authority is retired (inert wrapper).
- Root auth tree selection (`(app)` vs `(guest)`) is the sole auth-domain navigation authority.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/components/AppLayout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/utils/token.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/account/hooks/settings/useSettingScreen.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/authGuard.tsx`

### Mobile Auth Transition Resolver Authority (2026-02-17)
- Auth transition navigation has a single authority: `AuthTransitionResolver`.
- Resolver runs after bootstrap readiness and only on real status transitions (not initial `unknown` hydration).
- `guest -> authenticated`: consume redirect intent, validate non-guest path, fallback `/account/profile`.
- `authenticated -> guest`: route to `/guest/guestAccountIndex`.
- Non-resolver layers must not navigate due to auth state changes.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/authRedirect.ts`

### Mobile Public-Shell Auth Entry Model (2026-03-10)
- Mobile capability structure is effectively two-domain: `/(public)` always-mounted public capability; `/(private)` authenticated-only capability.
- Auth-entry screens (`login`, `register`, password reset) are mounted inside the public shell under `/auth/*`.
- Guest state still exists in the auth lifecycle (`authStatus = guest`) but is not modeled as a third capability domain.
- Public auth-entry screens must redirect away when `authStatus = authenticated`.
- Protected intent handoff still lands in auth-entry flow first; resolver-owned transition completes authenticated navigation after login.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(public)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(public)/auth/login.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(public)/auth/register.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/components/PublicAuthEntryBoundary.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`

### Expo Router Mountable Auth Group Rule (2026-02-17)
- A route group must directly own its navigator (`_layout.tsx`) and route files to be mountable from root `Stack.Screen name="(<group>)"`.
- Extra nested subfolder under a route group (for the same logical auth tree) can break root auth-tree mounting and produce route-name mismatch warnings.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/app/(guest)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`

### Root Route Ownership (2026-02-17)
- Root `/` must be explicitly owned by `/Users/apache/techbizz/bazzarify/src/mobile/app/index.tsx` redirect logic.
- Auth tree split requires a canonical entry redirect to avoid implicit root / default route competition.

### Mobile OAuth Redirect + Resolver Ownership (2026-02-18)
- OAuth redirect URI generation uses AuthSession redirect URI builder with runtime app scheme and non-screen callback path.
- OAuth token extraction accepts `result.params` or callback URL query params.
- Root index route is auth-neutral loader-only; performs no auth-based redirects.
- Auth transition navigation remains exclusive to `AuthTransitionResolver`.
- Guest path classification for redirect-intent filtering uses route-group semantics (`/(guest)` and `/(guest)/*`).

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/services/oAuthLogin.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/app/index.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/axios.ts`

### OAuth Return Data-Only Cross-Repo Contract (2026-02-18)
- Consumer OAuth return endpoints emit app-scheme callback URI that is non-route (`bazzarify://oauth-native-callback`), aligned with mobile AuthSession callback URI.
- Consumer does not emit `bazzarify://guest/login` in OAuth return flow.
- OAuth completion is resolver-owned for final auth-domain landing; callback URL is treated as transport payload entry, not an auth-screen route destination.

Anchor files:
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/callback/route.ts`
- `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/redirect/route.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/services/oAuthLogin.ts`
- `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/components/AuthTransitionResolver.tsx`

### Transport -> Domain Normalization Ownership (2026-02-18)
External transport data is converted into domain-safe structures before entering business logic. Auth state mutations only consume normalized domain values, never raw URL or request params.

### Capability-Based Route Ownership (2026-02-18)
- Mobile route ownership is capability-scoped by route groups: `/(public)` public browsing; `/(private)` authenticated-only sensitive flows; `/(guest)` auth-entry flows.
- Core provider mount policy: always mount public; mount private only when authenticated; mount guest only when guest.
- Resolver guest default landing points to public home, not guest account entry.

### Product Authoring Profile Authority (2026-08-18)

Intent: preserve retail product authoring while making category-owned capability resolution the backend boundary for future product families.

Must preserve:

- `store_categories` remains category authorization authority.
- Product SKU remains universal, allocator-backed, and globally unique.
- Existing retail create, edit, import, and commerce behavior remains compatible.
- Client product type/profile data never selects backend strategy authority.

Implementation: categories carry one server-owned active authoring profile; the existing category authoring bootstrap, product edit payload, product create/update boundary, import preflight, import processor, and vendor capability profile consume the same resolver. Unsupported product types fail closed.

Proof: migration and in-container health checks pass; profile/bootstrap focused tests pass with 13 tests and 46 assertions; client type-conflict and disabled-capability cases are covered; consumer/mobile public category projections remain unchanged. Full static/browser verification caveats are recorded in `REPORTS/TASK-product-authoring-abstraction-implementation-phases1-6.md`.

### Product Family Registry Extension Boundary (2026-08-20)

Intent: keep product-family selection backend-owned while creating a replaceable strategy seam for future family implementations.

Must preserve:

- `ProductStrategyRegistry` is the only strategy lookup authority; controllers and category authoring resolve through the injected `ProductStrategyResolver`.
- Each registered strategy declares exactly one `ProductType`; duplicate registrations fail closed.
- Retail remains the only registered family in this phase. Declared-but-unimplemented product types remain rejected.
- The client cannot activate a family by submitting a type value; category profile support and backend registration remain authoritative.

Proof: backend commit `1cb74aa` merged into story commit `9ee182`; 26 focused tests and 86 assertions passed, PHPStan/Larastan passed, explicit-file Pint formatting passed, and `git diff --check` passed. Evidence is stored in the Drive product-authoring verification folder.

### Product Authoring Activation Readiness (2026-09-16)

Intent: provide one backend-owned, administrator-only gate that reports
whether a category/profile is safe to consider for operational activation.

Must preserve:

- Retail import headers, validation, processing, and persistence remain
  unchanged.
- Profile resolution, strategy registration, and category/product ownership
  remain backend authorities.
- Readiness preview does not mutate category, profile, product, or extension
  state.
- Wholesale import and activation stay disabled until their later contracts
  pass.

Implementation: `CategoryAuthoringReadiness` evaluates sellability, immutable
active profile identity, registered strategy, import capability, product/profile
references, and wholesale MOQ extension integrity. The
`CategoryAuthoringReadinessController` exposes the result through the standard
API envelope and rejects non-admin callers.

Proof: backend P8.1 phase verification passed 9 focused tests / 23 assertions,
137 ProductManagement tests / 564 assertions, PHPStan, explicit-file
containerized Pint, architecture tests, Octane reload, and `git diff --check`.
Evidence is recorded in the P8.1 implementation and verification reports.

### Product Family Import Contract Registry (2026-09-16)

Intent: make import fields and operational rules explicit per product family
before family-aware processing or activation is enabled.

Must preserve:

- Retail CSV headers remain the canonical `ProductImportCsvDefinition::HEADERS`.
- Existing contiguous grouping, identical product fields, ZIP media references,
  case-insensitive SKU uniqueness, UUID idempotency, and row-error behavior stay
  unchanged.
- Contract registration does not enable wholesale import, processing, or
  category activation; profile capability and processor support remain
  authoritative.
- Incomplete or duplicate family registrations fail closed.

Implementation: `ProductImportFamilyContract`,
`ProductImportContractDefinition`, and `ProductImportContractRegistry` are
owned by `Modules/ProductManagement`. Retail snapshots the existing import
definition. Wholesale extends the contract with a required positive-integer
minimum order quantity shared by grouped rows. The service provider registers
both definitions without changing the existing processor.

Proof: backend P8.2 commit `e1bad7f` passed 5 focused tests / 25 assertions,
142 ProductManagement tests / 589 assertions, PHPStan, explicit-file
containerized Pint, architecture tests (4 / 175 assertions), Octane reload, and
`git diff --check`. The Codex in-app browser loaded the existing retail import
screens with no browser console warnings/errors; the canonical local hostname
was unavailable, so loopback port `3013` was used. Evidence is recorded in the
paired P8.2 implementation and verification reports.

### Backend-Owned Activation Candidates and Rollback (2026-09-17)

Intent: keep administrator family selection and activation readiness owned by
the backend while letting the vendor admin UI present only currently
registered, guarded candidates.

Must preserve:

- Candidate preview is admin-only and read-only. It does not create profile
  versions or change the category's active profile pointer.
- A family is offered only when both its persistence strategy and import
  contract are registered. Candidate readiness is evaluated by the backend;
  the guarded activation endpoint rechecks it before creating a version.
- The wholesale import capability enabled in the proposed candidate does not
  alter the stored baseline wholesale profile or activate any category by
  itself.
- Existing products are never silently reprofiled. Rollback is blocked when a
  product uses the current profile, restores the prior category pointer, and
  retains the superseded immutable profile as deprecated history.
- One controlled activation does not imply broad category or buyer-surface
  activation; retail behavior remains the compatibility authority.

Implementation: `CategoryAuthoringReadiness::candidateProfiles()` and the
admin-only `CategoryAuthoringCandidateController` expose backend-generated
definitions/readiness through the standard envelope. The vendor
`AuthoringActivationCard` renders that response and submits the returned
definition; the backend activation service remains the mutation authority.

Proof: backend commit `ee56d6d` passed 150 ProductManagement tests / 627
assertions, targeted PHPStan, Pint, and diff checks. Vendor commit `83f0a23`
passed TypeScript, ESLint, production build, and diff checks. The Codex in-app
Browser activated wholesale v2 on `Verification Electronics` with 7/7 checks
passing and restored retail v1 with 7/7 passing; browser warning/error logs
were empty. No product was reprofiled and no other category was changed.
Evidence: `REPORTS/TASK-product-authoring-p8-operational-evidence-verification.md`.

### Versioned Category Authoring Profile Authority (2026-08-20)

Intent: preserve the authoring contract used by an existing product when administrator-managed category configuration changes.

Must preserve:

- `category_authoring_profiles` stores immutable definition/version data; category points to one active profile version.
- `products.authoring_profile_uuid` captures the profile used to author it and is backfilled for existing categorized products where valid.
- JSONB category profile remains a compatibility projection; normalized resolution is authoritative when available.
- Product edits use the captured profile; changing category requires explicit migration.
- Definitions cannot be rewritten or deleted; prior versions are deprecated when a new version becomes active.

Implementation: `CategoryAuthoringProfile`, `CategoryAuthoringProfileVersionCreator`, the normalized profile migration, product profile capture, resolver fallback, and category-change protection are owned by `Modules/ProductManagement`. The global module-first packaging invariant was applied in backend commit `2c94af5`, merged into story commit `21cf1e0`.

Proof: the relocated migration is discovered and reported `Ran`; 17 focused tests and 47 assertions passed; PHPStan passed with no errors; explicit-file Pint passed; and `git diff --check` passed. Evidence is recorded in the product-authoring verification workstream.

### Product Family Validation Boundary (2026-08-21)

Intent: keep common authoring/profile resolution separate from family-specific semantic validation while preserving the existing retail persistence path.

Must preserve:

- `ProductStrategyRegistry` remains the only product-family strategy lookup authority.
- Common category/profile resolution and client type-conflict checks remain backend-owned.
- Family-specific capability checks remain fail-closed and retain field-keyed validation errors.
- Retail remains the only registered family; `wholesale` and `virtual` remain unsupported.
- Product SKU allocation, policy authorization, `store_categories` authority, and retail persistence behavior remain unchanged.

Implementation: `ProductAuthoringValidator` defines the family validation boundary; `RetailProductAuthoringValidator` owns retail capability checks; `RetailProductStrategy` exposes that validator through `validateAuthoring`; `ProductAuthoringRequestResolver` invokes the resolved strategy after common profile/type checks. All artifacts are colocated under `Modules/ProductManagement`.

Proof: backend phase commit `5659f3b` was merged into story commit `236e891` and pushed. Story-branch verification passed with 83 ProductManagement tests and 343 assertions, PHPStan/Larastan, explicit-file containerized Pint, and `git diff --check`; no ProductPolicy or VendorOnboardingReadiness behavior changed.

### Retail Import Specification Optionality (2026-08-21)

Intent: keep the retail import contract aligned with the live category-owned
taxonomy when a sellable category has no linked specifications.

Must preserve:

- `specifications_json` remains required as a JSON object at the CSV boundary;
  a blank field or malformed JSON fails validation.
- `{}` is valid only when the selected authorized category has no linked
  specifications.
- A category that declares specifications still requires at least one linked
  specification and rejects unknown specification keys.
- Category authorization, authoring-profile support, attribute-value
  validation, image references, variant SKU rules, queue processing, and
  idempotent replay remain unchanged.
- Product SKU remains universal and globally unique; imports remain retail-only
  in this rollout.

Implementation:

- `ProductImportPreflightValidator::decodeJsonObject()` preserves the JSON
  object/list distinction using `stdClass` decoding.
- The preflight specification rule is category-aware instead of applying an
  unconditional non-empty-array requirement.
- The live import guide and validator now agree for categories with no linked
  specifications.

Proof: backend commit `9319fec` is pushed on the isolated TD-PA-001 branch;
the browser valid/invalid walkthrough passed, the ProductImportController
suite passed with 33 tests and 181 assertions, the idempotency regression
passed, explicit-file Pint passed, and `git diff --check` passed. Detailed
evidence and residual risks are in
`REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`.

### Versioned Product Authoring Schema Contract (2026-08-21)

Intent: give the vendor authoring surface one backend-owned, versioned,
serializable field contract without allowing the client to select a product
family or taxonomy authority.

Must preserve:

- The existing authorized category/profile resolver remains the only source for
  profile identity, product type, capability state, and category taxonomy.
- `product-authoring.v1` is explicit; clients must reject unknown versions
  rather than infer a shape.
- `fields` contains only renderable available fields. Disabled capability-backed
  fields are omitted from renderable metadata and listed in
  `unavailable_fields` with human-readable backend reasons.
- Field keys are stable request/domain keys; the backend never sends arbitrary
  executable frontend component names.
- Retail remains the only registered family. Variant SKU stays nested under the
  existing `variants` capability so historical profiles remain compatible.
- Product SKU remains globally unique and allocator-backed; category authority,
  policy authorization, readiness gating, import behavior, and retail
  persistence are unchanged.

Implementation anchors:

- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Data/Product/ProductAuthoringFieldData.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Data/Product/ProductAuthoringSchemaData.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/ProductAuthoringSchemaBuilder.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Services/CategoryAuthoringContextBuilder.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/tests/Unit/ProductAuthoringSchemaBuilderTest.php`
- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductAuthoringBootstrapTest.php`

Proof: the P4 phase passed with 121 ProductManagement tests and 510 assertions,
PHPStan/Larastan, explicit-file containerized Pint, and `git diff --check`.
Backend commit `8293840` is pushed to the phase branch and merged into story
commit `8b5d11a`, which is pushed. The local implementation report is
`REPORTS/TASK-product-authoring-p4-authoring-schema-contract-implementation.md`;
the plan and verification artifacts are synced to the Drive `ecommerce`
workstream.

P5 proof: the vendor dynamic renderer validates the same versioned contract,
uses a finite renderer registry, and was verified with no-store, incomplete,
ready, and an independent multi-category persona. The backend/vendor/consumer/
mobile audit confirmed this authoring schema is vendor-only; consumer and
mobile public retail schemas remain unchanged. P5 remains checkpointed at
vendor commit `b3f4602` pending its explicit Verification Gate and story merge.
Residual verification debt is recorded in
`REPORTS/TASK-product-authoring-p5-residual-verification.md` and
`REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md`.

### Product Delete UUID Route Contract (2026-08-21)

Intent: preserve the existing product-delete authorization boundary while
ensuring a domain-scoped DELETE route passes its UUID-bound `Product` to the
controller correctly.

Must preserve:

- The route remains `DELETE /api/v1/product-management/products/{product}`
  under the `{subdomain}.larashops.local` domain.
- Laravel implicit binding resolves the UUID using the Product model's UUID
  primary key; the controller must consume the domain argument before the
  bound model.
- `ProductPolicy::delete()` remains the authorization authority and still
  delegates to the existing same-store ownership check.
- Same-store delete succeeds, a foreign-store vendor receives 403, and an
  unknown UUID receives 404.

Implementation anchor:

- `/Users/apache/techbizz/bazzarify/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`

Proof: backend commit `2ef0c4a` passed 3 focused delete tests / 6 assertions,
the 81-test ProductManagement feature suite / 371 assertions, PHPStan/Larastan,
explicit-file containerized Pint, and `git diff --check`; it was merged into
story commit `c8eb7f5`. Evidence is recorded in
`REPORTS/TASK-product-delete-route-binding-td-pa-003-implementation.md`.

## Vendor Readiness Surface And Dashboard Authority (2026-08-18)

Intent: keep incomplete vendors in an action-oriented onboarding surface and reserve KPI dashboards for vendors who are fully onboarded and operational.

Must preserve:

- A vendor whose onboarding is not ready must be routed to `/onboarding` (or the canonical existing onboarding route during migration), not shown an empty KPI dashboard.
- KPI dashboard access is readiness-gated in both frontend navigation and backend authorization; frontend routing alone is not the authority.
- The onboarding surface is organized around progress, estimated remaining work, the next required action, lifecycle status, vendor tasks, and recent activity.
- The KPI dashboard represents an onboarded vendor and may expose business KPIs only after readiness is satisfied.
- “Needs your attention” is conditional. The section/card is omitted when the API returns no actionable attention items; an empty placeholder card is not required.
- Onboarding and dashboard cards are backend-computed and API-driven. The backend decides readiness, visibility, ordering, severity, copy, actions, and destinations; the vendor UI renders only an approved typed component/card schema.
- SDUI remains controlled and serializable: the client uses a finite component registry and does not execute arbitrary backend markup or reimplement onboarding business rules.
- The OTP Back button on `/register` is a separate bug and is explicitly outside this business-rule decision.

Implementation:

- Current dashboard surface: `/Users/apache/techbizz/bazarify-vendor/src/app/(auth)/page.tsx` and `src/modules/dashboard/components/server/DashboardContainer.tsx`.
- Current attention renderer: `/Users/apache/techbizz/bazarify-vendor/src/modules/dashboard/components/client/DashboardAttentionList.tsx`.
- Existing onboarding projection and readiness guards: `/Users/apache/techbizz/bazarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`, `src/modules/vendor/domain/schemas/store.ts`, and `/Users/apache/techbizz/bazarify-vendor/src/app/(auth)/store-required/page.tsx` / `store-remediation/page.tsx`.
- Existing backend dashboard authority: `/Users/apache/techbizz/bazzarify/src/backend/Modules/Dashboard/**`.
- Implemented first slice: backend `DashboardAccess` gates vendor KPI summaries; `VendorOnboardingSurfaceService` and `VendorOnboardingSurfaceController` expose `GET /api/v1/vendor/onboarding/surface`; vendor `/onboarding` renders the controlled response; incomplete navigation points to onboarding; dashboard denial redirects to onboarding; empty attention omits the whole card.
- The response uses only the existing four onboarding states and existing next-action values. The finite vendor schema and fixed renderer are the controlled component registry; arbitrary backend markup is not accepted.
- Store-type onboarding defaults are required deployment bootstrap data: the backend command validates every active store type against a usable sellable onboarding set, seeds only a completely absent bootstrap, validates already-ready data without writes, and fails closed on partial configuration. A release/init job must complete it before API exposure; Docker/infra must not embed it in the serving-process entrypoint.

Proof:

- Product decision recorded in `REPORTS/TASK-vendor-readiness-surface-and-dashboard-authority.md`.
- Backend/vendor focused implementation verification is recorded in the report: 9 backend tests and 54 assertions, focused PHPStan/Pint, vendor ESLint/TypeScript, and production build all pass.
- Browser verification is complete for the exercised no-store, ready, and
  incomplete personas, ready-vendor create/edit persistence, and the
  canonical ready-vendor retail-import valid/invalid walkthrough. A clean
  vendor production-build rerun remains deferred as `TD-PA-002`; the
  ProductManagement PHPStan baseline is separately tracked as `TD-PA-004`,
  and the full cross-repository contract suite remains open. Use
  `RUNBOOKS/vendor-runtime-verification.md` for the deterministic local host,
  container, bootstrap, seed, and persona procedure. Do not describe the
  production release as complete.
- Deferred verification details and resume criteria are recorded in
  `REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md`.
- Startup bootstrap evidence is recorded in `REPORTS/TASK-vendor-onboarding-bootstrap-startup-implementation.md`.
- Deployment ownership and invocation evidence is recorded in the backend runbook `runbook/vendor-onboarding-bootstrap-deployment.md`.

## Container Command Runbook

Backend PHP commands run in the infra-controlled FrankenPHP service. Use
`RUNBOOKS/backend-tests-runbook.md` for tests and Pint, and
`RUNBOOKS/octane-reload.md` for worker reloads. Do not duplicate Compose
commands here; the source-of-truth env files and service names can change.

## Frontend / Mobile Command Runbook (Consumer / Vendor / App) (2026-02-16)

`consumer`, `vendor`, and `app` (`mobile`) use Bun as default package manager / runtime.

Evidence anchors:
- `/Users/apache/techbizz/bazzarify/src/consumer/bun.lock`
- `/Users/apache/techbizz/bazzarify/src/vendor/bun.lock`
- `/Users/apache/techbizz/bazzarify/src/mobile/bun.lock`

Preferred execution roots:
- `cd /Users/apache/techbizz/bazzarify/src/consumer`
- `cd /Users/apache/techbizz/bazzarify/src/vendor`
- `cd /Users/apache/techbizz/bazzarify/src/mobile`

Preferred pattern: `bun install`; `bun run <script>`.

Do not default to `npm` for these repos unless a task constraint explicitly requires it.
