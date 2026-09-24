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
mobile story to `release-next` until native runtime verification is complete.

Completed and pushed:

- Mobile feature branch `codex/mobile-runtime-ecosystem-fix`, commit
  `263166f4f7f8f55a20276d8a5e8405dba17cc8a8`. The iOS helper now uses Bun,
  selects the generated `Bazarify` workspace, stops if prebuild did not create
  it, and builds at the supported iOS 15 minimum.
- Consumer feature branch `codex/consumer-home-sliders-proxy`, commit
  `fc78747971d8f499d81073532d33e1f5029986b1`. Adds the mobile home-sliders BFF
  route, payload schemas, and focused route tests.
- iOS prebuild cleared and regenerated the ignored native project; fresh
  CocoaPods installation succeeded with ExpoMaps and Reanimated 4.1.7 present.
  Xcode build passed, the app installed and launched on the already-booted iOS
  simulator, and the buyer home UI appeared behind the location-permission
  prompt.
- Consumer verification passed: 2 route tests, TypeScript, touched-file
  Prettier, diff check, and live BFF request (HTTP 200 with the expected
  paginated slider payload).
- `bunx expo install --check` passed. `bunx expo-doctor` reported 15/18 checks;
  two lookups failed because Expo Doctor 1.20.4 shells out to `npm explain` for
  absent legacy packages (`@unimodules/react-native-adapter`, `expo-cli`), and
  the React Native Directory check reported package metadata/support warnings.
  Bun `bun pm why` confirmed both legacy packages are absent from the lockfile.
- Backend remains clean on `release-next`. Mobile story is still `ac70a4f`,
  mobile `release-next` is still `75c4eb3`, and consumer `release-next` is still
  `d251e5e`; none were changed by the feature pushes.

Remaining next actions:

1. Build/install/launch on the existing Android AVD and complete a basic native
   buyer-flow smoke on Android and iOS; inspect logs for regressions.
2. Recheck the full mobile → consumer → backend slider response on-device if
   needed, without restarting already-running services unnecessarily.
3. Present the verified gate before merging feature work into the story. Keep
   `release-next` untouched until the story promotion is separately approved.

The mobile local `.env` remains ignored local configuration and must not be
committed or copied into Brain.
