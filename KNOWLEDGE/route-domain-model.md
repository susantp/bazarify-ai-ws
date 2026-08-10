# Route Domain Model

This note clarifies the current practical difference between `public` and `private` route domains, and where auth-entry screens belong in the mobile app.

## Core Distinction
- `public` means capability routes that remain available whether the user is authenticated or not.
- `private` means authenticated ownership routes that only make sense after login.
- `auth-entry` means login/register/recovery screens that behave like interruptions from the public shell, not a separate capability domain.

## Why This Is Effectively A Two-Domain Model
The structural capability model is:
- `public`
- `private`

Auth-entry screens still exist, but they are not treated as a third capability domain. They live in the public shell because they are entry flows, not durable post-login capabilities.

The deciding question is not:
- “Can a guest see this?”

The deciding questions are:
- “Is this an always-available capability?”
- “Is this an authenticated-only capability?”
- “Or is this just an auth-entry interruption?”

## Placement Rules
- Put browsing and marketplace discovery routes in `public`.
- Put profile, addresses, orders, checkout, payment, and other user-owned transactional routes in `private`.
- Put login, registration, password reset, and similar auth-entry routes in the public shell, but treat them as guest-intended entry flow.
- If an authenticated user reaches an auth-entry route, redirect them away to a meaningful authenticated destination.

## Mobile Examples
- `public`
  - home
  - search
  - categories
  - product detail
  - vendor storefront
  - guest-facing account landing when used as a tab capability
  - auth-entry screen container paths such as `/auth/login`
- `auth-entry`
  - login
  - register
  - request password reset
  - verify password reset
- `private`
  - profile
  - address management
  - order history
  - checkout
  - payment

## Account Tab Example
The account tab confusion is the clearest example:
- a guest can open the account tab
- that does not mean the tab should route into a separate guest-owned capability tree

When the account tab is acting as part of the always-mounted tab capability surface, its guest landing belongs to `public`.
The auth-entry routes reached from that screen belong to the public shell as interruption flow, not to private capability.

## Operational Rule
Use route ownership, not viewer identity, to decide placement.

Short version:
- `public` = always-mounted capability
- `private` = post-auth ownership flow
- `auth-entry` = pre-auth interruption inside the public shell

## Source References
- `KNOWLEDGE/INVARIANTS.md`
- `KNOWLEDGE/distilled/auth-and-session-lifecycle.md`
- `KNOWLEDGE/distilled/frontend-state-and-routing.md`
- `REPORTS/TASK-mobile-guest-account-bootstrap-analysis.md`
 - `REPORTS/TASK-mobile-auth-entry-flow-analysis.md`
