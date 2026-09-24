# Mobile Expo SDK 57 / Xcode 27 Upgrade — Plan

## Problem statement

The SDK 54 mobile app cannot use Expo's automatic iOS launch shortcut with
Xcode 27 because its CLI does not recognize Device Hub.

## Confirmed facts

- SDK 57 is the current stable Expo line visible in the official SDK reference.
- The current project is on SDK 54 / React Native 0.81.
- Native folders are ignored/generated, not tracked.

## Assumptions

- Preserve the existing app behavior and local `.env`; do not migrate secrets
  or commit local configuration.

## Root cause analysis

The versioned Expo CLI is behind the Xcode 27 Device Hub support added to newer
Expo CLI lines.

## Affected modules

- `package.json`, `bun.lock`, generated `ios/`, generated `android/`, and any
  source files exposed by SDK 57 diagnostics.

## Solution strategy

- Use Bun to upgrade Expo to SDK 57 and align dependency versions.
- Resolve any SDK 57 migration errors narrowly, preserving existing behavior.
- Regenerate CNG native projects only after dependency alignment.
- Verify static and native launch behavior before presenting the verification
  gate.

## Side effects

- Major Expo/React Native dependency update.
- Possible native project regeneration and platform-specific compatibility work.

## Verification steps

- Install/alignment check and Expo Doctor.
- TypeScript, lint, and focused tests.
- Expo export/config checks.
- iOS simulator launch using `bun run start` and the `i` shortcut.
