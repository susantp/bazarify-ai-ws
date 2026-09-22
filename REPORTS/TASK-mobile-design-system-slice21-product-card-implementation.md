# Mobile design-system Slice 21 — Product card implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice21-product-card`
Feature commit: `5fc2b11`
Story branch: `mobile-design-system/main`
Story merge: `c8b04d2`

## Scope

- Migrate the shared `ProductCard` from raw React Native/NativeWind presentation
  to owned `Pressable`, `Box`, `Text`, and `Image` contracts.
- Preserve responsive column sizing and inventory-driven visual states.
- Keep the existing product route parameters and optional free-delivery slot.
- Add a focused navigation and inventory contract test.

## Preserved behavior

- Pressing a card still routes to `/products/[uuid]` with the same UUID.
- Product name, base price, inventory message, image, and unavailable opacity
  remain visible under the same conditions.
- Existing Home, vendor, and search callers keep the same `item`/`cols` API.

## Branch result

The feature branch was pushed and merged into the long-running story branch
with a no-fast-forward merge. `release-next` was not changed.
