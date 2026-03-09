# Problem Statement
The mobile app’s auth redirection behavior is still naive relative to the intended multivendor browsing model. Guests should freely browse public product/catalog surfaces, while authenticated-only domains such as checkout, address creation for checkout, order history, and profile must feel structurally owned and not held together by ad hoc redirects.

## Confirmed Facts
- The current mobile tree is:
  - guest stack: `/Users/apache/techbizz/bazzarify-app/app/(guest)/**`
  - public tabs: `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/**`
  - private stack: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/**`
- Root ownership is structural in `CoreProviders`:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `GuestRoot` mounts `/(public)/(tabs)` + `/(guest)`
  - `AuthenticatedRoot` mounts `/(public)/(tabs)` + `/(private)/(tabs)`
- Auth transition authority is still centralized in:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- Root index always redirects to the public tabs:
  - `/Users/apache/techbizz/bazzarify-app/app/index.tsx`
- Public tabs still contain auth-sensitive entry points:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/cart/index.tsx`
- Public account entry performs render-time redirect based on auth state:
  - authenticated -> `/account/profile`
  - guest -> `/guestAccountIndex`
- Explicit protected CTA flows still use imperative redirect intent stashing + guest login push:
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- Some protected screens still contain route-normalization behavior:
  - `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/profile.tsx` hardware back replace to `/(public)/(tabs)`
- Logout still manually mutates auth atoms instead of delegating to a single session-clear authority:
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`

## Assumptions
- Your intended product model is:
  - public catalog browsing remains open to guests
  - own profile, address ownership, and checkout/payment/order flows are authenticated domains
  - guest tracking can be deferred to backlog and should not drive current auth architecture
- Adding to cart is currently treated as authenticated in this app, because cart mutation services require token-backed consumer requests.

## Root Cause Analysis
The app is structurally improved compared to the older guard-based model, but the public/private split is still semantically muddy:

1. Public tree still contains auth-owned entry routes
- `/(public)/(tabs)/account.tsx` is not a real public capability. It is an imperative redirect adapter.
- This keeps auth-domain routing logic alive inside a public tree that should otherwise be stable for both guests and authenticated users.

2. Intent routing is fragmented across multiple CTA layers
- Checkout, address-create, and buy-now flows manually stash redirect intent and push to guest login.
- That pattern is valid for explicit protected CTA escalation, but it is currently spread across unrelated feature components instead of centralized into one policy.

3. Private vs public cart semantics are not explicit
- Public tree contains `cart/index.tsx`, while checkout/payment live in private tree.
- This creates a split cart domain rather than a clearly defined “guest-visible cart” or “authenticated-only cart” model.

4. Some protected screens still compensate with route hacks
- Profile screen hardware-back replace to public tabs is a symptom that the navigation ownership story is not fully coherent.

5. Logout/session-clear behavior is not fully centralized
- `useSettingScreen.tsx` manually resets auth state instead of calling one canonical session-clear path.
- This is not the main redirect bug, but it shows the same theme: structural ownership plus local exceptions.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/**`
- `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/**`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/**`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`

## Solution Strategy
The correct direction is not “more redirect fixes”. It is a clearer capability model:

1. Public tree
- Home, search, categories, vendor storefronts, product detail, and other guest-safe browsing surfaces only.

2. Guest auth tree
- Login, register, reset password, guest-account CTA landing.

3. Private tree
- Profile, addresses, orders, checkout, payment, and other user-owned transactional surfaces.

4. Intent routing policy
- Only explicit guest-to-protected CTAs should stash intent and send users to login.
- Public browsing routes should never perform auth normalization redirects.

5. Single session-clear authority
- Unauthorized and logout should clear session state and let root tree ownership handle the domain swap.

## Side Effects
- Tab structure may need to change to align capability ownership with the intended UX.
- Some current routes that exist only as redirect adapters should likely be removed or replaced.
- CTA entrypoints will become simpler but more centralized.

## Verification Steps
- Confirm no public route performs auth-domain redirect during render.
- Confirm guest browsing remains stable without login pushes.
- Confirm protected CTA escalation consistently:
  - stores intent
  - lands in guest auth
  - returns to intended private flow after login
- Confirm logout and 401 flows only clear session state and rely on root auth ownership.
