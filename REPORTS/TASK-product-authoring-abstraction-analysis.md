# Product authoring abstraction analysis

## Problem statement

The current vendor product flow is retail-shaped. The ecosystem already contains a `ProductType` enum and a persistence-strategy resolver, but vendors cannot currently author different product families through a category-driven, capability-aware flow. This analysis establishes the current state and a future implementation roadmap; it does not implement the abstraction.

## Confirmed facts

### Existing product abstraction seam

- Backend `Product` already persists a `type` field and casts it to `ProductType`.
- `ProductType` currently declares `retail`, `wholesale`, and `virtual`; `farm` and `service` are not declared.
- `ProductStrategyResolver` is an explicit strategy seam, but only `ProductType::RETAIL` resolves to `RetailProductStrategy`. The other declared values currently fail as unsupported.
- `ProductPersistenceStrategy` already expresses the intended create/update boundary, but its contract is too small for product-type-specific capabilities because it does not describe authoring metadata, variant rules, inventory behavior, or validation requirements.

### Category and store authorization

- A store is assigned categories through the `store_categories` authority table and `Store::sellableCategories()`.
- Vendor category visibility is already derived from store assignments and category ancestry.
- `ProductPolicy::assignCategory()` enforces that a vendor can only choose an authorized sellable category.
- Store creation snapshots onboarding categories into `store_categories`; runtime product authorization uses those assignments rather than onboarding configuration.
- Categories already carry `specifications` and `attributes` references, and the category authoring context endpoint returns those fields for product authoring.
- `Category::type` currently means taxonomy/category type such as `shop` or `blog`; it must not be silently repurposed as product authoring type.
- There is no current category-to-product-type or category-to-capability contract.

### Product and SKU behavior

- The products table has a non-null `sku` column with a global unique constraint.
- The backend has a global product SKU allocator and the retail strategy allocates a product SKU when one is omitted.
- `CreateProductRequest` currently allows product SKU omission, while persistence fills it; the vendor create schema also treats it as optional.
- Variants have their own non-null globally unique SKU column. Current retail authoring requires variant rows, including an optionless internal SKU when the customer has no selectable options.
- Orders and cart-facing data already expose SKU values, so SKU is an existing catalog/order identity concern, not merely a retail UI field.
- The current evidence supports retaining a product-level SKU for every product family, including products without inventory or variants. Whether a variant SKU is required remains capability-dependent and must not be assumed universal.

### Retail coupling

- `RetailProductStrategy` owns product creation, image persistence, product SKU allocation, and retail variant operations in one strategy.
- Create and update requests validate retail-shaped variant fields for every product type.
- Vendor product authoring defaults to `retail`, hard-codes retail in submission paths, and requires at least one variant.
- Product category authoring currently treats category attributes as the source for customer-selectable variant combinations.
- Bulk import is retail-only in practice: its CSV headers, field guide, prerequisites, preflight validation, normalized payload, create payload, and processor all require product and variant fields and hard-code `retail`.
- The consumer product schemas currently accept only `retail` and `wholesale`; the vendor product schemas accept only `retail` and `wholesale`; the mobile product type also accepts only those two values. `virtual` is therefore not a completed cross-client product type.

### Vendor capability/profile surface

- The vendor portal has no dedicated mounted vendor profile page that explains selling readiness, assigned categories, product profiles, or capability limits.
- The sidebar account menu currently shows identity, role, store status, and store setup actions, but not the vendor's authorized selling scope.
- The existing vendor presentation page/action is only a placeholder and is not a usable profile surface.
- Store and onboarding data already expose useful identity/readiness inputs, but category assignments and product-authoring capabilities are not represented in the vendor session/profile contract.

## Assumptions

- Category authorization should remain the vendor/store access boundary.
- The first future implementation should prefer a lightweight category-owned authoring profile/capability configuration over a product-to-type relationship added to every product read/write path.
- A category should resolve to one deterministic authoring profile for the first version. If one category must support multiple behaviors, the model needs an explicit category-to-profile selection rule rather than an implicit guess.
- Product SKU is a universal catalog identifier. Variant SKU is a separate sellable-unit identifier and is required only when the selected profile uses variants.
- Product type and product capability are related but not identical: `retail` may support variants and inventory, while `service` may support neither but still have a SKU and price.

## Root cause analysis

The system has the beginning of a strategy architecture but no capability contract between category authorization and product authoring. `ProductType` is selected directly from the request, while category authorization is checked separately. As a result, the backend can accept a declared type that has no strategy, and the vendor UI cannot derive the correct form from the authorized category. Retail assumptions then leak into validation, persistence, variants, imports, and client schemas.

## Current status overview

| Area | Current state | Readiness for abstraction |
| --- | --- | --- |
| Product type field | Exists with `retail`, `wholesale`, `virtual` | Partial; declared values exceed implementations |
| Strategy resolver | Exists | Good seam; only retail strategy is wired |
| Category authorization | Store-scoped and enforced | Strong foundation |
| Category specifications | Stored and returned | Reusable capability input |
| Category attributes | Stored and used for retail variants | Reusable, but currently variant-specific |
| Product SKU | Globally unique and allocator-backed | Strong universal identity candidate |
| Variant SKU | Globally unique and retail-oriented | Needs conditional capability rules |
| Product authoring UI | Retail form with category-driven fields | Needs profile-driven composition |
| Bulk import | Retail/variant CSV pipeline | Needs profile-specific import contracts |
| Consumer/mobile display | Retail/wholesale unions and variant assumptions | Needs contract widening only when a type is implemented |
| Farm/service product support | Not implemented | Future strategies and capabilities required |

## Recommended target direction

Use a category-driven authoring profile without making `product_type` a bulky product relationship:

```text
Store category authority
        ↓
Category authoring profile
        ↓
Product type + capabilities
        ↓
Typed authoring contract and persistence strategy
```

The profile should be the small, explicit authority for authoring behavior. It may initially be represented as a category-owned product profile/configuration, but the design must keep taxonomy identity, vendor authorization, product family identity, authoring capabilities, persistence strategy, and sellable-unit behavior separate.

Suggested capability dimensions to validate during implementation:

- `requires_product_sku` — expected to be true for all current product families;
- `supports_variants` — whether variant rows are permitted;
- `requires_variants` — whether at least one variant/sellable unit must exist;
- `supports_customer_options` — whether category attributes generate selectable combinations;
- `supports_inventory` — whether stock and availability are meaningful;
- `supports_base_price` — whether the product has a direct price;
- `supports_specifications` — whether category specifications are rendered;
- `supports_images` — whether media is required and how it is handled;
- `supports_import` — whether bulk import has a profile-specific contract.

Capabilities should be backend-owned and exposed to the vendor authoring surface. The vendor may render and orchestrate the profile but must not decide authorization or sellability rules locally.

### Vendor capability profile UX

The future vendor profile should be a read-oriented capability snapshot, not another settings form and not a duplicate authorization system. It should clearly answer:

- Who am I selling as? — vendor identity and store identity.
- Am I ready to sell? — onboarding state, product-authoring readiness, and any blocking reason.
- What can I sell? — assigned categories and the resolved product profile/type for each category.
- What can I do with those products? — capabilities such as variants, customer options, inventory, specifications, images, SKU, and import.
- What cannot I do yet? — unavailable or blocked capabilities with a human-readable reason and a route to resolve it where one exists.

The profile should use a stable hierarchy:

1. identity and selling-readiness summary;
2. assigned category list/tree;
3. product profile/capability cards grouped by category;
4. “available” and “blocked/not available” explanations;
5. contextual actions such as complete store setup, create a product, or view the authoring flow.

This surface should be reachable from the authenticated account menu and the onboarding-aware dashboard. It should not become another top-level peer beside Products and Orders unless navigation evidence later proves that a dedicated domain entry is clearer. The profile is primarily a read model; product creation and backend policy remain authoritative even if the UI says a capability is available.

## Future implementation roadmap

### Phase 0 — Domain decisions and contract baseline

- Decide whether the first profile is one-to-one with a leaf category.
- Confirm product-level SKU is mandatory at the persistence boundary for every product family.
- Define the distinction between product SKU and variant SKU.
- Decide which initial families are in scope: retail first, then farm/service/virtual/wholesale as real strategies rather than enum-only declarations.
- Capture current retail behavior as compatibility acceptance criteria.

### Phase 1 — Category authoring profile authority

- Add the smallest category-owned profile/configuration that can resolve product type and capabilities.
- Do not overload `Category::type`.
- Validate category/profile consistency and deterministic resolution.
- Make store-assigned category queries return the authoring metadata needed by the vendor form.
- Keep `store_categories` as authorization authority.

### Phase 2 — Backend strategy and validation boundary

- Extract shared product concerns from `RetailProductStrategy` into reusable services only where duplication proves real.
- Keep type-specific behavior behind a strategy/profile resolver.
- Resolve profile from the authorized category server-side; do not trust a free-form client product type.
- Split common product validation from capability-specific validation.
- Make variant validation conditional on `supports_variants` and `requires_variants`.
- Make inventory/availability validation conditional on `supports_inventory`.
- Preserve universal product SKU generation and uniqueness; make variant SKU validation profile-dependent.
- Add explicit rejection for declared but unsupported profiles instead of exposing enum values prematurely.

### Phase 3 — Vendor authoring experience

- Replace hard-coded retail defaults with server-provided authoring metadata.
- Show only categories authorized for the vendor/store.
- Compose the form from common fields plus profile capabilities.
- Keep variant UI behind the profile's variant capability.
- Keep the product-level SKU field visible and explain its catalog identity role.
- Preserve server-first Next.js boundaries and serializable authoring bootstrap data.

### Phase 3A — Vendor capability profile

- Add a dedicated vendor profile read surface reachable from the account menu and onboarding-aware dashboard.
- Expose a canonical backend-owned capability snapshot: vendor/store identity, readiness state, assigned categories, resolved product profile/type, and capabilities.
- Represent unavailable capabilities with explicit status and reason; do not silently hide a restriction that affects what the vendor can upload or sell.
- Link each actionable gap to the existing guarded flow and each available capability to the relevant product authoring flow.
- Reuse the same profile contract for the product-create bootstrap where possible, rather than creating a second category-to-capability resolver.
- Keep the profile responsive, containerized, accessible, and scannable; use a summary-first layout with grouped cards/sections instead of a dense raw data table.

### Phase 4 — Import contracts

- Treat import as a profile-specific contract, not one universal CSV with many nullable columns.
- Keep the retail import contract intact while introducing another profile deliberately.
- Derive catalog/template/field-guide output from the selected profile.
- Ensure preflight and processor resolve the same profile from the authorized category.
- Verify idempotency, grouped-row semantics, images, SKU uniqueness, and variant behavior per profile.

### Phase 5 — Read and commerce consumers

- Widen vendor, consumer, and mobile product schemas only when a real backend profile is shipped.
- Make product detail rendering conditional on capabilities rather than assuming variants exist.
- Preserve cart/order SKU identity and define how non-inventory products are purchasable or fulfillable.
- Define service/virtual/farm-specific availability, fulfillment, and pricing semantics before exposing them to consumers.
- Add cross-client contract fixtures for every supported profile.

### Phase 6 — Migration, rollout, and operational verification

- Backfill or validate existing products against their category profile.
- Detect categories with missing, conflicting, or unsupported profiles.
- Roll out one new profile at a time behind explicit configuration/activation.
- Verify old retail products remain editable and sellable.
- Add runtime personas and import fixtures for each supported profile.

## Affected modules and touchpoints

### Backend

- `Modules/ProductManagement/app/Enums/ProductType.php`
- `Modules/ProductManagement/app/Resolvers/ProductStrategyResolver.php`
- `Modules/ProductManagement/app/Contracts/Services/PersistenceStrategies/ProductPersistenceStrategy.php`
- `Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- `Modules/ProductManagement/app/Models/Product.php`, `Category.php`, `Variant.php`
- `CreateProductRequest.php` and `UpdateProductRequest.php`
- `ProductPolicy.php` and `StoreCategoryAuthorityService.php`
- Category authoring/assigned-category endpoints and serializers
- Product and variant migrations, SKU uniqueness, and allocator services
- Product import definition, preflight validator, processor, catalog/template endpoints
- Backend feature/unit tests for strategies, capabilities, authorization, SKU, variants, imports, and consumer responses

### Vendor portal

- Dedicated vendor profile route/page and account-menu/dashboard entry points
- Vendor capability-profile action, schema, and read-model presentation
- Product schemas/types under `src/modules/product.management`
- Product create/edit route bootstrap and authoring hook
- Category selection and authoring-context loading
- Variant grid, optionless SKU editor, attribute selector, and submission serialization
- Product import guide/upload/validation UI and schemas
- Product list/detail schemas and views
- Vendor runtime personas and browser verification

### Consumer and mobile

- Product and variant Zod schemas/types
- Product detail and variant-selection behavior
- Cart/order serializers that carry product or variant SKU
- Availability, purchase, fulfillment, and empty/unsupported capability states
- Cross-client fixtures and envelope contract verification

### Brain

- This analysis report is the evidence record.
- `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md` is the durable roadmap summary.
- `MAP/behavior-map.md` should receive a completed behavior entry only after implementation and verification, not during this research phase.

## Side effects and risks

- Adding product profiles changes category authoring semantics and must not silently change existing retail categories.
- Reusing `Category::type` would conflate taxonomy and product behavior; this is explicitly prohibited by the analysis.
- Making variants optional affects product detail, cart, order, inventory, imports, and SKU assumptions; it is not a vendor-form-only change.
- Adding enum values before strategies, schemas, and consumers are ready would create false support and runtime failures.
- A category-only mapping is simple but must reject ambiguity; otherwise the same category could produce inconsistent authoring behavior.
- A profile page that merely repeats account identity without category/capability evidence would not solve the vendor's decision problem; the read model must explain both permissions and limitations.
- Non-physical product families require explicit fulfillment and sellability rules before consumer exposure.

## Verification steps

- Evidence was inspected from backend product models, enum, resolver, strategy, requests, policy, category authority, migrations, variant operations, imports, and tests.
- Evidence was inspected from vendor product schemas, authoring hook/forms, category context, variant controls, and import UI types.
- Evidence was inspected from consumer and mobile product type/schema references.
- No application code, schema, migration, or runtime behavior was changed.
- The roadmap remains an analysis artifact; implementation should begin with Phase 0 decisions and fresh live-response/fixture verification.
- Profile verification must cover no-store, incomplete-store, ready-store, and multi-category vendors, including visible explanations for both available and unavailable capabilities.
