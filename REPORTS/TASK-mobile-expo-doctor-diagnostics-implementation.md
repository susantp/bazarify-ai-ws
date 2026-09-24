# Mobile Expo Doctor diagnostics — implementation

Date: 2026-09-24

## Problem statement

Expo Doctor remained at 15/18 after native runtime recovery, with dependency
tree lookup failures and React Native Directory warnings. The mobile app also
had an ESLint runtime crash, Jest-discovered tests using Bun-only APIs, and a
Rules of Hooks violation that prevented a clean validation baseline.

## Confirmed facts

- Expo Doctor 1.20.4 was invoked with Bun but internally ran `npm explain`.
- The project declared `@babel/core` as `^7.28.3` while an override required
  `^7.29.7`, causing npm's dependency explanation to fail with `EOVERRIDE`.
- React Native Directory flagged unused `react-native-heroicons` and an
  actively used but unmaintained Markdown package. `underscore` had only two
  uses and could be replaced by native array operations.
- A broad AJV override allowed the AJV 8 version into an ESLint dependency
  requiring AJV 6, causing ESLint's `missingRefs` runtime failure.
- The declared package test script is Jest; several `.test.ts` files used
  `bun:test` or top-level dynamic imports instead.

## Assumptions

- The maintained `@ronradtke/react-native-markdown-display` fork preserves the
  existing Markdown renderer API required by this app.
- Current package scripts and Bun lockfile are authoritative for validation.

## Root cause analysis

The dependency explanation check failed because the direct Babel range and
override contradicted each other. Doctor's project-directory warnings came
from packages no longer needed or packages without maintained directory
metadata. ESLint crashed because AJV major versions were overridden globally
instead of by the consumers' compatible ranges. Jest could not correctly
execute tests authored for Bun, and `ProductCard` conditionally returned
before calling its theme hook.

## Affected modules

- `package.json`, `bun.lock`
- Mobile Markdown rendering and two Underscore call sites
- `ProductCard` hook order
- Jest test files across account, auth, core, order, and product modules

## Solution strategy

- Align the Babel direct dependency and override.
- Remove unused dependencies; replace the unmaintained Markdown renderer with
  its maintained fork; replace the two Underscore operations with native array
  methods.
- Scope AJV overrides by version range to satisfy each dependency tree.
- Convert tests run by the declared Jest script to Jest APIs and fix async test
  interactions.
- Call the theme hook before the conditional return.

## Side effects

- The app's Markdown renderer package changed to the maintained fork while
  preserving its current rendering contract.
- No native module or native project configuration changed.
- The existing Android emulator and Metro process were reused.

## Verification steps

- Full verification and residue evidence: `TASK-mobile-expo-doctor-diagnostics-verification.md`.
