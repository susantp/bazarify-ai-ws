# Component Auth Dependency Report

Date: 2026-02-17  
Status: Investigated (no code changes applied)  
Scope: Mobile components/screens/shared UI auth-dependent rendering

## Executive Summary
- Centralized runtime auth state exists (`authStatusAtom`, `tokenAtom`, `userAtom`) and is used in auth bootstrap/guard flows.
- Component-level auth rendering is mixed:
  - some components rely on centralized atoms/props (`userAtom` path),
  - some rely on route guards for correctness,
  - one critical component performs direct async storage token read during render.
- Split guest/app route tree is feasible, but a few components should switch to centralized auth state to avoid regressions.

## 1) Conditional Rendering / Auth Logic Inventory

## A. Centralized runtime auth state driven

1. `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- Component: `CoreProviders`
- Condition source: `authStatusAtom` (centralized runtime state)
- Behavior: show global loader when `authStatus === "unknown"`, handle post-auth transition routing

2. `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Component: `AuthGuard`
- Condition source: `authStatusAtom` + pathname scope
- Behavior: fallback redirects for protected vs guest subtrees

3. `/Users/apache/techbizz/bazzarify-app/modules/checkout/hooks/useCheckoutScreenHook.tsx`
- Hook: `useCheckoutScreenHook`
- Condition source: `userAtom`
- Behavior: checkout address component receives `user` for contact rendering (UI enrichment, no redirect)

4. `/Users/apache/techbizz/bazzarify-app/modules/order/hooks/useOrder.ts`
- Hook: `useOrder`
- Condition source: `userAtom`
- Behavior: profile/order UI reads hydrated user payload

5. `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
- Hook: `useLoginHook`
- Condition source: centralized setters (`setToken`, `setAuthStatus`, `setUser`)
- Behavior: auth transition state mutation (not UI render gating directly)

6. `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/register.tsx`
- Component: guest register screen
- Condition source: centralized setters (`setToken`, `setAuthStatus`, `setUser`)
- Behavior: registration success transitions auth state (not direct conditional UI block)

7. `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- Hook: settings/logout handler
- Condition source: centralized setters (`setAuthStatus`, `setToken`, `setUser`)
- Behavior: logout state transition and guest navigation

## B. Storage-read dependent (not centralized UI state)

1. `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- Component: `ProductPageBottomView`
- Condition source: `getAuthToken()` (SecureStore-backed async token read) inside render
- Behavior: show/hide buy/add-to-cart action block based on token existence
- Classification: **problematic**
  - async storage read in render path
  - not reactive to centralized auth atom updates
  - can race with route transitions and render stale UI

2. `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`
- Component: account layout
- Condition source: `getAuthToken()` in query functions
- Behavior: gate order/status fetching by token presence
- Classification: mixed
  - not component visibility gating directly, but still storage-read based at runtime

## C. Navigation/guard dependent for UI correctness

1. `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
- Component: `DeliveryAddressPicker`
- Condition source: assumes protected account route availability
- Behavior: pushes `/account/setting/address/create` from checkout/cart contexts
- Classification: guard-dependent

2. `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- Hook: `useCartHook`
- Condition source: cart item count (no explicit auth check)
- Behavior: pushes `/cart/checkout`; relies on route protection to reject guest access
- Classification: guard-dependent

3. `/Users/apache/techbizz/bazzarify-app/components/cart/checkout/CheckoutAddressComponent.tsx`
- Component: `CheckoutAddressComponent`
- Condition source: `user` and delivery address props
- Behavior: partial rendering fallback text if no address/user phone; modal allows address flow
- Classification: benign UI fallback, but underlying flow still assumes protected route validity

## 2) Problematic Pattern Detection

## Direct SecureStore read in component render
- Found:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- Issue:
  - component auth rendering coupled to storage read promise, not centralized auth state

## Reliance on navigation redirects/guards for UI correctness
- Found:
  - `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- Issue:
  - component action paths assume guard side effects will normalize access

## Expectation of guard side effects
- Found across account/cart access flows due to unconditional pushes to protected paths.
- With split trees this risk lowers, but components should still not assume redirect side-effects for correctness.

## Cached auth-once and never update
- No obvious long-lived component memo/cache of auth state found.
- However, storage-read-in-render pattern effectively bypasses reactive updates and can behave as stale timing cache.

## 3) Restructure Safety Assessment (Before Split Trees)

## What likely remains stable
- Components/hooks using `userAtom` or auth setters remain compatible:
  - checkout UI user display, order profile hooks, login/register/logout transitions.
- Root/provider + `AuthGuard` centralized state usage already aligns with split-tree direction.

## What may break or behave inconsistently after split
- `ProductPageBottomView` auth CTA rendering because it is storage-driven and async-in-render.
- Guard-dependent actions that currently rely on redirect correction:
  - cart/checkout flows pushing protected paths unconditionally
  - address-create push from mixed contexts

## Required adjustments before/with tree split
1. Replace component-level storage token checks with centralized runtime auth state reads.
2. Replace guard-side-effect assumptions with explicit auth-aware CTA behavior at component level.
3. Keep routing authorization in structure/guards, but make UI visibility decisions reactive to atoms, not SecureStore.

## 4) Classification Summary Table

1. `CoreProviders` (`modules/core/providers/coreProviders.tsx`)
- Source: centralized auth state
- Behavior: global loading / auth transition navigation
- Risk: low

2. `AuthGuard` (`modules/core/utils/authGuard.tsx`)
- Source: centralized auth state + route scope
- Behavior: fallback redirect
- Risk: low-medium (should be secondary after split)

3. `ProductPageBottomView` (`modules/core/components/ProductPageBottomView.tsx`)
- Source: storage read (`getAuthToken`) in render
- Behavior: conditionally show purchase CTAs
- Risk: high

4. `DeliveryAddressPicker` (`modules/user/components/DeliveryAddressPicker.tsx`)
- Source: navigation to protected routes without local auth condition
- Behavior: route push to address create
- Risk: medium

5. `useCartHook` (`modules/cart/hooks/useCartHook.ts`)
- Source: cart state only (no auth), guard-dependent downstream
- Behavior: checkout push
- Risk: medium

6. `account/_layout` queries (`app/(tabs)/account/_layout.tsx`)
- Source: storage token reads in query functions
- Behavior: conditional data fetch
- Risk: medium-low for UI, medium for consistency

7. `useCheckoutScreenHook` / `useOrder` (`modules/checkout/hooks/useCheckoutScreenHook.tsx`, `modules/order/hooks/useOrder.ts`)
- Source: `userAtom`
- Behavior: UI data shaping only
- Risk: low

## Final Conclusion
- Component auth dependency model is **partially centralized**.
- Split route-tree restructuring is safe in principle, but should account for component-level cleanup where auth visibility depends on storage reads or guard side effects.
- Highest-priority pre-split concern is removing storage-read auth logic from component render paths.
