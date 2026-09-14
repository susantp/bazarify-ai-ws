# Domain
Auth And Session Lifecycle

## Summary
Authentication is a cross-repository lifecycle, not a single-screen event. Stable behavior comes from centralizing auth-state ownership, separating transport parsing from domain mutation, and giving auth-transition navigation a single authority.

## Architectural Invariant
- Auth state must be derived by a centralized lifecycle authority before protected UI renders.
- Auth-transition navigation belongs to one resolver authority, not multiple guards, callbacks, or startup redirects competing at once.
- External callback/query/cookie data must be normalized before any auth/session state mutation.

## Common Failure Modes
- Bootstrap deadlock when the auth bootstrap hook is mounted only after auth status leaves `unknown`.
- Flicker or invalid routing when multiple layers navigate on auth change.
- OAuth success with navigation failure because callback routing ownership diverges from resolver ownership.
- Components or guards reading storage directly instead of consuming centralized runtime auth state.

## Affected Repositories Or Modules
- `bazzarify-app`
  - `modules/auth/**`
  - `modules/core/**`
  - `app/(guest)/**`
  - `app/(public)/**`
  - `app/(private)/**`
- `bazzarify-consumer`
  - `src/app/api/v1/auth/**`
- `bazzarify-vendor`
  - session and auth helpers where vendor auth boundary mirrors backend session authority

## Implementation Anchors
- Mobile auth transition authority:
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/components/AuthTransitionResolver.tsx`
- Mobile centralized auth state:
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/atoms/authStatusAtom.ts`
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/providers/coreProviders.tsx`
- OAuth transport normalization:
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/transport/normalizeOAuthCallback.ts`
  - `/Users/apache/techbizz/bazzarify/src/mobile/modules/auth/domain/AuthCompletionEvent.ts`
- Consumer OAuth callback boundary:
  - `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/callback/route.ts`
  - `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/redirect/route.ts`

## Source References
- `MEMORY/behavioral-inconsistencies/auth-bootstrap-deadlock.md`
- `MEMORY/behavioral-inconsistencies/auth-transition-authority.md`
- `MEMORY/behavioral-inconsistencies/auth-lifecycle-temporal-ownership-diagnostic-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/google-oauth-login-instability-root-cause.md`
- `MEMORY/behavioral-inconsistencies/mobile-oauth-structural-auth-ownership-implementation-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/oauth-callback-router-mount-before-auth-ownership-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/oauth-first-paint-neutralization-implementation-2026-02-18.md`
- `MEMORY/behavioral-inconsistencies/oauth-transport-normalization-implementation-2026-02-18.md`
- `KNOWLEDGE/INVARIANTS.md`
- `MAP/behavior-map.md`
