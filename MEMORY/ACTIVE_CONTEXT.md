# Active Context — mobile design-system closeout

Date: 2026-09-23

## Completed work

- Mobile design-system Slice 114 removed the NativeWind/Tailwind runtime,
  dependencies, configuration, generated type declarations, and unused helper.
  The project now uses the owned Bazarify design-system contracts and React
  Native styling.
- Feature commit `9361c05` and story merge `ac70a4f` are pushed. The mobile
  checkout is `mobile-design-system/main` at `ac70a4f`, matching
  `origin/mobile-design-system/main`; its tracked working tree is clean.
  `release-next` was not changed.
- Implementation and verification evidence:
  `REPORTS/TASK-mobile-design-system-slice114-remove-nativewind-runtime-implementation.md`
  and
  `REPORTS/TASK-mobile-design-system-slice114-remove-nativewind-runtime-verification.md`.
- Verification passed: TypeScript, touched-file Prettier, diff check, Expo
  config resolution, and Android/iOS/web static export (135 routes). Repository
  source and Bun lock have no remaining NativeWind, Tailwind, or `className`
  references. No tests were added for the configuration/dependency cleanup.
- No native Android or iOS smoke was completed. Static export is not native
  runtime evidence. The verification report records this boundary.
- Residue review: paired implementation/verification reports exist; the slice
  adds no exports, aliases, TODO/FIXME markers, or placeholder routes. The
  story repository has no tracked modifications.

## Active task — native runtime and ecosystem regression

Date: 2026-09-24. This work is underway on feature branches; do not promote the
mobile story to `release-next` without a separate explicit approval.

Completed and pushed:

- Mobile feature branch `codex/mobile-runtime-ecosystem-fix`, commit
  `263166f4f7f8f55a20276d8a5e8405dba17cc8a8`. The iOS helper now uses Bun,
  selects the generated `Bazarify` workspace, stops if prebuild did not create
  it, and builds at the supported iOS 15 minimum. After native verification,
  this commit was fast-forwarded into `mobile-design-system/main` and pushed;
  that story branch now points to `263166f`.
- Consumer feature branch `codex/consumer-home-sliders-proxy`, commit
  `fbf6909a265f510a71bb3c14143d0e5762aaf0dc` (includes prior
  `fc78747971d8f499d81073532d33e1f5029986b1`). Adds the mobile home-sliders BFF
  route and payload schemas, and accepts the backend's valid `parent: null` for
  root categories. A focused BFF regression test covers the root category.
- iOS prebuild cleared and regenerated the ignored native project; fresh
  CocoaPods installation succeeded with ExpoMaps and Reanimated 4.1.7 present.
  Xcode build passed, the app installed and launched on the already-booted iOS
  simulator, and the buyer home UI appeared behind the location-permission
  prompt.
- Consumer verification passed: 2 route tests, TypeScript, touched-file
  Prettier, diff check, and live BFF request (HTTP 200 with the expected
  paginated slider payload). The category screen initially exposed a second
  live error: the BFF returned 502 because its Zod schema rejected the
  root-category `parent: null`. After widening the schema and pushing consumer
  commit `fbf6909`, the same live category request returned HTTP 200 and the
  existing Android app navigated from Home through Mens Fashion to Products.
  The screen left Loading and no new Metro errors appeared after the repeat.
- Android native rebuild used the already-running AVD and existing Metro port.
  The first Gradle attempt exposed host JDK 27, unsupported by the Kotlin
  settings plugin; a scoped JDK 17 selection made the declared Android helper
  complete (`BUILD SUCCESSFUL`). The APK installed and launched; ExpoMaps was
  autolinked and the buyer Home and category screens rendered. The first
  category attempt failed on the BFF 502 above; the repeated navigation after
  its fix reached Products.
- `bunx expo install --check` passed. `bunx expo-doctor` reported 15/18 checks;
  this is not an all-green result. Although the command was launched with
  `bunx`, Expo Doctor 1.20.4 itself invoked `npm explain` and returned nonzero
  for absent legacy packages (`@unimodules/react-native-adapter`, `expo-cli`).
  Separate Bun `bun pm why` checks confirmed neither package exists in the
  project lockfile. The React Native Directory check also reported metadata
  and support warnings. Do not describe Expo Doctor as passing; the native
  builds and runtime checks passed independently.
- Backend remains clean on `release-next`. Mobile `release-next` remains
  `75c4eb3`; consumer `release-next` remains `d251e5e`; neither was changed.
- Verification details and the schema root cause are recorded in
  `REPORTS/TASK-mobile-native-runtime-ecosystem-regression-verification.md`.

Remaining next actions:

1. Resolve or explicitly disposition the Expo Doctor 15/18 dependency-tree
   failures and React Native Directory warnings; do not call that tool green.
2. The consumer fix remains pushed on `codex/consumer-home-sliders-proxy` and
   has not been merged to consumer `release-next`.
3. Mobile runtime feature is now in the mobile story branch. Keep every
   `release-next` branch untouched until its promotion is separately approved.

The mobile local `.env` remains ignored local configuration and must not be
committed or copied into Brain.
