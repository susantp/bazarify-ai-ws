# Mobile Auth Flow Architecture Report: Profile Flicker

Date: 2026-02-17  
Status: Resolved in code (2026-02-17)  
Scope: Mobile app only (`bazzarify-app`)

## Executive Conclusion
- Current architecture category: **reactive redirect guards on layouts (post-mount)**.
- Profile flicker is caused by guard lifecycle timing, not by a single broken route.
- The current model can be improved, but a deterministic flicker-free result across focus/resume/deep-link flows requires a root auth-resolution gate (or conditional tree) rather than per-layout post-mount redirects.
- Recommended target for this repo: **Option B (centralized auth resolution gate at root)**, with current segment-scoped guard invariant retained during migration and later made redundant.

## 1) Current Architecture Classification + Evidence
The app uses **reactive layout guards**:

1. `AuthGuard` runs `useFocusEffect` and performs `router.replace(...)` after mount/focus:
   - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
2. Guard wrappers are mounted in tab-layout groups:
   - guest: `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/_layout.tsx`
   - account: `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`
   - cart: `/Users/apache/techbizz/bazzarify-app/app/(tabs)/cart/_layout.tsx`
3. Auth resolution is not used to choose navigator tree at root:
   - root stack always mounts through `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
   - app bootstrap gates startup readiness only (`ready`), not route-group mounting by auth state:
     - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
     - `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`

This is not a conditional auth tree and not a pre-navigation resolver model.

## 2) Guard Entry Points And Redirect Rules

### Entry points
- Guest stack layout wraps with `AuthGuard requireAuth={false} basePath="/guest"`:
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/_layout.tsx`
- Account stack layout wraps with `AuthGuard requireAuth={true}`:
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`
- Cart stack layout wraps with `AuthGuard requireAuth={true} basePath="/cart"`:
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/cart/_layout.tsx`

### Hook timing and source of truth
- Guard executes on focus (`useFocusEffect`) and reads SecureStore token asynchronously:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Guard does not use `tokenAtom` as decision authority.

### Redirect rules
- `requireAuth && !token` => `replace('/guest/guestAccountIndex')`
- `!requireAuth && token && inScope` => `replace('/account/profile')`
- Route-scoped guest invariant is currently implemented in the second rule.

## 3) Precise Flicker Mechanism

### Primary mechanism: focus-cycle unmount/remount
In `AuthGuard`, every focus cycle does:
1. `setChecked(false)` immediately.
2. Async SecureStore token read.
3. Optional redirect.
4. `setChecked(true)` then children render.

Because `checked=false` returns `<ThemedLoader />`, protected screens are repeatedly hidden and remounted on focus transitions:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`

For profile flow this appears as auth-state flicker: the account/profile UI disappears to loader, then remounts.

### Secondary mechanism: post-mount redirect visibility
Redirects happen after focus/mount, not before route resolution.  
Therefore intermediate UI states can be visible before final destination settles.

### Tertiary mechanism: data hydration after remount
Profile UI can render fallback identity text while user/order atoms and queries repopulate:
- fallback display: `/Users/apache/techbizz/bazzarify-app/components/account/profile/ProfileInfo.tsx`
- account queries tied to async token reads:
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`

This amplifies the perception of authenticated/unauthenticated oscillation.

### Guard sequence interaction
Multiple guarded groups (guest/account/cart) each run focus-driven logic. Even with segment-scoped guest redirects, post-mount guard decisions can still create visible route churn under rapid tab/modal/background transitions.

## 4) Can Current Model Be Flicker-Free Without Major Restructuring?

Short answer: **not deterministically**.

- You can reduce flicker by hardening current guards:
  - avoid `setChecked(false)` on every focus,
  - cache auth decision per session/focus window,
  - use shared resolved-auth state instead of direct SecureStore read per guard.
- But as long as authorization is enforced by **post-mount redirects in multiple layout guards**, brief intermediate renders remain possible in deep-link/focus-resume race cases.

Therefore true flicker-free guarantees require moving decision earlier than per-layout focus redirects.

## 5) Target Architecture Options

## Option A: Conditional tree (App tree vs Guest tree)
Pros:
- Strong isolation of auth/guest navigation.
- Minimal redirect churn once tree is selected.

Cons:
- Larger route-group and navigation refactor in Expo Router.
- Higher migration risk.

Migration:
1. Add root auth resolver state (`unknown | guest | auth`).
2. Mount only auth tree or guest tree at root after resolution.
3. Retain legacy guards temporarily as safety rails, then remove.

Segment-scoped invariant:
- Preserved during transition; becomes mostly obsolete when guest tree is never mounted for authenticated sessions.

## Option B (Recommended): Centralized auth-resolution gate at root
Pros:
- Best stability/effort ratio for this repo.
- Works with existing route groups and preserves current paths.
- Eliminates most focus-driven flicker by resolving auth before guarded stacks render.

Cons:
- Requires introducing a single shared auth lifecycle authority (resolver store/context).
- Some guard logic must be simplified or delegated.

Migration:
1. Introduce root auth state machine (`unknown`, `authenticated`, `guest`) in root/provider layer.
2. While `unknown`, render one global boot screen (no stack content).
3. After resolution, allow route groups and only use guards as fallback assertions.
4. Remove per-focus `setChecked(false)` behavior from layout guards.
5. Align logout/login actions to update centralized auth state first, then navigate.

Segment-scoped invariant:
- Keep current segment-scoped guest redirect during rollout.
- After root gate is authoritative, invariant can be reframed as: guest redirects are fallback-only and never primary flow control.

## Option C: Pre-navigation resolver middleware pattern
Pros:
- Most explicit route-level policy evaluation.

Cons:
- Expo Router does not provide first-class middleware identical to web frameworks.
- Higher custom complexity and weaker fit than Option B here.

## Recommended Direction
- Adopt **Option B** now.
- Keep current segment-scoped redirect behavior as compatibility guard during migration.
- Decommission per-layout reactive redirects as primary control after root gate is stable.

## 6) Risks And Edge Cases To Validate During Migration
- Deep links into `/account/*` while auth state is unresolved.
- Background resume where token expiration changes while app is suspended.
- Modal/cart-to-account transitions where focus events fire rapidly.
- Logout while on protected routes.
- Expired token with stale user payload in storage (consistency between token/user/cart hydration).

## Minimal Acceptance Condition For “No Flicker”
- Protected stack screens must not mount until auth state is resolved.
- Redirect decisions must not rely on per-layout focus callbacks as primary auth control.
- A single source of truth should determine auth eligibility before route content paints.

## Resolution Applied (2026-02-17)
- Added centralized auth status atom (`unknown|authenticated|guest`) and bootstrap token-resolution wiring.
- Root providers now hold a single global loader while auth status is unknown.
- `AuthGuard` now uses centralized auth status and no longer performs per-focus SecureStore reads or per-focus render resets.
- Login/registration/logout flows now update centralized auth state before navigation.

Implementation files:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authStatusAtom.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/tokenTask.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
