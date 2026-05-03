> STATUS: PRE-REFACTOR AUDIT BASELINE
> This document describes the system before the Product/SKU architecture refactor.
> After the refactor, do not use this file alone as the current architecture source of truth.
> See:
> - docs/product-sku-architecture-refactor-apply.md
> - docs/product-sku-architecture-current.md
> - docs/product-sku-architecture-evolution-log.md

# Task Analysis

## Title
Product / SKU architecture refactor audit

## Problem Statement
The current Bazarify stack already treats `Variant` as the concrete sellable unit for stock, reservations, cart identity, and order creation, but vendor product authoring still requires manual variant configuration even when a product has no customer-selectable options. The goal of this audit is to map the exact current architecture across `backend`, `bazzarify-vendor`, `bazzarify-consumer`, and `bazzarify-app`, then define the smallest safe migration path to an architecture where every purchasable product still has at least one internal concrete SKU/variant, while optionless products no longer force vendors through a customer-facing variant authoring flow.

## Scope
- Inspect the backend product, variant, cart, order, inventory, and import architecture.
- Inspect vendor create/edit/import/status flows.
- Inspect consumer proxy contracts and mobile product/cart/checkout behavior.
- Produce a persisted Markdown report only. No runtime code changes are included in this task.

## Confirmed Facts
- The current backend domain model is already variant-native for sellability:
  - `Product` stores `sku`, `base_price`, and status, but not stock or direct availability.
  - `Variant` stores `sku`, `price`, `stock`, `available`, images, and reservations.
  - `InventoryReservation` belongs to `variant_uuid`, not `product_uuid`.
- Vendor product authoring currently hard-requires `variants` at both frontend and backend validation layers.
- Mobile product detail auto-selects `variants[0]`, and cart/checkout behavior still assumes a concrete variant-backed SKU flow.
- Cart and order payloads carry both `product.uuid` and nested `variant_attrs.uuid`; concrete sellable identity is variant-based.
- Product-level availability in consumer/mobile is derived from aggregated variant availability, not from a product-level stock system.
- Bulk import is explicitly variant-centric today: required CSV columns include `variant_sku`, `variant_price`, `variant_stock`, `variant_available`, `variant_image_filenames`, and `variant_attributes_json`.

## Assumptions
- The desired future architecture keeps the existing reservation, cart, and order model variant-native.
- The system must not introduce a second stock authority on `products`.
- An optionless product should still materialize exactly one internal concrete SKU row.
- Customer-facing surfaces should not expose fake labels such as "Default Variant".

## Root Cause Analysis
- The core architecture already models sellability at the variant layer, but vendor authoring UX still assumes that every sellable item must be configured through visible option combinations.
- Product detail UI in mobile is coupled to variant selector rendering rules (`variants.length > 0`) rather than to the concept of "customer-selectable options".
- Cart and checkout contracts are tolerant of nullable `variant_attrs` at some validation boundaries, but runtime sellability guards still fail hard when `variant_uuid` is absent.
- Because product-level stock does not exist, simply removing variant validation would create non-sellable or inconsistently sellable products rather than true optionless SKUs.

## Affected Modules
- Backend:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/**`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
- Consumer proxy:
  - `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/consumers/**`
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/product/**`
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/order/**`
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/app/products/[uuid].tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/product/**`
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/**`

## Solution Strategy
- Preserve `Variant` as the internal concrete SKU / sellable item.
- Preserve cart, checkout, inventory reservation, and order creation targeting `variant_uuid`.
- Add support for optionless products by auto-creating exactly one internal variant with no `variant_attributes` rows.
- Treat selector visibility as a frontend concern based on variant-count + attribute-presence, not on whether a variant row exists internally.
- Keep product availability derived from variant availability.

## Side Effects
- Existing frontend selector logic will mis-handle a single internal variant unless it detects the optionless case explicitly.
- Update flows need a policy for "all variants removed" to avoid producing zero-variant products that current checkout cannot fulfill.
- Publish/status flows need a stronger sellability invariant than they currently enforce.
- Bulk import can remain variant-centric in the first slice, but it becomes a follow-up decision if optionless import support is required.

## Verification Steps
- This report is based on direct code inspection across the four target repositories.
- No code changes, tests, or runtime commands were executed as part of this reporting task.

## 1. Current Architecture Summary
The present architecture already matches the desired domain split better than the current vendor UX suggests:

- `Product` is the catalog/display parent.
- `Variant` is the concrete sellable unit used for stock, reservations, cart identity, and order fulfillment.
- Product-level price exists as `base_price`, but sellable stock and concrete availability live only on variants.
- Customer flows still expect a concrete variant UUID by the time an item reaches inventory checks or order placement.

The mismatch is therefore not "the backend is product-stock based"; it is:

1. vendor authoring forces manual variant creation,
2. mobile still renders option selectors whenever any variant exists,
3. cart and checkout do not tolerate a truly zero-variant sellable product.

That means the smallest safe refactor is not "remove variants from commerce". It is "allow optionless products while still ensuring exactly one internal concrete variant exists".

## 2. File-By-File Findings

### A. Current product and variant data model

#### Product model
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php:45-110`
  - Core constants include:
    - `COL_SKU`
    - `COL_BASE_PRICE`
    - `COL_STATUS`
    - `COL_STORE_UUID`
    - `COL_LEAF_CATEGORY_UUID`
  - Appended computed fields include:
    - `available_to_sell`
    - `can_purchase`
    - `low_stock`
    - image URL/path
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php:131-169`
  - `variants()` is the product-to-variant relationship.
  - `availableToSellQuantity()` returns `null` when the product has zero variants.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php:249-277`
  - `available_to_sell`, `can_purchase`, and `low_stock` are derived from aggregated variant state.

#### Variant model
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:28-52`
  - Core fields/constants:
    - `name`
    - `stock`
    - `sku`
    - `price`
    - `available`
    - computed `available_to_sell`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:59-117`
  - Relations:
    - `attributes()`
    - `images()`
    - `product()`
    - `reservations()`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:119-143`
  - `activeReservedQuantity()` and `availableToSellQuantity()` define the concrete sellable availability.

#### Product-to-variant relationship
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php:131-134`
  - `Product::variants()` is `hasMany(Variant::class, product_uuid, uuid)`.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:105-108`
  - `Variant::product()` is `belongsTo(Product::class, product_uuid, uuid)`.

#### Migrations
- Products:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_03_093850_create_products_table.php:18-45`
- Variants:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_08_054020_create_variants_table.php:18-28`
- Variant attributes:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_08_054029_create_variant_attributes_table.php:15-22`
- Product store/category ownership:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_22_120000_add_store_and_leaf_category_to_products_table.php:15-32`
- Orders:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_002222_create_orders_table.php:16-40`
- Order items:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_010311_create_order_items_table.php:18-43`
- Reservations:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_03_18_220000_create_inventory_reservations_table.php:16-41`

#### Does Product currently store stock, availability, inventory status, price, SKU?
- Product stores:
  - `sku`
  - `base_price`
  - `status`
- Product does not store:
  - stock quantity
  - direct `available` boolean
  - reservation totals
- Product availability is computed from child variants.

#### Does Variant currently store stock, availability, price, SKU, attributes?
- Yes.
- Sources:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:28-44`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_08_054020_create_variants_table.php:20-25`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_08_054029_create_variant_attributes_table.php:15-20`

#### Constraints requiring at least one variant
- Backend create/update requests require `variants`:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php:46-57`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php:49-63`
- Vendor frontend Zod schemas require `variants.min(1)`:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts:22-39`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts:40-58`
- Import preflight requires variant-specific fields:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php:287-300`

### B. Vendor product creation/edit flow

#### Frontend validation requiring variants
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts:4-15`
  - Variant draft schema requires `name`, `stock`, `price`, `sku`, `available`.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts:38`
  - Create requires `variants.min(1)`.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts:57`
  - Update requires `variants.min(1)`.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts:74-91`
  - Submission fails if variant rows are incomplete before Zod parsing.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts:38-57`
  - `isValidVariant()` requires stock, price, and images for each variant row.

#### Backend validation requiring variants
- Create:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php:46-57`
- Update:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php:49-63`
- Import:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php:293-300`

#### Request payload shape for creating products
- Vendor action:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts:128-150`
- Builder:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts:60-149`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts:88-135`

Request fields currently include:
- product: `type`, `sku`, `name`, `base_price`, `description`, `highlights`, `box_items`, `category`
- product images: `images[]`
- specifications: `specifications[key]`
- variants:
  - `variants[i][uuid]?`
  - `variants[i][name]`
  - `variants[i][sku]`
  - `variants[i][stock]`
  - `variants[i][price]`
  - `variants[i][available]`
  - `variants[i][images][j]`
  - `variants[i][attribute][...][attributeUuid]`
  - `variants[i][attribute][...][attributeValueUuid]`

#### Request payload shape for editing products
- Vendor action:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/actions/product.ts:177-201`
- Update-only additions from authoring hook:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts:410-430`

Adds:
- `_method=PUT`
- `removed_product_image_uuids[]`
- `removed_variant_uuids[]`
- `variants[i][removed_image_uuids][]`

#### Where variant rows are created, updated, deleted
- Backend create:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php:129-130`
- Backend update delete:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php:176-179`
- Backend update new/existing rows:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php:186-236`
- Variant row persistence:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Operations/Retail/RetailVariantOps.php:164-199`
- Vendor draft row deletion staging:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts:138-157`

#### How stock is entered today
- Product stock: not entered at product level.
- Variant stock:
  - variant grid input in vendor UI:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx:313-327`

#### How price is entered today
- Product base price:
  - create form:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx:101-116`
  - edit form:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx:118-133`
- Variant price:
  - variant grid input:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx:330-344`

#### How SKU is entered today
- Product SKU:
  - create form editable:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx:117-130`
  - edit form disabled:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx:134-147`
- Variant SKU:
  - not user-entered as a grid field
  - derived client-side from product SKU + variant name:
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts:26-36`
    - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts:75-84`

#### Bulk import behavior and required variant columns
- CSV definition:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php:17-34`
- Field guide:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php:84-101`
- Vendor import guidance UI:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx:556-575`

Variant columns required today:
- `variant_sku`
- `variant_price`
- `variant_stock`
- `variant_available`
- `variant_image_filenames`
- `variant_attributes_json`

#### Draft/publish behavior related to variants and stock
- Product defaults to draft:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductCreateData.php:73-74`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Data/Product/ProductUpdateData.php:63-64`
- Import explicitly forces `draft`:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportProcessor.php:573-580`
- Status update endpoint changes status without variant/stock sellability checks:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php:243-255`

### C. Consumer/mobile product detail flow

#### Product API response shape consumed by consumer/mobile
- Consumer show controller:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/ProductShowController.php:15-24`
- Consumer service response loader:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php:34-54`
- Consumer payload schema:
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/product/schemas/responsePayloads/ShowProductPayloadSchema.ts:4-10`
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/product/schemas/ProductWithVariantAndImageSchema.ts:6-10`
- Mobile payload schema:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/schemas/responsePayloads/ShowProductPayloadSchema.ts:4-13`
  - `/Users/apache/techbizz/bazzarify-app/modules/product/schemas/ProductWithVariantAndImageSchema.ts:6-11`

Current detail payload contains:
- `product`
- `currency.code`
- `product.images`
- `product.variants`

#### How selected variant is initialized
- `/Users/apache/techbizz/bazzarify-app/modules/product/hooks/useProductScreen.tsx:24-26`
  - `selectedVariant = product.variants?.at(0) || undefined`

#### Whether mobile assumes `variants[0]` exists
- Yes, for initialization.
- When absent, it falls back to `undefined`, and purchase logic becomes unavailable.

#### Whether Add to Cart requires selected variant
- UI path effectively yes:
  - `/Users/apache/techbizz/bazzarify-app/app/products/[uuid].tsx:97-107`
  - `canPurchase={selectedVariantCanSell}`
- Request builder itself allows `selectedVariant` to be omitted:
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/actions/cartService.ts:102-122`
- Runtime backend sellability still requires a concrete variant during inventory checks and checkout.

#### How availability is shown
- Mobile price component:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductPriceComponent.tsx:15-30`
- List/card inventory summary:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/utils/getProductInventorySummary.ts:3-40`

Behavior:
- selected variant => show variant availability
- no selected variant + variants exist => "Select a variant"
- no variants => "Unavailable"

#### How price is shown
- Mobile:
  - variant price if selected
  - otherwise product `base_price`
  - source: `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductPriceComponent.tsx:15`

#### How variant attributes/options are rendered
- Mobile selector:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductVariantSelector.tsx:14-46`
- Uses `variant.name` for customer-facing option label and style derivation.

#### What happens if variants array is empty
- Selector hidden:
  - `/Users/apache/techbizz/bazzarify-app/app/products/[uuid].tsx:73-79`
- `selectedVariant` stays undefined:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/hooks/useProductScreen.tsx:24-26`
- CTA disabled:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/hooks/useProductScreen.tsx:28-35`
  - `/Users/apache/techbizz/bazzarify-app/app/products/[uuid].tsx:99-107`
- Price component shows `"Unavailable"` with base price fallback.

#### What happens if one variant exists with empty attributes
- Current mobile code would still show selector because `variants.length > 0`.
- It would render an `"Option:"` label based on `variant.name`:
  - `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductVariantSelector.tsx:14-18`
- If `variant.name === ""`, the UI falls into `"Select the option"` text and derives invalid-ish style fragments from `variant.name.split("|")[0]`.

### D. Cart flow

#### Add to cart endpoint / request DTO
- Backend routes:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/cart/api.php:16-24`
- Add request validator:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/StoreCartItemRequest.php:17-38`
- Cart item DTO:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Cart/CartItemData.php:19-31`

Current request shape:
- `uuid` = product UUID
- `sku`
- `name`
- `variant_attrs` nullable with:
  - `uuid`
  - `sku`
  - `name`
- `qty_ordered`
- `unit_price`
- `row_discount`
- `row_tax`
- `row_shipping`
- `row_total`

#### Increment/decrement cart item logic
- Add:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Cart/AddLineItemController.php:38-49`
- Increment:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Cart/IncrementLineItemController.php:32-43`
- Decrement:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Cart/DecrementLineItemController.php:24-33`
- Remove:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Cart/RemoveLineItemController.php:24-33`

#### Cart item schema
- Backend DTO:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Cart/CartItemData.php:89-103`
- Consumer/mobile schema:
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/order/schemas/orderSchema.ts:78-116`
  - `/Users/apache/techbizz/bazzarify-app/modules/order/schemas/orderSchema.ts:72-111`

#### Cart item uniqueness rules
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:79-96`
  - uniqueness = `product.uuid + variant.uuid`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/CartLineId.php:16-20`
  - `line_id` is a hash of `productUuid:variantUuidOrNull`

#### Cart display mapping
- Backend inventory enrichment:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/CartResponseProjector.php:24-65`
- Mobile display:
  - `/Users/apache/techbizz/bazzarify-app/components/cart/CartItem.tsx`
  - `/Users/apache/techbizz/bazzarify-app/components/cart/checkout/OrderDetailsComponent.tsx`

#### Whether cart item requires `variant_uuid`
- Transport schema: no, `variant_attrs` is nullable.
- Runtime behavior: yes for sellable increment/add/order paths, because guard logic requires a concrete variant.

#### Whether cart item also stores `product_uuid`
- Yes. Product UUID is stored as top-level `uuid`.

#### Any validation that selected variant belongs to product
- Yes.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/InventoryAvailabilityGuard.php:27-36`
  - loads variant with both `variant_uuid` and `product_uuid`

#### Any validation that variant is active/purchasable
- Yes, indirectly through available-to-sell calculation.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/InventoryAvailabilityGuard.php:39-48`

### E. Checkout/order flow

#### Order creation logic
- Controller:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Order/PlaceController.php:31-50`
- Creator service:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:44-114`

Flow:
1. validate destination request
2. load cart
3. reject empty cart
4. open DB transaction
5. create order + address
6. create order items
7. reserve inventory per order item
8. clear cart after success

#### Reservation logic
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:145-167`

#### InventoryAvailabilityGuard or equivalent
- cart/add-increment guard:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/InventoryAvailabilityGuard.php:16-48`
- checkout/order path equivalent:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:173-196`

#### Whether checkout requires concrete `variant_uuid`
- Yes.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:177-180`

#### Order item schema
- Migration:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_010311_create_order_items_table.php:22-38`
- DTO:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Order/Item/OrderItemCreateData.php:12-27`

Order item stores:
- `orderable_uuid` = product UUID
- `orderable_type`
- `sku`
- `name`
- `variant_attrs` snapshot JSON
- qty and row money
- creator/store audit snapshot

#### Order item product/variant snapshots
- product snapshot:
  - `orderable_uuid`, `orderable_type`, `sku`, `name`
- variant snapshot:
  - `variant_attrs` JSON

#### Fulfillment payloads
- This audit did not find a separate fulfillment API contract in scope for this task.
- Reservation and order item data already encode variant-backed fulfillment identity through `variant_attrs` snapshot + `InventoryReservation.variant_uuid`.

#### Payment flow assumptions
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:52-58`
  - current flow resolves COD fee during order placement

#### Failure modes if `variant_uuid` is missing
- Cart add/increment:
  - guard throws validation error under `inventory`
- Checkout:
  - creator throws validation error under `variant`

### F. Inventory and reservation model

#### Inventory tables
- No separate stock table for products was found.
- Variant row itself stores stock and available flag:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2025_04_08_054020_create_variants_table.php:20-25`

#### Reservation tables
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_03_18_220000_create_inventory_reservations_table.php:16-41`

#### Whether reservations are variant-only
- Yes.
- Reservation FK is `variant_uuid`.

#### How `available_to_sell` is calculated
- Variant:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:126-136`
- Product aggregate:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php:158-168`

#### How reserved quantity is calculated
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php:119-124`
- Reservation active scope:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/InventoryReservation.php:78-87`

#### Whether inventory supports warehouse/location/vendor-level stock
- No warehouse/location stock layer was found.
- Store/vendor ownership exists for products/orders, but not as a separate inventory authority model.

#### Whether stock belongs globally to variants or vendor-specific offers
- Stock belongs to the variant row attached to a vendor-owned product.
- There is no separate offer table or product-level inventory overlay.

#### Any race-condition protection / locks / transactions
- Cart concurrency:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart/RedisCart.php:35-58`
- Checkout transaction:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:50-114`
- Variant row lock during checkout:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php:183-188`

### G. API contracts

#### Vendor create product
- URL/method:
  - `POST /api/v1/product-management/products`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php:28`
- Request shape:
  - top-level product fields + images + specs + variants array
- Response shape:
  - standard envelope with success message / empty payload
- Required fields:
  - `type`, `name`, `description`, `highlights`, `box_items`, `base_price`, `images`, `category`, `variants`
- Variant-related assumptions:
  - `variants` required
  - per-row sku/stock/price/available/images/attributes required
- Stock assumptions:
  - variant-level stock only

#### Vendor update product
- URL/method:
  - `PUT /api/v1/product-management/products/{product}`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php:28`
- Request shape:
  - same base product fields + variants array + removal arrays
- Response shape:
  - standard envelope with success message / empty payload
- Required fields:
  - `type`, `name`, `description`, `highlights`, `box_items`, `base_price`, `category`, `variants`
- Variant-related assumptions:
  - `variants` required
  - `removed_variant_uuids` optional but validated against product
- Stock assumptions:
  - variant rows remain stock authority

#### Vendor bulk import
- URLs/methods:
  - `GET /api/v1/product-management/product-imports/guide`
  - `GET /template`
  - `GET /catalog`
  - `GET /target-stores`
  - `POST /product-imports`
  - `POST /product-imports/{uuid}/validate`
  - `POST /product-imports/{uuid}/process`
  - `POST /product-imports/{uuid}/cancel`
  - `GET /product-imports/{uuid}`
  - `GET /product-imports/{uuid}/rows`
  - `GET /product-imports/{uuid}/error-report`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php:32-46`
- Request/response shape:
  - CSV+ZIP upload lifecycle with guide/template/catalog/readiness contracts
- Required fields:
  - product and variant CSV columns, including required variant columns
- Variant assumptions:
  - every import row carries variant data
- Stock assumptions:
  - `variant_stock` required

#### Product detail
- URL/method:
  - `GET /api/v1/consumers/product/{product}`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/api.php:36`
- Response shape:
  - `product`
  - `currency.code`
- Variant assumptions:
  - `product.variants` included
- Stock assumptions:
  - variant rows carry concrete stock; product fields expose aggregate availability

#### Product listing
- URL/method:
  - `GET /api/v1/consumers/search/product`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/api.php:32-35`
- Response shape:
  - `products`
  - `currency`
  - `metadata`
- Variant assumptions:
  - search metadata and filters are variant-driven for attribute filters
- Stock assumptions:
  - product aggregate availability computed from variants

#### Cart add/update/remove
- URLs/methods:
  - `GET /api/v1/consumers/cart/items`
  - `POST /api/v1/consumers/cart/items`
  - `POST /api/v1/consumers/cart/items/increment`
  - `POST /api/v1/consumers/cart/items/decrement`
  - `POST /api/v1/consumers/cart/items/remove`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/cart/api.php:16-24`
- Request shape:
  - product UUID top-level
  - nested `variant_attrs` nullable
  - qty and money snapshots
- Response shape:
  - `cart.items[]`
  - `cart.totals`
- Required fields:
  - add: `uuid`, `sku`, `name`, qty, money fields
  - increment/decrement/remove: `line_id`, `uuid`, qty as needed
- Variant assumptions:
  - runtime increment/add requires concrete `variant_attrs.uuid`
- Stock assumptions:
  - guard checks variant `available_to_sell`

#### Checkout/order create
- URL/method:
  - `POST /api/v1/consumers/orders/place`
  - route source: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/routes/cart/api.php:25-28`
- Request shape:
  - delivery destination only; cart loaded server-side
- Response shape:
  - `cart: null`
  - `orderTotals`
- Required fields:
  - either `saved_address_id` or `shipping_information`
- Variant assumptions:
  - every cart line must already have a concrete variant UUID
- Stock assumptions:
  - reservations created against `variant_uuid`

### H. Required architecture changes

#### Target invariant
- Keep `Variant` as the internal sellable SKU / concrete product.
- Every purchasable product must have at least one variant row.
- Optionless products should have exactly one internal variant row and zero attribute rows.
- Product parent must not become the stock authority.

#### Smallest safe migration path
1. **Backend create/update invariant**
   - allow vendor create/update flows to omit manual variants
   - synthesize one internal variant on create when none are submitted
   - enforce "product must not end up with zero concrete SKUs" on update
2. **Frontend authoring split**
   - add an optionless-product path in vendor authoring
   - collect the single SKU's stock/price/availability in a simplified internal-SKU editor
   - still serialize to `variants[]` at backend boundary, or let backend synthesize if omitted
3. **Frontend display split**
   - consumer/mobile continue receiving `variants`
   - hide selector when product has exactly one variant and that variant has no attributes/options
   - silently auto-bind that internal SKU for cart and checkout
4. **Publish guard**
   - prevent active/published status if product has zero concrete variants
5. **Backfill / reconciliation**
   - repair any existing products with zero variants before rollout

#### Why this is the smallest safe path
- It preserves:
  - cart line identity
  - reservations
  - checkout locks
  - order snapshots
  - aggregate product availability logic
- It avoids:
  - product-level stock introduction
  - dual inventory authority
  - order/cart schema redesign

### I. Naming recommendations
- Recommendation: keep current code/database naming as `Variant` for the first refactor.
- Recommended architectural alias in docs/conversation: `Variant = internal concrete SKU / sellable item`.
- If a future rename is pursued, `ProductSku` is the clearest candidate.
- I do not recommend renaming immediately because:
  - the current code is already deeply variant-based across inventory, cart, and orders
  - rename churn would widen the risk surface without changing runtime behavior

### J. Risk list

#### Existing products with zero variants
- High risk.
- Current product aggregate availability becomes `null`.
- Mobile purchase flow becomes unavailable.
- Checkout cannot reserve inventory without a concrete variant UUID.

#### Existing products with one variant
- Medium risk.
- Likely easiest migration shape.
- Must distinguish between:
  - single real optioned SKU
  - single optionless internal SKU

#### Existing products with multiple variants
- Medium risk.
- Existing behavior should be preserved.
- Main frontend risk is accidentally hiding selectors too broadly.

#### Variant deletion effects on carts/orders
- Medium to high risk.
- Existing carts may retain stale variant UUIDs.
- Increment/add/order placement can fail if variant row was removed.
- Historical orders are safer because order items snapshot `variant_attrs`.

#### Stock migration risks
- High if product-level stock is introduced.
- Low if stock remains variant-only and optionless products simply gain one internal variant row.

#### Mobile crash / broken UI risks
- High.
- Current selector and label logic are tied to `variant.name`.
- One internal optionless SKU needs explicit selector suppression and label-safe handling.

#### API backward compatibility risks
- Medium.
- Safe path is to keep returning `variants` arrays and adjust interpretation, not remove them.

#### Vendor draft/publish risks
- Medium.
- Current `updateStatus` endpoint does not validate sellability or variant presence.

#### Bulk import risks
- High if changed in the same slice.
- Current import contract is deeply variant-centric and should probably remain so in phase 1.

#### Order history risks
- Low.
- Historical order item snapshots already preserve product and variant identity at purchase time.

## 3. Current Data Flow Diagrams

### Vendor create / edit
```text
Vendor Create/Edit UI
  -> useProductAuthoring()
  -> Zod create/update schema
  -> FormData builder
  -> POST/PUT /api/v1/product-management/products
  -> CreateProductRequest / UpdateProductRequest
  -> ProductStrategyResolver -> RetailProductStrategy
  -> Product row
  -> Variant rows
  -> VariantAttribute rows
  -> Product / Variant images
```

### Consumer / mobile detail
```text
GET /api/v1/consumers/product/{product}
  -> ProductShowController
  -> ProductService::show()
  -> Product + variants + images + aggregate availability
  -> consumer/mobile payload schemas
  -> mobile useProductScreen()
  -> selectedVariant = variants[0]
```

### Cart
```text
Mobile selectedVariant
  -> makeCartItem(product.uuid, variant_attrs.uuid?)
  -> consumer proxy /cart/items
  -> backend StoreCartItemRequest
  -> InventoryAvailabilityGuard(product_uuid, variant_uuid)
  -> Redis cart store
```

### Checkout / reservation
```text
Place order
  -> load cart
  -> Creator::createFromCart()
  -> create Order
  -> create OrderItem (product snapshot + variant_attrs snapshot)
  -> resolve Variant by variant_attrs.uuid
  -> lockForUpdate()
  -> create InventoryReservation(variant_uuid)
```

### Availability projection
```text
Variant.stock + Variant.available + active reservations
  -> Variant.available_to_sell
  -> Product.available_to_sell aggregate
  -> consumer/mobile list/detail payloads
  -> cart inventory projector
```

## 4. Proposed Target Architecture

### Canonical ownership
- `Product` remains catalog/display parent.
- `Variant` remains the internal sellable SKU / concrete item.
- `InventoryReservation` remains variant-only.
- Product availability remains derived from child variant availability.

### Optionless product rule
- If a product has no customer-selectable options:
  - it still gets exactly one internal variant row
  - that variant has zero `variant_attributes` rows
  - frontend hides selector
  - cart/order/inventory still use that variant UUID internally

### What does not change
- No product-level stock column
- No second inventory system
- No checkout rewrite to product-level identity
- No fake customer-facing "default variant" label

## 5. Exact Refactor Phases

### Phase 1: Backend invariant support
- Widen create/update boundary so manual variant omission is allowed.
- Backend auto-creates one internal variant when a product would otherwise have none.
- Add explicit invariant: no sellable product may end up with zero concrete variants.
- Leave cart/order/reservation internals unchanged.

### Phase 2: Vendor authoring UX
- Add an explicit optionless-product path.
- Replace mandatory matrix authoring with a simple internal-SKU editor for:
  - price
  - stock
  - availability
  - optional image policy
- Keep attribute-driven multi-variant authoring for real optioned products.

### Phase 3: Consumer/mobile selector logic
- Detect the "one optionless variant" case.
- Hide selector in that case.
- Auto-bind the internal variant for CTA and cart construction.
- Keep selector for:
  - multiple variants
  - single variant with meaningful customer-selectable attributes if product policy demands it

### Phase 4: Status/publish safeguards
- Add backend publish invariant:
  - product must have at least one valid concrete variant
- Decide whether publish also requires:
  - active variant
  - non-zero stock
  - image completeness

### Phase 5: Data repair and hardening
- Backfill/repair products with zero variants.
- Reconcile stale carts if variant deletions invalidate cart lines.
- Add monitoring/tests for zero-variant regressions.

## 6. Database Migration Plan

### Phase 1 DB plan
- Reuse existing `variants` table for optionless SKUs.
- Reuse existing `variant_attributes` table with zero rows for optionless SKUs.
- Reuse existing `inventory_reservations` table.
- No product-level stock or availability column additions.

### Data migration / backfill
- Identify products with zero variants.
- For each product that should remain sellable:
  - create one internal variant row
  - seed `price`, `stock`, `available` from approved migration logic
  - create zero `variant_attributes` rows

### Optional later metadata
- A marker such as `is_optionless_internal` could help querying/admin UX later, but it is not required for the first safe rollout.

## 7. API Compatibility Plan

### Keep stable
- Product detail response continues to include `variants`.
- Cart contracts continue to carry `variant_attrs.uuid`.
- Order placement continues to resolve and reserve by variant UUID.
- Product list/detail aggregate availability remains variant-derived.

### Change carefully
- Vendor create/update requests may eventually make `variants` optional at the authoring boundary.
- Backend may synthesize missing internal SKU rows.
- Publish/status endpoint should gain sellability validation.

### Avoid
- Removing `variants` from payloads.
- Changing cart/order contracts to product-only identity.
- Introducing product-stock fields into public contracts.

## 8. Frontend Behavior Plan

### Vendor
- Add an authoring branch for products without customer-selectable options.
- Replace mandatory grid/matrix UX with single-SKU internal editor in that branch.
- Preserve multi-option grid for real optioned products.

### Consumer/mobile
- Render selector only when the product truly has customer-selectable choices.
- For one optionless internal SKU:
  - hide selector
  - auto-select it internally
  - use its price and availability
  - do not display an option label

### Cart display
- Continue showing variant details when meaningful.
- For optionless internal SKUs, suppress empty/fake labels in cart/order detail UIs.

## 9. Test Plan

### Backend
- Create product without variants -> internal variant auto-created.
- Update product removing all variants -> invariant preserved.
- Optionless product detail -> one variant returned, zero attributes.
- Cart add/increment for optionless product -> uses internal variant UUID.
- Checkout for optionless product -> reservation row created against internal variant UUID.
- Search/detail availability -> product aggregate equals internal variant availability.
- Publish transition -> blocked if no concrete SKU exists.

### Vendor
- Create optionless product without matrix UI.
- Edit optionless product preserves internal SKU fields.
- Convert optionless product to multi-option product.
- Convert multi-option product to optionless product, if supported.
- Variant inspection screen displays one internal SKU safely.

### Consumer/mobile
- Product with zero variants (legacy/bad state) does not crash; shows safe non-purchasable state.
- Product with one optionless internal variant:
  - no selector
  - correct price
  - correct availability
  - add to cart works
- Product with multiple variants:
  - selector still visible
  - current flow preserved

### Regression focus
- Cart item uniqueness remains product+variant based.
- Removed/deleted variant behavior does not corrupt existing carts.
- Bulk import remains stable if not changed in phase 1.

## 10. Open Questions That Must Be Answered Before Implementation
- What internal `variant.name` should an optionless SKU use so backend/debug/admin tooling stays readable while frontend can hide it cleanly?
- Should optionless SKU price mirror `product.base_price`, or should one become purely presentational and the other authoritative?
- When converting between optionless and multi-option products, what is the exact migration policy for stock, images, and SKU continuity?
- Should publish require:
  - at least one concrete variant,
  - at least one active variant,
  - or also positive stock?
- Does phase 1 intentionally leave bulk import variant-centric?
- Are there already live products with zero variants that require backfill before frontend rollout?
- Should a single variant with real attributes still display a selector, or should selector visibility depend strictly on selectable attribute presence?
- Do any downstream admin/fulfillment/reporting tools assume variant attributes are always non-empty?

## Directional Conclusion
The smallest safe refactor is not to remove variants from the commerce core. It is to formalize what the codebase already implies: `Variant` is the concrete SKU / sellable item, and even an optionless product must still own one internal variant row. The implementation work should therefore focus on:

1. vendor authoring UX,
2. backend invariant enforcement and internal variant synthesis,
3. selector suppression and silent internal-SKU binding in consumer/mobile,
4. sellability and publish hardening,
5. zero-variant data repair.
