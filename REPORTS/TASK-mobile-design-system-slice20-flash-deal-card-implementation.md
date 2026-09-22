# Mobile design-system Slice 20 — Flash-deal card implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice20-flash-deal-card`
Feature commit: `8a8fa4e`
Story branch: `mobile-design-system/main`
Story merge: `2af63d0`

## Scope

- Migrate the Home `FlashDealsProductCard` from raw React Native/NativeWind
  presentation to owned `Pressable`, `Box`, `Text`, and `Image` contracts.
- Keep responsive dimensions from the existing screen-dimension atom.
- Keep product route parameters and inventory summary presentation data-driven.
- Add a focused route and presentation contract test.

## Preserved behavior

- Pressing a card still routes to `/products/[uuid]` with the same UUID.
- The fixed discount badge remains visible.
- Inventory messages remain conditional and unavailable products remain dimmed.

## Branch result

The feature branch was pushed and merged into the long-running story branch
with a no-fast-forward merge. `release-next` was not changed.
