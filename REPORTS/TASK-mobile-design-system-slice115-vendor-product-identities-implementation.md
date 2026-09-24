# Mobile design-system Slice 115 — vendor product identities implementation

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

The two marketplace vendor product lists used random UUID fallbacks and nested positional card keys even though the shared product response requires a stable product UUID.

## Confirmed facts

- `TProductSearchPayload` product rows are derived from `OmittedProductWithImagesSchema`, which requires a non-null UUID string.
- `InfiniteProductGrid` passes each item to its `keyExtractor`, which is the list's row-identity contract.
- Both components are used by the marketplace vendor-store routes.

## Assumptions

- The shared API product UUID remains unique and stable, as enforced by the product schema and domain contract.

## Root cause analysis

Legacy defensive fallbacks allowed list keys to change between renders; nested index keys also tied card identity to item position.

## Affected modules

- `modules/vendor/components/VendorProducts.tsx`
- `modules/vendor/components/VendorTopProducts.tsx`

## Solution strategy

Use `item.uuid` directly in each `InfiniteProductGrid` key extractor. Remove the unused random UUID imports and let `FlatList` apply the key extractor without assigning a second positional key to each `ProductCard`.

## Side effects

List identity follows the existing product-domain UUID. Headings, product data, card props, pagination, and layout are unchanged.

## Verification steps

See `REPORTS/TASK-mobile-design-system-slice115-vendor-product-identities-verification.md`.
