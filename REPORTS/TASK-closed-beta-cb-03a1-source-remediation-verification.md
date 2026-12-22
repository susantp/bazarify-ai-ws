# CB-03A1 shared-auth source remediation — verification

## Problem statement

Verify the narrowly scoped Backend and Consumer source remediation against its acceptance checks and distinguish introduced regressions from environment/version failures.

## Confirmed facts

- Both application branches are pushed to their same-named origin branches and live refs match local HEAD:
  - Backend `codex/cb-03a1-remove-shared-auth-default` — `5f085e6dde35a5bb0e02b21d8719c3d13a4a5235`.
  - Consumer `codex/cb-03a1-remove-shared-auth-default` — `add4e05ea9268de4bcfab48b0686b84bd747d6f1`.
- Backend `RegisterConsumerRoleTest` passes on the baseline and current branch under available PHP 8.5.14: 5 assertions each. The route-middleware regression test passes on both: 13 assertions each.
- Under PHP 8.6.1, the same registration test fails on baseline and current with the same `spl_object_hash()` deprecation behavior. The failure is not introduced by CB-03A1.
- Exact PHP 8.5.13 was unavailable; PHP 8.5.14 is the nearest installed version and is the version used for the equivalent isolated comparison.
- Backend `AuthenticationTest.php` reports three pre-existing skipped cases on both baseline and current. They remain unverified by this slice.
- Consumer focused auth checks pass: 7 tests, 0 failures, including guest credential login, registration, OAuth redirect/callback header behavior and protected per-user token forwarding. Targeted formatting and lint checks pass.
- Both sibling diffs passed `git diff --check`; temporary isolated baseline worktree was removed.

## Assumptions

Baseline and current tests used equivalent isolated SQLite in-memory settings and the same available PHP 8.5.14 runtime. The tests do not substitute for exact PHP 8.5.13 execution or hosted/deployed verification.

## Root cause analysis

The reported Backend failure is reproducible on the pre-change baseline under PHP 8.6.1 and does not reproduce under PHP 8.5.14. This identifies an environment/framework deprecation incompatibility rather than a CB-03A1 regression. No unrelated compatibility fix was made.

## Affected modules

Backend AuthManagement guest/protected route behavior and consumer auth request headers; no Backend API contract was changed.

## Solution strategy

Compare the focused registration and route tests on baseline/current with equivalent isolated settings; exercise Consumer guest and protected flows with synthetic tests; run targeted lint/format and whitespace checks; verify remote refs after push.

## Side effects

No known behavior change is expected beyond removing the shared authorization defaults. Any caller that accidentally depended on the shared default may now need legitimate per-user authentication.

## Remaining gates

- PHP 8.5.13 remains untested. Repeat the focused comparison when that exact runtime is available.
- Investigate the PHP 8.6.1 framework/deprecation compatibility separately; do not attribute it to this slice.
- The three skipped Backend authentication cases remain open test coverage.
- Possible credential exposure remains an open user/platform-owner incident. No validity test, rotation, revocation, history rewrite, deployment or production check occurred.
- The remote commits prove feature-branch delivery only; release promotion and deployment remain separate.

## Verification steps

Checks performed: Backend `RegisterConsumerRoleTest` and route-middleware test on baseline/current under PHP 8.5.14; the same registration test on baseline/current under PHP 8.6.1; Backend authentication suite skip count; Consumer focused auth tests; targeted formatting/lint; `git diff --check`; local branch/status inspection; and live `ls-remote` SHA equality for both application branches.
