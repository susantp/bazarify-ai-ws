# Mobile design-system Slice 115 — vendor product identities plan

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

The two marketplace vendor product lists generate a new random render key when a product UUID is absent and add an array index as an inner card key. Product identity is already required by the shared product response schema, so those fallbacks undermine stable list identity.

## Confirmed facts

- The current story branch is `mobile-design-system/main` at `1e83934116f1041ce75953a80c22e639b5f37340`.
- `TProductSearchPayload` is based on `OmittedProductWithImagesSchema`; its product UUID is required and validated as a UUID string.
- `VendorProducts` and `VendorTopProducts` are used by the marketplace routes `app/vendor/[vendorUuid]/products.tsx` and `app/vendor/[vendorUuid]/index.tsx`.
- Both list components import `randomUUID` for `keyExtractor`, and each nested `ProductCard` receives its array index as a React key.
- The source plan's vendor/store boundary calls for removing generated keys from production paths.

## Assumptions

- Product API UUIDs remain the stable unique identity for these two lists.
- The generic `InfiniteProductGrid` owns row identity through `keyExtractor`; its renderer does not need a second key.

## Root cause analysis

The lists retained a defensive random fallback despite the response schema requiring UUIDs. This creates a different key whenever the fallback executes. The nested cards also receive positional keys, which can cause identity churn when list contents shift.

## Affected modules

- `modules/vendor/components/VendorProducts.tsx`
- `modules/vendor/components/VendorTopProducts.tsx`

No route, API schema, data source, or product-card behavior changes are planned.

## Solution strategy

Use `item.uuid` as the list key extractor, remove the random UUID imports, and let the list own row keys by removing the nested index key. Preserve selection, pagination, product-card props, headings, and layout.

## Side effects

Rows with schema-valid products keep stable domain IDs across refreshes. Invalid/null items remain governed by the list's existing filtering and response parsing behavior.

## Verification steps

- TypeScript check and focused vendor product-list regression tests if the existing test harness supports the list contract.
- Touched-file Prettier and lint; `git diff --check`.
- Confirm no generated or positional React keys remain in the two production list components.
- Record implementation and verification in paired Slice 115 reports.
