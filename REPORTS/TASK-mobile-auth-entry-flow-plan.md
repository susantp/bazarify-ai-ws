# Problem Statement
Normalize mobile auth-entry navigation so it behaves like an interruptible flow from the public shell rather than a destructive domain swap.

## Confirmed Facts
- The user-visible regression comes from `replace` semantics on guest account landing auth-entry actions.
- A stale forgot-password path still exists.

## Assumptions
- This can be fixed without changing the resolver or root auth-tree architecture.

## Root Cause Analysis
Auth-entry route ownership is acceptable; navigation semantics are not.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

## Solution Strategy
1. Use `router.push` for guest account landing -> login/register.
2. Correct canonical guest route literals for forgot-password.
3. Re-check the terminal reset flow and leave `replace` only where history should intentionally collapse.

## Side Effects
- Public browsing history will be preserved when entering auth-entry routes.

## Verification Steps
- Inspect final navigation calls.
- Run targeted type-check filtering for changed files.
