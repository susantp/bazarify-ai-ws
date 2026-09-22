# Mobile design-system Slice 8 — implementation

## Problem statement

The edit-profile route still used raw text, icon color constants, and a raw
touchable action for its visible title, image action, and update action.

## Scope

- Use the owned `Text` primitive for the password-section title.
- Use the owned `Icon` adapter for the image action's themed icon.
- Use the owned `Button` for the profile update action.
- Preserve existing profile inputs, user-profile reads, and update callback.

## Boundaries

- One route only; no broad form or NativeWind migration.
- No API/auth/data-fetching changes.
- Host dependency/build-script edits are excluded.
