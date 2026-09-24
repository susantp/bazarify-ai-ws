# Mobile native runtime and ecosystem regression — verification

Date: 2026-09-24

## Problem statement

After removing NativeWind in mobile Slice 114, the installed Android app showed
`Cannot find native module ExpoMaps`. The native project needed a clean rebuild
and the existing app flow needed verification against the running Bazarify
services before promoting the runtime fix.

## Confirmed facts

- Mobile feature branch `codex/mobile-runtime-ecosystem-fix` was committed as
  `263166f` and fast-forwarded to `mobile-design-system/main`; both refs are
  pushed at `263166f`.
- Consumer feature branch `codex/consumer-home-sliders-proxy` is pushed at
  `fbf6909`, including the earlier sliders BFF commit `fc78747`.
- Backend remains clean on `release-next`. Mobile and consumer `release-next`
  were not modified.
- Fresh iOS prebuild and CocoaPods install completed. Xcode built, installed,
  and launched the buyer Home on the already-running simulator.
- Android's first Gradle attempt ran under host JDK 27 and failed in the Kotlin
  settings plugin. Selecting the installed JDK 17 only for the declared build
  command produced a successful build. The APK installed and launched on the
  existing AVD with ExpoMaps autolinked.
- The app's category navigation initially exposed a real Consumer BFF 502.
  The live backend serializer emits `parent: null` for a root category, while
  Consumer's `CategoryRecursiveWithImageSchema` only allowed an object or an
  absent field. The mobile schema already allowed null.

## Assumptions

- A root category is allowed to have no parent; this is confirmed by the
  backend's `CategoryController::show` serializer and the live response.
- Draft catalog products are not expected to appear as purchasable consumer
  products; the verified category screen therefore shows its empty-product
  state when no consumer-visible products exist.

## Root cause analysis

1. The earlier Android module error was caused by running an old installed
   development client against a changed native dependency set. A clean native
   build regenerated the project and linked ExpoMaps.
2. JDK 27 was not accepted by the Kotlin settings plugin; JDK 17 is used for
   the build command without changing global Java configuration.
3. The category spinner/error was caused by Consumer rejecting a valid null
   parent in the backend payload, then converting that schema failure to 502.
4. `bunx expo-doctor` reports 15/18, not a clean pass. Expo Doctor 1.20.4
   internally invoked `npm explain` for two packages absent from the Bun
   lockfile. `bun pm why` independently confirmed the packages are absent.
   React Native Directory also reports metadata/support warnings. This result
   remains unresolved and is not called green.

## Affected modules

- Mobile: `scripts/ios-build-steps-dev.sh`; native iOS/Android generated
  projects are ignored local build output.
- Consumer: `src/modules/product/schemas/CategorySchema.ts` and the new
  `[slug]/route.test.ts` regression test.
- Brain: active context and this verification record.

## Solution strategy

- Use the repository's Bun scripts and existing native runtimes.
- Regenerate/install native dependencies from scratch, select compatible JDK
  17 only for Android Gradle, then verify native launch.
- Match the Consumer response schema to the backend's valid nullable parent
  relation, with a focused route test.
- Keep the Consumer route on its feature branch; promote no release branch
  without its explicit release gate.

## Side effects

- Existing Android emulator and Metro process were reused. Metro was restarted
  on the same port after its cached file map referenced a removed Expo
  Constants file; no parallel Metro service was left running.
- Temporary screenshots were deleted after inspection.
- No backend, consumer release, or mobile release branch was modified.
- Expo Doctor's dependency-tree and directory diagnostics remain outstanding.

## Verification steps

- iOS: clean prebuild, fresh CocoaPods install, Xcode build, install, launch;
  buyer Home appeared.
- Android: declared `scripts/android-build-steps-dev.sh` succeeded under
  scoped JDK 17; APK installed/launched; Home and category Products screens
  rendered on the existing AVD.
- Consumer regression: `bun run test
  'src/app/api/v1/consumers/categories/[slug]/route.test.ts'` — 1 pass.
- Consumer TypeScript: `bunx tsc --noEmit` — passed.
- Consumer formatting and whitespace: touched-file Prettier and `git diff
  --check` — passed.
- Live Consumer category request changed from 502 to HTTP 200 after the schema
  fix. Repeated Android navigation cleared Loading; no new Metro error output.
- Consumer sliders route tests 2/2, TypeScript, formatting, diff check, and
  live request HTTP 200 were verified on the preceding commit.
- `bunx expo install --check` passed. `bunx expo-doctor` was launched via
  Bun and reported 15/18; this is a remaining tooling diagnostic, not a pass.
- Consumer commit `fbf6909` is pushed to
  `origin/codex/consumer-home-sliders-proxy`; mobile story and runtime feature
  are pushed at `263166f`. Backend is clean on `release-next`.
