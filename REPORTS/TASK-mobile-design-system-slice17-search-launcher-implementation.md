# Mobile design-system Slice 17 — Search launcher implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice17-search-launcher`
Feature commit: `091365a`
Story branch: `mobile-design-system/main`
Story merge: `cd06f91`

## Scope

- Add the owned `SearchLauncher` composition under the design-system
  compositions boundary.
- Move the Home search pill, logo, back overlay, and press interactions from
  NativeWind/raw primitives into token-backed owned primitives.
- Keep `SearchBox` as the route-aware adapter so existing `TopBar` callers and
  router behavior remain stable.
- Update the existing Home header test harness to provide the design-system
  theme required by the owned composition.

## Preserved behavior

- The search control still routes to `/search`.
- The independent back control still appears when the router can go back and
  invokes the existing guarded back/fallback behavior.
- `TopBarIcons`, cart routing, and the existing Home header contract are
  unchanged.

## Branch result

The feature branch was pushed and merged into the long-running story branch
with a no-fast-forward merge. `release-next` was not changed.
