# Stabilization Addendum

## Title
Mobile runtime/navigation stabilization after capability-based routing migration.

## Date
2026-02-18

## Scope
- `/Users/apache/techbizz/bazzarify-app`

## Observed Regressions
1. App repeatedly re-entered bootstrap flow (`BOOTSTRAP_START` loop) after startup.
2. Authenticated profile became an undesirable back-stack root (hardware back closed app).
3. Account header interactions caused accidental self-navigation/home jumps.
4. Settings entry path intermittently resolved to blank behavior when targeting nested route index explicitly.

## Fixes Applied

### 1) Resume callback hardening
- File: `/Users/apache/techbizz/bazzarify-app/modules/core/utils/index.ts`
- `subscribeOnResume` now triggers callback only on real app resume transitions:
  - previous state in `{inactive, background}` to next state `active`.
- Prevents active-state churn from repeatedly re-triggering bootstrap tasks.

### 2) Resolver startup semantics de-noised
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- Removed initial-hydration pending transition setup.
- Resolver now acts only on real auth-status transitions (guest->authenticated, authenticated->guest), not initial mount hydration.

### 3) Root landing path correction
- File: `/Users/apache/techbizz/bazzarify-app/app/index.tsx`
- Root route now redirects to `/(public)/(tabs)`.
- Prevents non-existent target routing during capability-group startup.

### 4) Profile Android hardware-back behavior
- File: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/profile.tsx`
- Added `BackHandler` via `useFocusEffect`.
- Hardware back from profile now routes to public home (`/(public)/(tabs)`) instead of closing app.

### 5) Account header interaction split
- Files:
  - `/Users/apache/techbizz/bazzarify-app/components/common/ScreenHeader.tsx`
  - `/Users/apache/techbizz/bazzarify-app/components/account/AccountHeader.tsx`
- Added optional `interactive` prop to `ScreenHeader`.
- Disabled title/back tap interaction in `AccountHeader` (`interactive={false}`), while keeping settings icon actionable.

### 6) Settings navigation target correction
- File: `/Users/apache/techbizz/bazzarify-app/components/account/AccountHeader.tsx`
- Settings icon navigation uses `/account/setting` (nested stack canonical path), not `/account/setting/index`.

### 7) Private tab child registration correction
- File: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/_layout.tsx`
- Registered concrete private cart child routes:
  - `cart/checkout`
  - `cart/payment`
  - `cart/paymentScreen/[id]`
- Removes child-name mismatch warning in private tabs.

## Runtime Verification Summary
- Metro/Android was relaunched after each critical patch.
- Final user confirmation:
  - hardware back handling on profile works as expected.
  - account/settings navigation behavior corrected after header and route-target fixes.

## Notes
- This addendum documents stabilization only; it does not alter transport-boundary or resolver-authority architectural ownership rules.
