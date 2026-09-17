# Cross-sibling Dependency Security Remediation Plan

## Problem statement

The vendor default branch reported numerous dependency advisories. The user
requested fixes and PRs against `main` for vendor, backend, consumer, and app.
Remediate the vulnerable dependency graphs in each sibling without changing
product behavior, preserve the existing feature branches, and publish one
reviewable PR per repository where changes are needed.

## Confirmed facts

- Repository roots and remotes are defined in `CORE/SOURCE_OF_TRUTH.md`.
- Vendor remediation is committed and pushed on
  `codex/vendor-dependabot-remediation` as `69a47720`; PR #5 targets `main`.
- Backend, consumer, and app checkouts were clean before branching. Their
  feature branches remain available; dedicated security branches are based on
  fetched `origin/main`.
- Consumer's GitHub default branch is `release-next`, while the user requested
  PRs to `main`. An existing Dependabot PR #5 upgrades Next.js/sharp into
  `release-next`; it is not the requested `main` PR.
- Backend GitHub Dependabot alerts are disabled. Composer's locked audit finds
  one high `league/commonmark` advisory; root npm audit finds 9 vulnerabilities
  (1 critical, 6 high, 2 moderate).
- Consumer `main` npm audit finds 51 vulnerabilities (4 critical, 25 high,
  21 moderate, 1 low).
- App has no open GitHub Dependabot alerts, but its locked Bun audit reports
  vulnerable packages.

## Assumptions

- `main` means the target branch in each requested PR, even where it is not
  the repository's configured default branch.
- Use the smallest compatible dependency changes, including lockfile-only
  transitive updates where possible; do not alter application behavior.
- The existing P8/P7 feature branches must remain untouched and recoverable.

## Root cause analysis

The current `main` lockfiles contain dependency versions that fall within
published advisory ranges. Vendor's findings were primarily tied to its
Next.js version. Additional roots have distinct vulnerable dependency sets,
so they require repository-specific lockfile audits rather than copying the
vendor package updates blindly.

## Affected modules

- `vendor`: `package.json`, `bun.lock` (already fixed; PR #5 open).
- `backend`: root `composer.json`/`composer.lock` and root
  `package.json`/`package-lock.json` as audit results require.
- `consumer`: `package.json`, `package-lock.json`, and `bun.lock` as required
  to keep both supported lockfiles in sync.
- `app`: `package.json` and `bun.lock`, respecting Expo SDK 54 compatibility.

## Solution strategy

For each sibling, verify the current `main` tip, run its package-manager audit,
identify safe patched versions, and update only affected direct dependencies or
transitive lock entries. Keep app package versions within the Expo SDK's
supported matrix. Run the repository's relevant lint, typecheck, build, native
bundle, and focused tests. Commit and push each verified branch, then open a PR
to `main` with scope and test outcomes. Merge after the remediation is complete
and GitHub confirms the PR is mergeable.

## Side effects

Dependency and lockfile changes may alter build-time tooling or framework
patch behavior. No application source or business logic should change. The
vendor production build has a known `/_global-error` prerender failure that was
reproduced on unchanged vendor `main`; document rather than fold that unrelated
issue into this work.

## Verification steps

1. Run `bun audit` / `npm audit` / Composer audit against the lockfiles as
   applicable, and confirm each modified graph has no remaining fixable
   advisories in scope.
2. Run repository lint, typecheck, and production or native package-script
   checks appropriate to each stack.
3. For backend dependency changes, run focused application checks in the
   existing `frankenphp` service where relevant; do not start an invented
   runtime.
4. Verify each branch's diff contains only the intended manifests/lockfiles,
   check `git diff --check`, confirm clean post-commit trees, and verify pushed
   refs and PR base branches.

## Outcome (2026-09-17)

Implementation and verification are complete. Commits are `69a4772` (vendor),
`435ddee` (backend), `305c4c3` (consumer), and `4d7a306` (app). PRs #5, #51,
#6, and #36 were confirmed mergeable with no pending reviews and merged into
their respective `main` branches on 2026-09-17. Merge commits: vendor
`bb81591`, backend `b7af417`, consumer `3f3d667`, and app `6922c24`. Audit,
build/test, and in-app Browser details are in
`REPORTS/TASK-sibling-security-advisory-remediation-implementation.md` and
`REPORTS/TASK-sibling-security-advisory-remediation-verification.md`.
