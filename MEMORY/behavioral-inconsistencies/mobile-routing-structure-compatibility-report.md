# Routing Structure Compatibility Report (Expo Router)

Date: 2026-02-17  
Status: Resolved in code (2026-02-17)  
Scope: Mobile routing tree only (`bazzarify-app/app/**`)

## 1) Routing Tree Map

## Root
- `app/_layout.tsx`
  - mounts `AppLayout` (providers + root stack)

## App root stack
- `modules/core/components/AppLayout.tsx`
  - `Stack.Screen "(tabs)"`
  - `Stack.Screen "products/[uuid]"`
  - `Stack.Screen "vendor/[vendorUuid]"`
  - `Stack.Screen "+not-found"`

## Main tabs group
- `app/(tabs)/_layout.tsx`
  - Tabs: `index`, `search`, `categories`, `cart`, `guest`, `account`
  - `cart` and `guest` are hidden from tab bar (`href: null` for guest; cart styled hidden route)

### `(tabs)/index`
- `app/(tabs)/index.tsx`

### `(tabs)/search`
- `app/(tabs)/search/_layout.tsx`
- `app/(tabs)/search/index.tsx`
- `app/(tabs)/search/[query].tsx`

### `(tabs)/categories`
- `app/(tabs)/categories/_layout.tsx`
- `app/(tabs)/categories/index.tsx`
- `app/(tabs)/categories/popular.tsx`
- `app/(tabs)/categories/flashDeal.tsx`
- `app/(tabs)/categories/[child]/index.tsx`
- `app/(tabs)/categories/[child]/[subchild]/index.tsx`
- `app/(tabs)/categories/[child]/[subchild]/[grandchild]/index.tsx`

### `(tabs)/guest`
- `app/(tabs)/guest/_layout.tsx`
- `app/(tabs)/guest/guestAccountIndex.tsx`
- `app/(tabs)/guest/login.tsx`
- `app/(tabs)/guest/register.tsx`
- `app/(tabs)/guest/request-password-reset.tsx`
- `app/(tabs)/guest/verify-password-reset.tsx`

### `(tabs)/account`
- `app/(tabs)/account/_layout.tsx`
- `app/(tabs)/account/profile.tsx`
- `app/(tabs)/account/editProfile.tsx`
- `app/(tabs)/account/voucherCenter.tsx`
- `app/(tabs)/account/order/index.tsx`
- `app/(tabs)/account/order/[status].tsx`
- `app/(tabs)/account/order/[id]/index.tsx`
- `app/(tabs)/account/order/[id]/tracking.tsx`
- `app/(tabs)/account/order/[id]/return.tsx`
- `app/(tabs)/account/message/index.tsx`
- `app/(tabs)/account/message/inbox.tsx`
- `app/(tabs)/account/message/activities.tsx`
- `app/(tabs)/account/message/promotions.tsx`
- `app/(tabs)/account/setting/_layout.tsx`
- `app/(tabs)/account/setting/index.tsx`
- `app/(tabs)/account/setting/[id].tsx`
- `app/(tabs)/account/setting/address/_layout.tsx`
- `app/(tabs)/account/setting/address/create.tsx`
- `app/(tabs)/account/setting/address/edit/[uuid].tsx`

### `(tabs)/cart`
- `app/(tabs)/cart/_layout.tsx`
- `app/(tabs)/cart/index.tsx`
- `app/(tabs)/cart/checkout.tsx`
- `app/(tabs)/cart/payment.tsx`
- `app/(tabs)/cart/paymentScreen/[id].tsx`

## Vendor tree (outside tabs)
- `app/vendor/[vendorUuid]/_layout.tsx`
- `app/vendor/[vendorUuid]/index.tsx`
- `app/vendor/[vendorUuid]/categories.tsx`
- `app/vendor/[vendorUuid]/products.tsx`

## Product page (outside tabs)
- `app/products/[uuid].tsx`

## Not found
- `app/+not-found.tsx`

## 2) Auth Ownership Boundary

Current ownership is **distributed**, not structurally isolated:

1. Root/provider auth gate
- `modules/core/providers/coreProviders.tsx`
- blocks render on `authStatus === "unknown"` and triggers auth-transition navigation.

2. Per-subtree guards
- guest guarded at `app/(tabs)/guest/_layout.tsx` with `requireAuth={false}`
- account guarded at `app/(tabs)/account/_layout.tsx` with `requireAuth={true}`
- cart guarded at `app/(tabs)/cart/_layout.tsx` with `requireAuth={true}`
- logic in `modules/core/utils/authGuard.tsx`

3. Tabs exist **outside** auth boundary
- `(tabs)` contains both guest and account/cart siblings.
- So authenticated/guest concerns are siblings under one tab navigator, not separate top-level auth trees.

Conclusion:
- Multiple layouts participate in auth control (root provider + several AuthGuard layouts), so auth ownership is not singular at structure level.

## 3) Structural Conflict Detection

## A) Guest and authenticated screens share same parent tab navigator
- Yes.
- `guest`, `account`, and `cart` are siblings under `(tabs)/_layout.tsx`.
- This allows both auth states to coexist in one mounted tree and rely on redirects for correctness.

## B) Guard protects subtree without hard structural isolation
- Yes.
- Guards protect nested stacks, but parent tab tree still contains both guest/auth branches simultaneously.

## C) Modal/routes crossing auth boundaries
- No explicit modal presentation group found in route tree.
- But cross-boundary pushes/replaces still occur between guest and account paths inside same tabs hierarchy.

## D) Index routes auto-redirecting by auth state
- No dedicated index auth-router file observed in app directory.
- Auth transitions are handled by effect-based redirects (provider/guards), not route-file redirects.

## E) Deep linking wrong tree first
- Possible structurally.
- Deep links can initially target a branch before all auth effects settle; correctness depends on runtime redirect timing, not pure directory isolation.

## 4) Does Structure Alone Force Remount/Recreation On Auth Change?

Short answer: **not guaranteed by directory structure alone**.

- Because guest and authenticated branches are sibling tabs in one parent `(tabs)` tree, auth state flips do not inherently rebuild the entire navigator hierarchy.
- Stabilization depends on effect/guard redirects and provider behavior.
- Therefore auth changes can produce route churn without full deterministic tree recreation.

Implication:
- This structure can still surface race/timing issues, even with improved guards, because both branches are present in the same mounted navigation domain.

## 5) Recommended Structural Model

Recommended: **C) Split root trees**.

Example conceptual model:
- Root resolver group decides between:
  - guest/auth tree
  - app/authenticated tree (which contains tabs)

### Why C is preferred
Pros:
- Hard structural isolation of auth states.
- Removes sibling-branch competition inside the same tab navigator.
- Deep-link handling can be centralized before app tree mount.
- Reduces dependency on redirect race control.

Cons:
- Higher migration complexity than guard-only approach.
- Requires route group reorganization and transition testing.

Migration complexity: **Medium-High**.

## Why A/B are weaker here
- A) Auth group owns tabs: viable if authenticated-only tabs, but current app has guest/account/cart mixed within tabs; still needs significant regrouping.
- B) Tabs own auth: this is effectively current pattern; easiest operationally but retains structural race potential.

## Can Guard Fixes Alone Fully Stabilize?

- Guard fixes can reduce symptoms significantly.
- But with current sibling structure (`guest` + `account` + `cart` under one tabs owner), full deterministic stabilization remains hard because redirects, not structure, enforce auth partitioning.
- For long-term stability, structural auth-tree separation is the stronger endpoint.

## Final Classification
- Current structure: **Tabs-own-auth, distributed auth controllers, redirect-dependent partitioning**.
- Compatibility with stable auth model: **partially compatible**, but inherently more race-prone than split-tree architecture.

## Resolution Applied (2026-02-17)
- Guest routes moved under top-level `(guest)` group while preserving `/guest/*` path segment.
- Authenticated tabs moved under top-level `(app)` group.
- Root app layout now mounts `(guest)` or `(app)` tree based on centralized auth status.
- Provider-level auth transition `router.replace` removed from primary flow control.
- Redundant account/cart/guest layout `AuthGuard` wrappers removed.
