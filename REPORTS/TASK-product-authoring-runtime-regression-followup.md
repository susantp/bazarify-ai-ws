# Product Authoring Runtime Regression Follow-up

Date: 2026-03-22

## Trigger
- Visiting the vendor product edit screen still failed after the bootstrap refactor, first showing:
  - `Error: An unsupported type was passed to use(): undefined`
- After resetting the dev server, the real blocking error surfaced:
  - CSS parse failure generated from a malformed `data-[...open]:border-primary!` selector in `globals.css`

## Actual Cause
- The source-level `DateRangeFilter` trigger had already been moved off the problematic utility token.
- The remaining failure came from stale `.next.stale.*` directories that were still inside `/Users/apache/techbizz/bazzarify-vendor`.
- Tailwind v4/Turbopack content scanning can re-ingest stale generated class tokens if those stale build directories remain under the repository root.

## Action Taken
- Updated [/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DateRangeFilter.tsx](/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DateRangeFilter.tsx) to use explicit `open` state styling rather than relying on the fragile data-attribute utility path.
- Moved stale `.next.stale.*` directories out of the vendor repository root.
- Restarted the vendor dev server from a clean `.next` state.

## Verification
- Vendor dev server booted cleanly on `3001`
- `HEAD /products/:uuid/edit` no longer returned a 500 compile failure
- unauthenticated request now redirects to `/login`, which confirms the route is compiling again

## Operating Note
- Do not keep stale `.next*` artifact directories inside the vendor repository root when debugging Tailwind/Turbopack issues. Move them outside the repo if they need to be preserved.
