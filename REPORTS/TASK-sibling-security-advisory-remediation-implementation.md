# Cross-sibling dependency security remediation — implementation

## Problem statement

Remediate dependency advisories on the vendor, backend, consumer, and mobile
repositories' `main` lines, preserving their existing feature branches and
opening one review PR per repository.

## Confirmed facts

- Repository roots and remotes are recorded in `CORE/SOURCE_OF_TRUTH.md`.
- All three new branches were based on the fetched `origin/main` commit for
  their repository. Existing P7/P8 feature refs were not changed.
- Vendor remediation was already pushed as `69a47720` on
  `codex/vendor-dependabot-remediation`; PR #5 targets vendor `main`.
- GitHub confirmed the backend, consumer, and app repositories are owned by
  `susantp`, and the authenticated account has push permission.

## Assumptions

- `main` is the requested PR base even though the consumer repository's
  configured default branch is `release-next`.
- Changes should stay within dependency manifests and lockfiles; application
  source behavior should remain unchanged.

## Root cause analysis

The checked-in package graphs included versions inside published vulnerable
ranges. Consumer maintains both npm and Bun lockfiles, so updating only one
would have left a vulnerable resolved graph. Its API docs route also imports
Scalar directly, so that dependency had to remain and its transitive packages
were patched instead.

## Affected modules

- Vendor: `package.json`, `bun.lock`.
- Backend: `package.json`, `package-lock.json`, `composer.lock`.
- Consumer: `package.json`, `package-lock.json`, `bun.lock`.
- Mobile app: `package.json`, `bun.lock`.

## Solution strategy

Use repository-specific patched versions, preserve application source and
product behavior, respect Expo SDK 54's dependency matrix, then audit each
lockfile and run the repository's relevant build or package checks. Commit and
push isolated security branches, open PRs against `main`, and merge when the
dependency remediation is complete and each PR is mergeable.

## Side effects

Dependency upgrades and transitive overrides can affect build tooling. Consumer
uses version-aware overrides for packages that require multiple major lines;
Scalar remains installed. The app uses Expo-compatible SDK/dependency versions.
No application source files changed.

## Implementation

- Backend commit `435ddee` updates Vite/Laravel Vite tooling and
  `league/commonmark` to 2.10.1.
- Consumer commit `305c4c3` updates Next.js and `eslint-config-next` to 16.3.5,
  retains Scalar, adds compatible transitive security overrides, and refreshes
  both lockfiles.
- Mobile commit `4d7a306` updates Expo to 54.0.37, aligns navigation/worklets,
  and adds advisory-remediation overrides.
- Vendor commit `69a4772` was already present on its security branch.
- PRs: vendor #5, backend #51, consumer #6, and app #36. All targeted `main`,
  were confirmed mergeable with no pending reviews, and merged on 2026-09-17.
  Merge commits: vendor `bb81591`, backend `b7af417`, consumer `3f3d667`, and
  app `6922c24`.

## Verification steps

See `TASK-sibling-security-advisory-remediation-verification.md` for per-repo
audit, build, typecheck, test, Browser, and cleanup results.
