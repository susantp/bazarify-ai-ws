# Problem Statement
Implement a bounded normalization of mobile auth-entry navigation semantics.

## Confirmed Facts
- The current app already supports public account landing inside the public shell.
- The remaining UX issue is caused by replace-style navigation into auth-entry screens.

## Assumptions
- No new route groups or resolver changes are required for this pass.

## Root Cause Analysis
The wrong navigation primitive is being used for entry into login/register from the public shell.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`

## Solution Strategy
- Replace destructive auth-entry navigation with forward navigation where back behavior should remain available.
- Normalize lingering legacy guest path literals.

## Side Effects
- Android back from login/register should return to the previous screen instead of exiting.

## Verification Steps
- Re-read changed files after edit.
- Run targeted type-check filtering.
