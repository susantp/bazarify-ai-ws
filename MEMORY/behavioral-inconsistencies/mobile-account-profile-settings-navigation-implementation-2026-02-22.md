## Date
2026-02-22

## Scope (repos + directories)
- `mobile`: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/**`
- `mobile`: `/Users/apache/techbizz/bazzarify-app/components/account/**`
- `mobile`: `/Users/apache/techbizz/bazzarify-app/components/common/**`
- `mobile`: `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/**`

## Phase 0 Preflight Files Read
- `invariants.md`
- `behavior-anchors.md`
- `change-log.md`
- `README.md`
- `behavior-map.md`

## Relevant Prior Reports Read
- `mobile-navigation-stabilization-addendum-2026-02-18.md`
- `guest-domain-access-regression.md`
- `authenticated-root-mount-target-and-header-fix.md`

## System Map (modules involved)
- Account profile screen: `app/(private)/(tabs)/account/profile.tsx`
- Account stack registration: `app/(private)/(tabs)/account/_layout.tsx`
- Account header composition: `components/account/AccountHeader.tsx`
- Shared header control: `components/common/ScreenHeader.tsx`
- Settings screen + logout hook: `app/(private)/(tabs)/account/setting/index.tsx`, `modules/account/hooks/settings/useSettingScreen.tsx`
- Settings nested stack: `app/(private)/(tabs)/account/setting/_layout.tsx`, `app/(private)/(tabs)/account/setting/[id].tsx`

## Authority / Ownership Matrix
- Auth domain transition authority: root auth resolver/provider (unchanged in this task).
- Account stack route ownership: `app/(private)/(tabs)/account/_layout.tsx`.
- Profile back behavior ownership (hardware only): `profile.tsx` via `BackHandler` + `router.replace("/(public)/(tabs)")`.
- Header interaction ownership:
  - shared back affordance behavior: `ScreenHeader`.
  - account profile header interactivity decision: `AccountHeader` (`interactive={false}`).
- Settings route ownership: `app/(private)/(tabs)/account/setting/**` with stack-local registration in `setting/_layout.tsx`.

## Root Cause Statement
The profile/settings regressions were caused by competing navigation intents inside account-local UI controls after the capability split:
1) profile header acted as a back/navigation trigger even on root profile context, causing self-navigation or unexpected stack mutations;
2) settings entry path required strict alignment with account nested route ownership (`/account/setting` -> `setting/index.tsx` + `setting/_layout.tsx`);
3) hardware back on profile needed explicit replacement target to avoid app-close behavior when profile is the stack root.

The implemented stabilization makes profile header non-interactive, keeps settings navigation on canonical `/account/setting`, and forces hardware back from profile to public tabs.

## Evidence (file paths + function/branch identifiers)
1. Profile hardware-back override:
- File: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/profile.tsx`
- Branch: `useFocusEffect(...)` + `BackHandler.addEventListener("hardwareBackPress", ...)`
- Behavior: `router.replace("/(public)/(tabs)")`, returns `true` to consume native back.

2. Header interactivity gate:
- File: `/Users/apache/techbizz/bazzarify-app/components/common/ScreenHeader.tsx`
- API: `ScreenHeaderProps.interactive?: boolean` (default `true`)
- Branch: `disabled={!interactive}` and chevron render guarded by `interactive && canGoBack`.

3. Account header disables navigation side effects:
- File: `/Users/apache/techbizz/bazzarify-app/components/account/AccountHeader.tsx`
- Usage: `<ScreenHeader ... interactive={false} />`
- Settings entry: `router.push({ pathname: "/account/setting" })`.

4. Settings route registration remains valid under private account stack:
- File: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/_layout.tsx`
- Route registration: `<Stack.Screen name="setting" ... />`
- Nested ownership: `app/(private)/(tabs)/account/setting/_layout.tsx` declares `index`, `[id]`, `address`.

5. Settings screen and item routing:
- File: `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/setting/index.tsx`
- Hook call: `useSettingScreen()`
- File: `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- Branch: `router.push(\`/account/setting/${item.id}\`)` and logout state mutation path.

## Drift Checks Performed
- Path ownership scan:
  - `find app -type f` filtered for account/setting/profile ownership.
- Route target verification:
  - `rg "account/setting|account/settings"` across `app/` and `modules/`.
- Stack registration verification:
  - inspected `account/_layout.tsx` and `account/setting/_layout.tsx`.
- No runtime behavior changes were introduced during this documentation task; no code edits or tests were run.

## Outcome
The account-profile/settings instability has been documented with concrete ownership and branch evidence, sufficient for deterministic maintenance follow-up without additional discovery.
