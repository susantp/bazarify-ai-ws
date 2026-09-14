# Domain
Frontend State And Routing

## Summary
Frontend correctness depends on structural ownership, not reactive patching. UI trees should mount according to capability and auth domain, while components consume centralized runtime state instead of reading transport or storage directly during render.

## Architectural Invariant
- Route capability is structural: public routes stay mounted, guest routes are guest-only, and private routes mount only when authenticated.
- Components must derive auth-dependent behavior from centralized runtime state, not direct storage reads.
- SSR/client first render must be deterministic; client-only data must not change initial render output.

## Common Failure Modes
- Profile flicker from focus-driven auth guards resetting render state.
- Guest/public domain regressions after tree splits or stale path assumptions.
- Hydration mismatch when render output depends on browser-only cookie reads during SSR.
- Navigation breakage from legacy route-name assumptions after structural routing changes.

## Affected Repositories Or Modules
- `bazzarify-app`
  - route groups under `app/`
  - `modules/core/utils/authGuard.tsx`
  - UI components that branch on auth state
- `bazzarify-vendor`
  - `src/app/(auth)/**`
  - `src/modules/core/components/client/CookieConsentBanner.tsx`
  - store-entry route guards

## Implementation Anchors
- Mobile route-group structure:
  - `/Users/apache/techbizz/bazzarify/src/mobile/app/(guest)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify/src/mobile/app/(public)/(tabs)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify/src/mobile/app/(private)/(tabs)/_layout.tsx`
- Mobile runtime auth-driven components:
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/components/ProductPageBottomView.tsx`
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/user/components/DeliveryAddressPicker.tsx`
- Vendor hydration-safe UI boundary:
  - `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/components/client/CookieConsentBanner.tsx`
  - `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`

## Source References
- `MEMORY/behavioral-inconsistencies/address-create-redirect-to-profile-from-cart-flow.md`
- `MEMORY/behavioral-inconsistencies/component-auth-dependency-report.md`
- `MEMORY/behavioral-inconsistencies/guest-domain-access-regression.md`
- `MEMORY/behavioral-inconsistencies/guest-root-path-oscillation-after-auth-tree-split.md`
- `MEMORY/behavioral-inconsistencies/guest-root-path-oscillation-fixed.md`
- `MEMORY/behavioral-inconsistencies/mobile-auth-flow-architecture-profile-flicker.md`
- `MEMORY/behavioral-inconsistencies/mobile-navigation-name-based-compatibility-audit.md`
- `MEMORY/behavioral-inconsistencies/mobile-navigation-stabilization-addendum-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/mobile-routing-structure-compatibility-report.md`
- `MEMORY/behavioral-inconsistencies/mobile-structural-auth-ownership-completion.md`
- `MEMORY/behavioral-inconsistencies/vendor-product-store-guard-and-auth-layout-hydration-diagnostic-2026-02-22.md`
- `MEMORY/behavioral-inconsistencies/vendor-store-guard-and-cookie-hydration-implementation-2026-02-22.md`
- `KNOWLEDGE/INVARIANTS.md`
