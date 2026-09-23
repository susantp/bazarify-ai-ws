# Mobile design-system Slice 114 — NativeWind runtime removal

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

Slice 113 reduced source `className` usage to zero, but a full repository audit
found the NativeWind integration still installed and wired through Babel,
Metro, PostCSS, Tailwind config, a global stylesheet, generated type
references, and the project guideline. That did not satisfy the user's stated
goal to remove NativeWind from the project.

## Confirmed facts

- `className` appeared only in stale component props/declarations after Slice
  113; no rendered caller needed the props.
- `utils/tailwindHelper.ts`, `clsx`, and `tailwind-merge` had no consumers beyond
  the helper itself.
- Sentry's Metro config and the Jotai package-exports resolver override must
  remain.
- The story base was `24e2609`.

## Assumptions

- `babel-preset-expo` supplies the needed React JSX transform without
  NativeWind's JSX import source or Babel plugin.
- NativeWind, Tailwind, class merging, and Tailwind Prettier packages have no
  remaining consumers after the repository-wide search.

## Root cause analysis

The earlier inventory counted `className` usage but did not treat the
styling-runtime integration and dead helper dependencies as part of the
NativeWind removal requirement.

## Affected modules

- Babel, Metro, TypeScript, package and Bun lock configuration
- root layout and styling documentation
- legacy account input component prop declarations
- NativeWind/Tailwind config, stylesheet, ambient types, and helper files

## Solution strategy

Remove NativeWind and Tailwind wiring from the app entry and build configs.
Remove unused styling dependencies through Bun, delete dead support files,
remove stale `className` props, and update the guideline to direct new UI to
the owned design system and React Native styles.

## Side effects

No NativeWind-dependent rendered component remains. Sentry Metro support,
Jotai's resolver compatibility setting, Expo, and owned design-system
presentation remain in place.

## Verification steps

TypeScript, touched-file Prettier, `git diff --check`, Expo config resolution,
and Expo static export for Android, iOS, and web passed. A repository-wide
search returned no NativeWind, Tailwind, or `className` references outside
dependencies/build output. The temporary export output was removed.
