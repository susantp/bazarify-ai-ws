# Mobile Expo SDK 57 / Xcode 27 Upgrade — Verification

Date: 2026-09-24

## Results

- `bunx tsc --noEmit` — passed.
- `bun run lint` — passed with 15 existing warnings and no errors.
- `bunx expo install --check` — passed using the local SDK dependency map;
  network validation was unavailable in the environment.
- `bunx prettier --check` on all touched files — passed.
- `git diff --check` — passed.
- `bunx jest --runInBand --watch=false` — 124 suites passed, 162 tests passed.
- `bunx expo prebuild --clean` — passed; CocoaPods installed successfully.
- Xcode 27 native build — passed with 0 errors and 2 Xcode script-phase
  dependency warnings.
- Initial iOS 27 simulator smoke — **failed after install**: the app quit
  immediately because the generated project lacked scene lifecycle support.
  The simulator diagnostic was `Application failed to launch: UIScene life
  cycle is required for apps built with this SDK.`
- Durable native correction — `expo-build-properties` with
  `ios.enableSceneSupport: true`, followed by `expo prebuild --clean`,
  generated `UIApplicationSceneManifest` and `EXExpoAppSceneDelegate`.
- Expo Router migration correction — replaced the three application-level
  `@react-navigation/*` imports rejected by SDK 57 with
  `expo-router/react-navigation` and `expo-router/js-tabs` entry points.
- End-to-end iOS 27 simulator smoke — passed after both corrections:
  `bun run start` accepted `i`, Expo logged the Device Hub URL, Metro bundled
  3,590 modules successfully, Bazarify remained alive, and a simulator
  screenshot showed the rendered home screen with the location permission
  prompt and development menu. No new `Bazarify*.ips` crash report was created
  during the post-fix run.
- `bunx tsc --noEmit` — passed after the final import migration.
- `bun run lint` — passed with 15 warnings and no errors.
- `bunx expo install --check` — passed; dependencies are up to date.
- `bunx prettier --check` on all touched files — passed.
- `git diff --check` — passed.
- `bunx jest --runInBand --watch=false` — 124 suites passed, 162 tests passed.

## Diagnostics not marked green

- Expo Doctor could not complete its Expo API and React Native Directory
  metadata checks because network access was unavailable. Its local run passed
  the project checks except for the existing `@expo/vector-icons` plus scoped
  vector-icons overlap and those network-backed checks. The app actively uses
  `@expo/vector-icons`; removing it would be an unrelated breaking migration.
- Xcode reported two non-blocking script-phase warnings for Sentry symbol
  upload and Expo Dev Launcher local-network-key stripping.

## Residual risk

The SDK upgrade and runtime corrections were committed as `5f91c4a` and pushed
to `origin/codex/mobile-theme-cohesion`. The user's pre-existing theme edits
remain unstaged and were not included. The generated native projects are local
ignored output and will be regenerated from `app.config.ts` in another clone.
The simulator still has expected development-time location permission and
dev-menu overlays; those are not app crashes.
