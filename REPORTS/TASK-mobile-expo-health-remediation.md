# Mobile Expo Health — Deferred Remediation

Date: 2026-08-21
Status: documented for later; intentionally outside the product-authoring phase

## Scope

The mobile repository `/Users/apache/techbizz/bazzarify-app` initially had no
`node_modules`, making Expo, Prettier, and the Tailwind Prettier plugin appear
unavailable. The dependency tree was restored with `bun install
--frozen-lockfile` from the existing `bun.lock`; no tracked mobile files
changed, and the worktree remains clean on `cosmetic`.

## Findings

- `bun run format:check` runs but reports formatting drift in 35 existing
  files. No mass formatting was applied.
- `bun run lint` crashes before linting because ESLint 10 is installed while
  `eslint-plugin-react@7.37.5` declares peer support only through ESLint 9.7.
  The repository also uses the legacy Expo ESLint configuration.
- `bunx tsc --noEmit` reports existing issues including missing
  `@testing-library/react-native` and `bun:test` declarations, a
  `Timeout`/`number` mismatch, missing `specialSale`/`price` product fields,
  and an attribute-value type export mismatch.
- Expo Doctor completed 16 of 18 checks. It reported four Expo SDK patch
  mismatches (`expo`, `expo-constants`, `expo-updates`, and `jest-expo`) plus
  React Native Directory warnings for unmaintained `clsx` and
  `react-native-markdown-display` and missing metadata for several packages.

## Deferred remediation

1. Create a dedicated mobile remediation branch.
2. Align Expo patch versions with Expo's supported installer/check workflow;
   keep `package.json` and `bun.lock` together.
3. Align ESLint with the Expo/React plugin compatibility range as one tested
   dependency change.
4. Restore missing test/runtime type declarations and fix the reported strict
   TypeScript errors.
5. Review the 35-file formatting scope, then run a bounded formatting pass.
6. Rerun formatting, lint, TypeScript, Expo Doctor, and focused tests.

This remediation is separate from product-authoring P3/P4/P5. No mobile
application code or dependency manifest was changed by this health audit.
