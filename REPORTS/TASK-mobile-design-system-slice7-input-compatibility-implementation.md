# Mobile design-system Slice 7 — implementation

## Problem statement

The shared `TextInputV1` component still owned raw text-input layout and
border styling, even though the owned design system already had a token-backed
`Input` control.

## Scope

- Delegate `TextInputV1` to the owned `Input` control.
- Preserve the legacy `legend` prop as the owned input label.
- Preserve native `TextInputProps` and forwarded refs.
- Add a focused compatibility test.

## Boundaries

- No route, API/auth, or data-fetching changes.
- No broad screen migration in this slice; existing callers continue to import
  `TextInputV1`.
- Host dependency/build-script edits are excluded.
