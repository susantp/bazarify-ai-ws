# Mobile Expo SDK 57 / Xcode 27 Upgrade — Implementation

Date: 2026-09-24

## Problem statement

The mobile app was pinned to Expo SDK 54 / Expo CLI 54.0.27. Its `i` launch
shortcut still expected the legacy Simulator application, while this machine's
Xcode 27 provides Device Hub and iOS 27 simulator runtimes.

## Implementation

- Upgraded Expo from SDK 54 to SDK 57 with Bun-managed Expo dependencies.
- Regenerated the ignored `ios/` and `android/` projects with CNG and installed
  CocoaPods successfully.
- Added the durable `expo-build-properties` configuration with
  `ios.enableSceneSupport: true`. CNG applies this configuration on every
  `expo prebuild --clean`; no generated iOS file is the source of truth.
- Added the dynamically configured plugins required by the SDK 57 installer:
  `expo-image` and `expo-status-bar`.
- Removed the obsolete Android `edgeToEdgeEnabled` config entry.
- Updated React Native/Expo 57 compatibility types for Jest globals, tab
  button types, `StyleSheet.absoluteFillObject`, SF Symbol names, and the new
  `ColorSchemeName` values.
- Updated the carousel reset to avoid synchronous state updates inside an
  effect under the SDK 57 lint rules.
- Configured the `react-native-worklets` Jest resolver so Reanimated 4.5 uses
  its Jest implementation instead of the native Worklets module.
- Repointed application imports from `@react-navigation/native` and
  `@react-navigation/bottom-tabs` to the SDK 56+ Expo Router entry points
  required by Expo Router 57 (`expo-router/react-navigation` and
  `expo-router/js-tabs`).

## Runtime incident correction

- The first SDK 57/Xcode 27 native build installed successfully but crashed
  immediately because the generated app lacked the required iOS scene
  lifecycle. The simulator diagnostic was:
  `Application failed to launch: UIScene life cycle is required for apps built with this SDK.`
- The official durable fix was applied through `expo-build-properties`, then
  `expo prebuild --clean` regenerated `Info.plist` and `AppDelegate.swift`.
- The first post-fix Metro run then exposed a separate SDK 57 Expo Router
  import check. The three application-level React Navigation imports were
  migrated to Expo Router's supported entry points; the server subsequently
  bundled successfully.

## Branch and workspace boundary

- Work remained off `release-next`; the checkout is on the feature branch
  `codex/mobile-theme-cohesion`.
- The task-specific branch `codex/mobile-expo-sdk57-xcode27` exists at the
  same clean base commit, but was not checked out because this worktree already
  contained uncommitted user theme changes. Those changes were preserved.
- Commit `5f91c4a` (`fix(mobile): support Expo SDK 57 on Xcode 27`) was
  created and pushed to `origin/codex/mobile-theme-cohesion`. No merge into
  `release-next` was made, and `.env` was not modified.
- The pre-existing theme edits remain unstaged in the feature checkout.
- Generated `ios/` and `android/` remain ignored local build output.

## Preserved pre-existing edits

The worktree already had uncommitted theme changes in the public tab layout and
core providers. They were not reverted or folded into this upgrade decision.
