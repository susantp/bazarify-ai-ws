# Guest Root Path Oscillation Fixed

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app`

## Problem
After guest route flattening, startup could oscillate between `/` and guest landing because:
- root `/` had no explicit route owner, and
- auth landing targets still used legacy/non-canonical guest path contracts.

## Changes Applied

### 1) Root `/` ownership is now explicit
Created:
- `/Users/apache/techbizz/bazzarify-app/app/index.tsx`

Behavior:
- `authStatus === "unknown"` -> `ThemedLoader`
- `authStatus === "authenticated"` -> redirect to `/(app)/(tabs)/account/profile`
- `authStatus === "guest"` -> redirect to `/(guest)/guestAccountIndex`

### 2) Resolver landing contracts aligned to split tree
Updated:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`

Canonical targets:
- guest home: `/(guest)/guestAccountIndex`
- auth home: `/(app)/(tabs)/account/profile`

Redirect intent behavior retained with guardrails:
- accepts only absolute paths
- rejects guest-domain paths (`/guest...` and `/(guest)...`)
- normalizes authenticated tree intent where needed.

### 3) Hardcoded guest path literals updated
Updated route literals to group-qualified guest paths in:
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/register.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`

## Verification
- Static verification completed:
  - root index route now exists and owns `/`
  - resolver and call-sites now use canonical group-qualified guest landing/login/register paths
- Runtime verification attempt (`bun run android`) could not be completed in this run because Metro reported no connected app instance for reload.

## Expected Runtime Outcome
With explicit root owner + canonical landing contracts:
- guest cold start should resolve deterministically to `/(guest)/guestAccountIndex`
- authenticated cold start should resolve deterministically to `/(app)/(tabs)/account/profile`
- root/default path competition should be eliminated.
