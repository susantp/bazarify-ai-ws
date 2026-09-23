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

## Next task — native runtime and ecosystem regression

This is a separate, not-yet-started task. First create and agree its concrete
plan, then make the app boot and verify the already-running ecosystem without
restarting existing services unnecessarily.

Known observations to investigate and repair:

1. The installed iOS development client reports `Cannot find native module
   'ExpoMaps'` from `MapView.tsx`; use the declared mobile package scripts and
   rebuild/install the correct development client, then confirm it opens the
   app rather than stopping at the development-server list or error screen.
2. Native Reanimated reports C++ 4.1.3 while JavaScript is 4.1.7; establish the
   intended dependency/native-client pairing and repair or rebuild it.
3. Mobile home requests `getHomeSliders`, which returns a consumer-BFF 404 even
   though the backend marketing-sliders endpoint exists; reconcile the BFF
   route/contract and verify the full mobile → consumer → backend response.
4. Complete a native buyer-flow smoke on available iOS and Android runtimes and
   inspect runtime logs for remaining errors. Static Expo export alone does not
   close this task.
5. Use the existing Docker backend and running consumer services as found; do
   not invent parallel servers or restart the user's processes without need.
   The mobile local `.env` uses the current host address `192.168.11.65` and is
   ignored/local configuration, not a repository change. The declared mobile
   `bun run start` session is currently active on port 8082 (exec session
   80660); inspect it before starting another Metro process.

The app repository remains on the `mobile-design-system/main` story topology.
Any implementation should use a slice branch from this story, merge back only
at the verified gate, and leave `release-next` untouched until separately
approved for promotion.
