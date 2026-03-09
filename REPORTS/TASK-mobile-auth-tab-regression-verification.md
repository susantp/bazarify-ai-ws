# Problem Statement
Verify the fix for the mobile public account-tab runtime regression introduced by invalid Expo Router tab options.

## Confirmed Facts
- The changed file is `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`.
- Final account-tab configuration is now declarative:
  - `href: accountHref`
  - no custom `tabBarButton`
- The prior invalid combination is removed.

## Assumptions
- Restoring Expo Router’s native tab-link behavior resolves the runtime error observed during guest-root render.

## Verification Results
- Re-read the final `_layout.tsx` file after edit and confirmed the invalid `href + tabBarButton` combination no longer exists.
- Ran targeted TypeScript filtering for the changed file:
  - `bunx tsc --noEmit 2>&1 | rg 'app/\\(public\\)/\\(tabs\\)/_layout.tsx' || true`
  - Result: no matches
- Reviewed the final diff for `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx` and confirmed the change is limited to removing the invalid tab-button override and restoring `href: accountHref`.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`

## Side Effects
- The account tab now again uses standard Expo Router tab navigation, which is the correct contract for this layout.

## Verification Steps
- Completed final file inspection.
- Completed targeted TypeScript filter.
- Completed diff review for the changed layout file.
