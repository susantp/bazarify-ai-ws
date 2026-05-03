# Product/SKU Architecture Current State

## Source Of Truth
This document is the primary current architecture reference for the Product/SKU refactor.

## Core Definitions
- `Product` is the catalog and display parent.
- `Variant` is the internal concrete SKU and sellable item.
- Every purchasable product has at least one `Variant`.
- An optionless product still has exactly one internal `Variant` with zero customer-selectable attributes.
- Vendor-facing "no variants" now means "no customer-selectable options", not "no internal SKU".

## Inventory And Sellability
- Product-level stock was intentionally not introduced.
- Stock, price, availability, reservations, and fulfillment remain owned by `Variant`.
- Product availability is still derived from aggregated variant availability.
- `ProductType` was not reused for this distinction.

## Commerce Runtime Invariants
- Cart, checkout, order creation, inventory reservations, and fulfillment remain `variant_uuid`-based internally.
- A cart line is still identified by product UUID plus concrete variant UUID.
- If the client omits `variant_uuid` and the product has exactly one concrete SKU, the backend auto-resolves that internal variant before the cart line is stored.
- If the client omits `variant_uuid` and the product has multiple concrete SKUs, the backend rejects the request and requires customer selection.
- Products with zero concrete SKUs cannot be activated.

## Optionless Product Rules
- Optionless products must serialize one real SKU row with concrete `sku`, `price`, `stock`, and `available`.
- Optionless products do not create `variant_attributes` rows.
- Bulk import now supports optionless products by accepting a single row whose concrete SKU fields live in `variant_sku`, `variant_price`, `variant_stock`, and `variant_available`, while `variant_attributes_json` may be `{}` or empty.
- The downloadable bulk-import template now includes a live optionless sample row so vendors can see a valid `variant_attributes_json = {}` example in the real template path.
- Under the current import image policy, product and SKU image filenames are still required in import payloads even for optionless rows.
- `specifications_json` remains keyed by canonical `specification_key` values from `specifications.csv`.
- `specifications.csv` now includes `specification_label` and `specification_type` as readability/reference columns for vendors.
- Backward compatibility: import preflight accepts specification UUID aliases as input keys and normalizes them back to canonical `specification_key` values.
- Customer-facing UI must not show fake "Default Variant" labels or fake default attributes.
- Cart and order displays should suppress internal SKU labels when they only mirror the product name.

## API Shape
- `product.variants[]` remains in product detail responses.
- Product detail remains the SKU-selection source of truth for consumer/mobile flows.
- Product list and search payloads may stay summary-oriented when listing pages do not need SKU selection.
- Product detail responses may also include additive `selection` metadata:
  - `requires_customer_selection: boolean`
  - `auto_resolvable_variant_uuid: string | null`
- This metadata is additive only; older variant-centric consumers remain compatible.
