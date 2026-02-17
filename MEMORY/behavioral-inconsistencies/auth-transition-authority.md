# Auth Transition Authority

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app`

## Issue
After structural split of `(app)` and `(guest)` trees, auth correctness was no longer guard-driven, but no deterministic post-transition landing authority existed.

Without a single resolver, navigation state restoration could still attempt invalid routes from the previous tree and produce replace warnings/flicker.

## Applied Resolution
A single transition authority was introduced:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`

Mounted globally under providers:
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`

## Resolver Rules
- Tracks previous and current `authStatusAtom`.
- Ignores initial hydration (`unknown -> guest/authenticated`).
- Handles only true transitions:
  - `guest -> authenticated`
  - `authenticated -> guest`
- Executes one navigation per transition.

### guest -> authenticated
1. `consumeAuthRedirect()`
2. Validate target (`startsWith("/")` and not `/guest`)
3. Navigate to valid target, else fallback to `/account/profile`

### authenticated -> guest
- Navigate to `/guest/guestAccountIndex`

## Ownership Invariant
Auth-transition navigation is now owned exclusively by `AuthTransitionResolver`.
No other layer should navigate because auth state changed.
