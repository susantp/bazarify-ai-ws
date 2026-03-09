# Problem Statement
Implement the smallest safe fix for the mobile account-tab regression caused by invalid Expo Router tab options.

## Confirmed Facts
- `accountHref` already computes the correct destination from centralized auth state.
- The regression comes from using `href` and `tabBarButton` together on the same tab.

## Assumptions
- Using only `href: accountHref` is sufficient and matches the original desired navigation result.

## Root Cause Analysis
The bug was introduced by an unnecessary manual tab button override on top of a destination that Expo Router already supports declaratively.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`

## Solution Strategy
- Remove the manual `router`-based tab button override.
- Keep the account tab declarative with `href: accountHref`.

## Side Effects
- Tab handling returns to Expo Router’s native tab-link behavior.

## Verification Steps
- Re-open the changed layout file after edit.
- Run targeted verification for the changed file.
