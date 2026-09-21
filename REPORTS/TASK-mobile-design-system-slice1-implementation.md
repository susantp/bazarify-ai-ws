# Mobile design-system Slice 1 implementation

Date: 2026-09-21
Mode: IMPLEMENTATION
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Base: `release-next` at `d48a513`
Feature branch: `codex/mobile-design-system-slice1` at `2f0b98b`
Story branch: `mobile-design-system/main` at `2f0b98b`

## Scope

This bounded slice implements the owned native theme boundary and the two
cross-platform blockers found during the audit. It does not migrate the
existing NativeWind call sites yet; that remains the next migration slice after
this gate.

## Changes

- Added typed Bazarify spacing, radius, typography, light/dark color tokens and
  `BazarifyThemeProvider` under `components/design-system/theme`.
- Mounted the provider inside the existing core provider tree without changing
  auth bootstrap, React Navigation theme ownership, or query-client behavior.
- Added a generic `Carousel` using React Native `FlatList`, paging, stable keys,
  responsive `useWindowDimensions`, autoplay cleanup, and accessibility state.
- Replaced the native-only `react-native-pager-view` implementation used by
  `ImageSlider` and removed that dependency from `package.json` and `bun.lock`.
- Replaced the platform-sensitive Lexical runtime converter with a pure typed
  converter for the product-description node subset used by the app, so the
  same presentation contract can run on native and React Native Web.
- Added focused converter coverage for headings, paragraphs, list items, links,
  and plain-text fallback.
- Removed the global `image-size@2` override that conflicted with Metro's v1
  callable API. Bun now resolves Metro's patched `image-size@1.2.1`, preserving
  the security fix while restoring Expo asset bundling.
- Disabled Metro package exports in the app config so the browser uses Jotai's
  React Native-compatible CJS entry instead of an untransformed `import.meta`
  ESM entry.

## Preserved boundaries

No route, auth, API, consumer-proxy, product rule, or marketplace business
logic was changed. No standalone state-machine or styling framework was added.
The current NativeWind/Tailwind migration is intentionally not mixed into this
slice; existing screens continue to render while the owned layer is introduced.
