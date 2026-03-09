# Problem Statement
Replace naive mobile auth redirection with a capability-based auth/domain model aligned to the intended guest-browsing + authenticated-transaction flow.

## Confirmed Facts
- Structural auth ownership exists, but public/private semantics are still mixed.
- The most problematic current surfaces are public account/cart entry routes and distributed intent-routing code.

## Assumptions
- This should be implemented as a bounded architecture cleanup inside `bazzarify-app`, not a cross-repo backend change.
- The user’s intended domain model should be treated as the target:
  - guests browse freely
  - authenticated users own checkout/profile/order/address domains

## Root Cause Analysis
The remaining redirect issues come from semantic leakage between public and private capabilities, not from absence of a resolver.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/cart/**`
- `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/**`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`

## Solution Strategy
Phase 1. Clarify route ownership
- Remove or replace public auth-adapter routes that only redirect.
- Make public tabs represent true guest-safe capabilities only.

Phase 2. Centralize protected CTA escalation
- Introduce one shared helper/policy for:
  - storing redirect intent
  - moving guest users into guest auth
  - preserving only valid private destinations

Phase 3. Normalize private-domain entry
- Ensure account, checkout, payment, and address-create paths are private-domain owned, not public-domain adapters.

Phase 4. Normalize session exit
- Route logout and 401 flows through one session-clear authority.

## Side Effects
- Tab href behavior may change.
- Some current route files may disappear if they only exist as redirect shims.
- Manual navigation exceptions such as profile hardware-back logic may be removed or replaced.

## Verification Steps
- Mobile type-check or targeted baseline-filtered type-check
- Manual review of route tree ownership
- Runtime checks for:
  - guest browsing home/search/categories/product/vendor
  - guest protected CTA -> login -> intended private landing
  - logout from private screens
  - 401 from private flows
