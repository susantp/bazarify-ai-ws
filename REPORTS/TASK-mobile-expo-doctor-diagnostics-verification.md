# Mobile Expo Doctor diagnostics — verification

Date: 2026-09-24

## Problem statement

Resolve the outstanding Expo Doctor findings and restore clean mobile
validation after the native runtime recovery.

## Confirmed facts

- Mobile commit `8737b3283fad023e4a9cc84ec7f043b05f3563b8` is pushed on
  `codex/mobile-expo-doctor-cleanup` and fast-forwarded to
  `mobile-design-system/main`.
- Mobile `release-next` was not changed. The story remains separate from the
  release branch pending explicit promotion approval.
- Consumer, backend, and infra repositories were not changed by this slice.

## Assumptions

- This slice changes JavaScript dependencies and code only; native rebuilding
  is unnecessary when no native dependency or configuration changed.

## Root cause analysis

- Doctor's dependency-tree lookup failed because the Babel direct range and
  override disagreed.
- Directory warnings were caused by unused packages and an unmaintained
  Markdown package.
- ESLint's process failure came from incompatible global AJV overriding.
- The declared Jest runner encountered tests written against Bun's runner.

## Affected modules

- Mobile `package.json`, `bun.lock`, source and Jest test files (16 files in
  total, summarized in commit `8737b32`).
- Brain active context and the implementation/verification task pair.

## Solution strategy

Correct the package metadata and AJV ranges, remove unused dependencies,
replace the unmaintained Markdown dependency, align tests with Jest, and fix
the hook ordering issue. Validate with the repository's Bun scripts and the
existing native runtime.

## Side effects

- No native rebuild was run for this JS/dependency-only patch.
- Existing ignored local environment and generated native directories remain
  local and untracked.
- The slice was pushed to the story branch; release promotion remains pending
  its own explicit approval.

## Verification steps

- `bun run test --runInBand --watchAll=false`: 124 suites and 162 tests passed.
- `bunx expo-doctor`: 18/18 checks passed.
- `bunx expo install --check`: passed.
- `bunx tsc --noEmit`: passed.
- `bun run lint`: zero errors; 14 warnings remain.
- Touched-file Prettier check and `git diff --check`: passed.
- `bunx expo export --platform all`: Android, iOS, and web bundles completed;
  135 routes were statically rendered.
- The existing Android emulator displayed the buyer Home with its already
  running Metro server. Filtered Android logs contained no matching app
  exception during the inspected window.
- Residue audit: stricter unused-local/type scan produced no touched-file
  diagnostics; no new exports, TODO/FIXME markers, or placeholder stubs were
  introduced. Temporary verification outputs and mobile `.DS_Store` files
  were removed; `.env` and generated native directories were left untouched.

## Promotion addendum — 2026-09-24

- After explicit approval, mobile `release-next` was fast-forwarded from
  `75c4eb3e2104c0963da8d70414da85d00473ee84` to the story tip
  `8737b3283fad023e4a9cc84ec7f043b05f3563b8` and pushed to origin.
- The fast-forward included the complete mobile design-system story: 233
  commits and 308 changed files relative to the prior release tip.
- Final fetch confirmed `origin/release-next` and
  `origin/mobile-design-system/main` both resolve to `8737b32`; the local
  mobile checkout is clean.
