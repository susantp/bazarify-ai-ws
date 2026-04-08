# Task: Mobile Product Detail Variant Availability Completion Plan

Date: 2026-04-09

## Plan
- Add variant `available_to_sell` to backend consumer product-detail projection.
- Add one focused backend consumer feature test proving the detail payload includes variant `available_to_sell`.
- Tighten the consumer product-detail variant schema so `available_to_sell` is required.
- Tighten the Expo product-detail variant schema so `available_to_sell` is required.
- Remove app-side fallback expressions that only existed because the field was previously optional.
- Keep the slice limited to product detail; do not widen into list/search/cart inventory work.

## Verification
- Run the focused backend consumer feature test inside `frankenphp`.
- Run `bunx tsc --noEmit` in `bazzarify-consumer`.
- Inspect the Expo app diff and note the global type-check caveat if unrelated errors still block full app-wide `tsc`.
