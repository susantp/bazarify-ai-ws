# Mobile design-system Slice 18 — Delivery bar implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice18-delivery-bar`
Feature commit: `d6cd1e6`
Story branch: `mobile-design-system/main`
Story merge: `aae4f86`

## Scope

- Replace the Home `DeliveryBar` NativeWind/raw layout with owned design-system
  primitives and a typed style boundary.
- Add the semantic `locationBar` color to the owned theme tokens.
- Keep the location chooser modal and address/error callbacks in the existing
  domain component.
- Update the Home route to use the style contract instead of a NativeWind
  class string.

## Preserved behavior

- Location errors still show the restart message and Refresh Location action.
- A resolved address still renders its formatted address; loading still shows
  Location loading.
- Pressing the content still opens the existing bottom address chooser modal.

## Branch result

The feature branch was pushed and merged into the long-running story branch
with a no-fast-forward merge. `release-next` was not changed.
