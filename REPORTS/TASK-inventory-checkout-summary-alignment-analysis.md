# Inventory Checkout Summary Alignment Analysis

## Problem
- Product detail, cart rows, and product cards already surfaced inventory state, but checkout and payment summary screens still behaved as if every cart line were placeable.

## Decision
- Reuse the existing cart-item inventory snapshot already returned by backend and proxy.
- Do not add another backend contract when the current cart payload is already authoritative enough.
- Gate checkout/payment UX from the same cart item inventory state:
  - show blocking warnings for unavailable items
  - disable checkout continuation when blocked
  - keep payment from proceeding if cart has become invalid
