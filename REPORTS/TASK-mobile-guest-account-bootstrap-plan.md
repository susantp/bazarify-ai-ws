# Problem Statement
Fix guest account-tab back-stack behavior and tighten bootstrap auth sequencing so guest startup and resume do not rely on fragmented storage-based auth checks.

## Confirmed Facts
- The current guest account tab exits the public tabs tree.
- Bootstrap auth follow-up tasks are storage-driven instead of context-driven.

## Assumptions
- This can be fixed entirely in the mobile app without backend or consumer changes.

## Root Cause Analysis
The account trap is caused by route ownership mismatch; the bootstrap smell is caused by sequencing/auth-context leakage.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/**`
- `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/*.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/utils/hydrateCart.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/hydrateAddresses.ts`

## Solution Strategy
1. Create a shared guest account landing screen component.
2. Use that component from the public `/account` tab route for guests and keep authenticated redirect to `/account/profile`.
3. Update guest account tab href to `/account` for guests.
4. Refactor bootstrap to:
   - resolve token once
   - set auth state once
   - clear guest atoms when token is absent
   - pass resolved token into authenticated hydration tasks instead of re-reading storage inside those tasks

## Side Effects
- Guest account route ownership becomes structurally cleaner.
- Bootstrap resume should perform less auth-related work for guests.

## Verification Steps
- Inspect final route files.
- Run targeted TypeScript filtering for changed files.
- Review the bootstrap flow for token-gated task execution.
