# Behavioral Inconsistency Report: Address Create Redirects To Profile From Order/Cart Flow

Date: 2026-02-17  
Status: Resolved in code (2026-02-17)  
Scope: Mobile app navigation + auth guard only

## Symptom
From cart/checkout or order flow, navigating to `/account/setting/address/create` briefly starts then redirects to `/account/profile`.

The same screen is reachable from account settings flow.

## 1) Guard/Interceptor Handling Protected Routes
Protected route handling is performed by `AuthGuard` in:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`

Account and cart stacks are wrapped with `AuthGuard requireAuth={true}`:
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/cart/_layout.tsx`

Guest stack is wrapped with `AuthGuard requireAuth={false}`:
- `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/_layout.tsx`

## 2) Route Eligibility Rule
`AuthGuard` evaluates token presence on focus:
- If `requireAuth && !token` => `router.replace('/guest/guestAccountIndex')`
- Else if `!requireAuth && token` => `router.replace('/account/profile')`

The second branch is the profile redirect.

## 3) Why Address Create Fails From Order/Cart Flow
Entry point used in cart/order flow:
- `router.push('/account/setting/address/create')`
- Source: `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`

When launched from cart modal/order context, focus transitions can include the guest stack being active/refocused while token exists. When the guest guard (`requireAuth=false`) runs during that state, it executes:
- `router.replace('/account/profile')`

This replace interrupts the in-flight `/account/setting/address/create` navigation and lands on profile.

## 4) Why It Succeeds From Profile/Settings Flow
Settings entry path is already within account stack context:
- `/Users/apache/techbizz/bazzarify-app/modules/account/components/settings/addressSettingScreen.tsx`
- uses `<Link href="/account/setting/address/create" />`

In this path, account guard context remains active and guest guard branch is not the active decision point, so profile fallback does not preempt navigation.

## 5) Fallback Redirect Rule Triggering Profile Navigation
Exact fallback rule:
- `if (!requireAuth && token) router.replace('/account/profile')`
- File: `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`

## 6) Missing/Mis-evaluated Inputs (params/state/auth)
- Route params: not required for `/account/setting/address/create`; not the failure cause.
- Auth context: token is present (logged-in user), which is expected.
- Mis-evaluated condition: guard scope/focus context, not auth validity.

The redirect is caused by the guest guard branch evaluating during navigation state transition from cart/order modal flow.

## 7) Minimal Condition For Route Acceptance
Minimal acceptance condition:
- During transition to `/account/setting/address/create`, no active guard evaluation may satisfy:
  - `!requireAuth && token`

Equivalent operationally:
- Address-create push must remain under account-authenticated stack resolution without guest-guard preemption.

## Decision Path (Exact Branch Sequence)
1. User taps create from cart/order modal:
   - `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
2. App attempts `router.push('/account/setting/address/create')`.
3. `AuthGuard` focus effect runs on guest stack context during transition.
4. Branch hit: `!requireAuth && token`.
5. Guard executes `router.replace('/account/profile')`.
6. Result: profile shown instead of address create.

## Working vs Failing Entry-State Difference
- Working (settings menu): account stack context remains primary; no guest-guard preemption branch execution.
- Failing (cart/order modal): transition can traverse/refocus guest guard context; guest guard branch with token forces profile replacement.

This is a navigation guard-context race/preemption issue, not an address-create route definition issue.

## Resolution Applied (2026-02-17)
- `AuthGuard` now scopes guest redirect checks to the active pathname base path.
- Redirect branch `!requireAuth && token -> /account/profile` runs only when current route is inside guest base path.
- Added guard de-duplication ref to avoid repeated replace calls on rapid focus cycles.

Implementation file:
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
