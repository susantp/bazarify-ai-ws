# Inventory Product Card Availability Analysis

## Problem
- Inventory was visible on product detail and cart rows, but not early enough on list/search/home/category cards.
- List payloads should not carry full variant arrays only to show stock hints.

## Decision
- Expose compact product-level inventory summary on backend product summaries:
  - `available_to_sell`
  - `can_purchase`
  - `low_stock`
- Keep UI derivation in the app so cards can render `Out of stock` and `X left` consistently from the same summary.
