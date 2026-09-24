# Mobile Expo SDK 57 / Xcode 27 Upgrade — Analysis

## Problem statement

The mobile app runs Expo SDK 54 with `@expo/cli` 54.0.27. Xcode 27 replaced
`Simulator.app` with Device Hub, so `bun run start` followed by `i` fails before
the app launch flow can reach the simulator.

## Confirmed facts

- Mobile root: `/Users/apache/techbizz/bazzarify/src/mobile`.
- Current Expo package: `54.0.37`; current CLI: `54.0.27`.
- Current React Native package: `0.81.5`; current React package: `19.1.0`.
- Current Node: `22.16.0`; current Bun: `1.3.14`.
- Current Xcode: `27.0`; `xcode-select` already points to
  `/Applications/Xcode.app/Contents/Developer`.
- Xcode contains `DeviceHub.app` at
  `/Applications/Xcode.app/Contents/Applications/DeviceHub.app` and no
  `Simulator.app` at the legacy path.
- Expo SDK 57 targets React Native `0.86`, React `19.2.3`, and Xcode `26.4+`;
  Node 22.13+ is required.
- `ios/` and `android/` exist locally but are not tracked by Git, so the app is
  using generated native projects rather than tracked native source.
- The local `.env` is ignored and remains out of scope for this upgrade.

## Assumptions

- The user's request to update the legacy stack authorizes the dependency and
  generated-native-project upgrade, but not a commit or push.
- The target should be stable Expo SDK 57 rather than an unreleased canary.

## Root cause analysis

Expo CLI 54 only knows the legacy Simulator application path and does not
support Xcode 27 Device Hub. Expo's Device Hub support is present in newer CLI
lines; SDK 54's backport is not yet published.

## Affected modules

- Mobile `package.json` and `bun.lock`.
- Generated `ios/` and `android/` directories, if regenerated.
- Expo configuration and any code affected by SDK 55–57 dependency/API changes.

## Solution strategy

1. Upgrade Expo to SDK 57 and align Expo-managed dependencies with
   `bunx expo install --fix`.
2. Regenerate ignored native projects with the SDK 57 config where required.
3. Run Expo diagnostics, type/lint checks, focused tests, and export checks.
4. Verify the Xcode 27 `expo start --ios` path if the local environment permits.

## Side effects

- React Native moves from 0.81 to 0.86 and may expose native or JS breaking
  changes across the app.
- Dependency lockfile and generated native output will change.
- This task will not commit or push without explicit user approval after the
  verification gate.

## Verification steps

- `bunx expo install --check`
- `bunx expo-doctor`
- `bunx tsc --noEmit` or the repository's configured type check
- focused Jest/lint checks
- Expo config/export resolution
- Xcode 27 simulator launch smoke, where supported by the local environment
