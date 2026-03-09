# Problem Statement
Remove the account-tab runtime regression introduced by invalid Expo Router tab configuration while preserving the intended guest/private account destination behavior.

## Confirmed Facts
- The regression is isolated to the public tabs layout.
- The desired account destination already exists as `accountHref`.

## Assumptions
- No other mobile auth files need to change for this regression fix.

## Root Cause Analysis
The regression is configuration-level, not architectural: a single tab screen violates Expo Router’s option contract.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`
- `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-tab-regression-*.md`

## Solution Strategy
1. Replace the invalid account-tab options with a pure `href: accountHref`.
2. Verify the changed file no longer appears in targeted type-check output.
3. Persist implementation, verification, and cleanup reports.

## Side Effects
- None expected outside the account tab.

## Verification Steps
- Inspect final tab options in `_layout.tsx`.
- Run targeted `bunx tsc --noEmit` filtering for the changed file.
