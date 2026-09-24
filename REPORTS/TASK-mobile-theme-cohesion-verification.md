# Mobile theme cohesion — verification

Date: 2026-09-24

## Problem statement

The app should follow the system light or dark appearance. Its content already used the owned theme, but the header and bottom navigation did not form a coherent dark surface. The initial light-only correction misunderstood the requirement and has been superseded in the current uncommitted patch.

## Confirmed facts

- The mobile feature branch is `codex/mobile-theme-cohesion`, one SDK-upgrade commit ahead of `release-next` at this checkpoint.
- The SDK 57 upgrade is committed as `5f91c4a`. The theme patch remains uncommitted.
- `BazarifyThemeProvider` supports the system color scheme. The light palette uses white content; the dark palette uses navy content.
- The existing iPhone 18 Pro simulator runs the app over Metro port 8082. After the user reloaded the installed app, switching the simulator appearance changed the rendered app between the dark and light palettes without starting another Metro server.
- The owned design-system plan explicitly calls for React Native `useColorScheme` to drive light and dark changes.

## Assumptions

- Light mode retains the established orange header, navy location strip, and white content. Dark mode uses slate navigation chrome, dark content and tabs, readable chrome text, and orange accents.

## Root cause analysis

The root design-system and React Navigation providers originally followed the device scheme, but the buyer tab bar had hardcoded white surfaces and fixed light blur. Header surfaces reused the primary CTA token in both modes, and the dark location strip used `textInverted`, whose dark value is near-black on navy. The first attempted correction pinned the entire app to light mode; the user clarified that both system modes must remain supported.

## Affected modules

- Root provider and buyer tab layout — follow system appearance and use themed tab surfaces and icons.
- Theme tokens and shared navigation compositions — distinguish navigation chrome, its foreground, search input, and location-strip foreground from primary CTA colors.
- Home, account, cart, vendor banner, and payment confirmation surfaces — consume the matching semantic colors.

## Touched files

- `modules/core/providers/coreProviders.tsx` — restore the missing SDK 57 dark navigation-theme import.
- `app/(public)/(tabs)/_layout.tsx` — derive buyer tab surfaces, blur tint, borders, and icon colors from the selected theme.
- `components/design-system/theme/tokens.ts` — define semantic navigation and location colors in both palettes.
- `components/design-system/compositions/page-shell.tsx` — match the top safe-area surface to the header.
- `components/design-system/compositions/app-bar.tsx` — use navigation chrome and its foreground.
- `components/design-system/compositions/search-app-bar.tsx` — use navigation chrome and a matching search input surface.
- `components/design-system/compositions/search-launcher.tsx` — use the themed search surface and a readable dark logo.
- `components/home/TopBar.tsx` — theme the Home header and action icons.
- `components/home/DeliveryBar.tsx` — theme the location strip and fit its unavailable state without overflow.
- `components/account/AccountHeader.tsx` — theme account navigation chrome and settings icon.
- `components/cart/CartHeader.tsx` — theme cart navigation chrome.
- `components/vendor/VendorBanner.tsx` — keep banner foreground readable in dark mode.
- `app/(private)/(tabs)/cart/paymentScreen/[id].tsx` — keep the informational icon visible on a dark surface.

## Solution strategy

Use one system scheme for both the owned design system and React Navigation. Keep light-mode brand styling, use related dark surfaces for header, location strip, content, and tab bar, and retain orange as the accent. Preserve routes and actions.

## Side effects

- System dark mode again turns app surfaces navy and darkens navigation chrome; system light mode retains white content and the orange brand header.
- The tab bar now uses the selected design-system palette rather than separate legacy color constants.
- The dark search logo is tinted for contrast. The location-unavailable row fits inside its strip and preserves the refresh action after permission denial.

## Verification steps and results

- `bunx tsc --noEmit` — passed.
- Touched-file Prettier check — passed.
- Full `bunx jest --runInBand --watch=false` — 124 suites and 162 tests passed before the final search and location-strip polish. The four focused suites for those final files and theme tokens passed afterward (6 tests).
- `bun run lint` — 0 errors, 15 existing warnings after correcting touched-file formatting.
- `git diff --check` — passed.
- Existing Metro listener on port 8082 — `packager-status:running`.
- Native iOS dark screenshot (`/tmp/bazarify-theme-system-dark-final.png`) — dark header, search field, location strip, content, and tab bar; readable icons and location action; orange selected tab.
- Native iOS light screenshot (`/tmp/bazarify-theme-system-light.png`) — established orange header and navy location strip with white content and tab bar. The simulator was restored to its original light appearance after comparison.
- Android debug build — the repository's `scripts/android-build-steps-dev.sh` passed with JDK 17 (`BUILD SUCCESSFUL`, 649 tasks). Its generated native project remains ignored by Git.
- Native Android dark screenshot (`/tmp/bazarify-theme-android-dark-final.png`) — the loaded Home screen uses coordinated slate header, dark search and location surfaces, navy content, and dark bottom tabs; foregrounds are readable and the selected tab remains orange.
- Native Android light screenshot (`/tmp/bazarify-theme-android-light-later.png`) — a system appearance switch without app reload restored the orange header, navy location strip, white content and bottom tabs. The first capture during the transition briefly contained mixed colors; the settled screen was consistent.
- Native Android Account screenshots (`/tmp/bazarify-theme-android-account-light.png`, `/tmp/bazarify-theme-android-account-dark-final.png`) — the second tab's content, text, and bottom navigation followed the same system switch. The emulator was restored to its original dark appearance afterward.
- Recent Android logcat contained no `FATAL EXCEPTION`, `ReactNativeJS` error, or `AndroidRuntime` exception matching the smoke window.

## Verification boundary

Automatic approval review rejected agent-initiated app relaunch, citing the user's earlier restriction against recreating the running host process. The user reloaded the existing development app, so both modes were verified without an agent-initiated relaunch. The app shows a concise location-unavailable state because permission was denied; location acquisition itself was not tested. The Expo development gear overlay appears in the screenshots and is not app chrome.

Android's development launcher displayed a warning about an earlier app crash before the newly built client connected to the already-running Metro server. The new APK loaded Home and Account successfully. The development gear overlay obscures a small part of the header in Android screenshots; it is not app chrome. The Android build emitted third-party deprecation and manifest warnings but completed successfully.

## Residue audit

- Semantic navigation color keys each have consumers in shared chrome or screen components; the change adds no standalone exported helper, component, route, or compatibility alias.
- Added semantic color properties are referenced in the design-system token object and its call sites.
- The touched-file unused-symbol audit reported existing unused default `React` imports in eight touched files. These import lines were unchanged by the patch; no newly introduced unused local or type was found. The ordinary project TypeScript check passed.
- The session diff adds no TODO/FIXME, placeholder route, empty stub, or commented-out code.
- The implementation and verification reports are paired.

## Delivery checkpoint

- Theme implementation committed as `1e83934116f1041ce75953a80c22e639b5f37340` (`Make mobile navigation follow system theme`) and pushed to `origin/codex/mobile-theme-cohesion`.
- Remote refs were checked before and after delivery. The approved fast-forward moved `mobile-design-system/main` from `8737b32` to `1e83934`; the story branch was pushed. Mobile `release-next` remains at `8737b3283fad023e4a9cc84ec7f043b05f3563b8` and was not changed.
- The feature branch and story branch both now point at `1e83934`; the story contains SDK 57 base `5f91c4a` plus theme fix `1e83934`. Promotion from story to `release-next` still requires its separate approval.

## Gate

The previous light-only verification gate was withdrawn after the user corrected the requirement. The corrected patch has now completed verification; cleanup, commit, push, and Brain reconciliation remain behind a new Verification Gate.
