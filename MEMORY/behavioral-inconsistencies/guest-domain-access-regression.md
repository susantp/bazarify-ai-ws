# Behavioral Inconsistency Report

## Title
Guest domain access regression after auth-tree split: public browsing routes classified under authenticated tree.

## Date
2026-02-18

## Scope
- `/Users/apache/techbizz/bazzarify-app`

## 1) Intended Public Domain (guest user)

Based on the stated product expectation in this task, guest users should retain access to public browsing surfaces (home, products, vendors, and browse/catalog flows).

Expected public while `authStatus = guest`:
- `/(app)/(tabs)/index` (homepage)
- `/(app)/(tabs)/categories/**` (catalog browsing)
- `/(app)/(tabs)/search/**` (search)
- `/(app)/(tabs)/cart/index` (read-only cart browsing intent)
- `/products/[uuid]` (product detail)
- `/vendor/[vendorUuid]/**` (vendor public pages)

Expected auth-required:
- `/(app)/(tabs)/account/**`
- checkout/payment flows (`/(app)/(tabs)/cart/checkout`, `/(app)/(tabs)/cart/payment`, `/(app)/(tabs)/cart/paymentScreen/[id]`)

Expected transition-only:
- `/(guest)/guestAccountIndex`
- `/(guest)/login`
- `/(guest)/register`
- password reset routes under `/(guest)`

## 2) Actual Mounted Route Domains

Current root ownership in providers:
- Authenticated tree mounts `/(app)/(tabs)` + public product/vendor + `+not-found`.
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:18-25`
- Guest tree mounts only `/(guest)` + public product/vendor + `+not-found`.
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:29-36`
- Tree selection is strict by auth status.
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx:71-74`

Consequence:
- All `/(app)/(tabs)/**` routes (including home/categories/search/cart index) are unavailable while guest.
- Guest-visible public routes are effectively limited to:
  - `/(guest)/**`
  - `/products/[uuid]`
  - `/vendor/[vendorUuid]/**`

## 3) Redirect Trigger Source (to `/(guest)/guestAccountIndex`)

Primary redirect authority:
- `AuthTransitionResolver` sets guest-home target on `authenticated -> guest` transition.
  - Guest home constant: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:15`
  - Transition branch: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:103-105`
  - Target assignment: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:136-140`
  - Replace call: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`

Bootstrap-triggered initial guest routing:
- Bootstrap token hydration sets `authStatus` to guest when token missing.
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:26-28`
- On initial hydration when pathname is `/` or `/index`, resolver enqueues guest transition.
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:80-88`
- Resolver then navigates to guest home when nav is ready.
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:111-119`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`

Axios unauthorized path contributes to same outcome:
- Unauthorized clears auth session (`clearAuthSession`) without direct navigation.
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts:91-94`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts:98-101`
- Auth status flips to guest; resolver performs guest-home replace on that transition.

## 4) Call Chain (Observed architecture)

`User opens app -> bootstrap token task resolves no token -> authStatus becomes guest -> resolver sees initial / or index -> pending transition to guest -> router.replace('/(guest)/guestAccountIndex') -> guest account entry screen`.

Concrete anchors:
- Token hydration sets guest: `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:26-28`
- Initial hydration transition enqueue: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:80-88`
- Replace execution: `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:148`

## 5) Route-Group Ownership Assumption Verification

Current architecture behavior implies:
- `guest = unauthenticated app domain`
- not `guest = auth screens only`

Evidence:
- Provider does not mount `/(app)/(tabs)` when guest.
- Public browse routes under `/(app)/(tabs)` are therefore treated as auth-domain-owned by structure, not by per-route access policy.

This is a domain classification issue at tree ownership level, not a rogue interceptor redirect.

## 6) Conclusion

Regression source is structural misclassification of public browsing routes into the authenticated tree (`/(app)/(tabs)`), combined with resolver defaulting guest users to `/(guest)/guestAccountIndex` from `/` during initial hydration and from authenticated->guest transitions. Result: unauthenticated users are funneled into auth-entry UX and cannot stay on intended public browse screens that currently live under authenticated route ownership.
