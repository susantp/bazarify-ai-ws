# Mobile design-system story continuation plan

Date: 2026-09-21
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Durable topology

`release-next` is the promotion target. `mobile-design-system/main` is the
long-running story branch. Every future slice branches from the story branch,
passes the Brain Verification Gate, and merges back into the story branch. A
story merge is promoted to `release-next` only with an explicit approval.

Current refs:

- `origin/release-next`: `75c4eb3` — repaired cosmetic baseline promoted.
- `origin/codex/mobile-design-system-slice1`: `6c14713` — Slice 1 rebased onto
  the promoted release-next and verified.
- `origin/mobile-design-system/main`: `68a04a9` — story rebuilt from the
  promoted release-next and Slice 1 merged into it.

## Completed Slice 1

Slice 1 owns typed Bazarify tokens and the theme provider, adds an owned
cross-platform Carousel, replaces the native-only pager in ImageSlider,
isolates the Lexical converter for shared runtimes, and applies Metro/Jotai
compatibility fixes. The release-next session/auth shell remains intact; the
provider wraps that shell instead of replacing it. Existing callers that pass
ImageSlider's `type` prop remain source-compatible.

Verification on the rebased slice/story:

- frozen Bun install passed;
- `bunx tsc --noEmit` passed;
- focused Jest passed: 2 suites / 4 tests;
- touched-file Prettier and `git diff --check` passed.

## Next slices

1. Extract typed primitives and layout components from the audited mobile UI,
   keeping React Native and React Native Web-compatible contracts.
2. Migrate bounded NativeWind call sites to the owned tokens/primitives while
   preserving screen behavior and route contracts.
3. Move remaining domain UI to reusable data-driven components and remove
   NativeWind/Tailwind only after each bounded migration is verified.
4. Run native Android or iOS buyer smoke for the completed design-system
   story; Expo web remains supplemental compatibility evidence.

Each slice must record implementation and verification evidence in Brain,
remain isolated from `release-next`, and stop at the Verification Gate before
cleanup, commit, or promotion.

## Dependency boundary

The promotion kept release-next's security overrides except the known
Metro-incompatible `image-size` v2 override. The dependency audit and any
replacement compatible remediation are a separate, explicit follow-up; do not
reintroduce that override while Slice 1's Metro compatibility remains active.
