# Repository secret scanning policy

## Authority and rollout status

This is the canonical Bazarify policy for Brain, Backend, Consumer, Vendor and
Mobile. Each repository contains an independent root `.gitleaks.toml`, scanner
wrapper, pre-commit configuration and GitHub Actions workflow. A scan must not
depend on a sibling repository. The canonical configuration template is
[`templates/gitleaks.toml`](templates/gitleaks.toml); repository copies must be
byte-identical. This local implementation is not yet merged, hosted, or
enforced by GitHub branch protection.

## Pinned scanner

The selected release is Gitleaks `8.30.1`, the latest stable release verified
for this implementation. Local and CI use the same wrapper, version and
platform checksum table. The wrapper downloads only that release, checks the
archive SHA-256 against the pinned value, and refuses an unexpected binary
version. It never updates itself. Review the pin monthly and expedite security
updates. Any update requires user/platform-owner approval, checksum and Action
SHA review, synthetic regression tests, an upgrade record and rollback steps.

The release source is the [official Gitleaks v8.30.1 release](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1).
The workflow pins `actions/checkout` to the full commit SHA for v7.0.1. No
third-party scanner Action is used.

## Local and hosted checks

Install the repository's local hook with `pre-commit install`. The hook scans
staged content. It is optional, can be bypassed and is not installed by these
files alone.

Push checks use the event's before/head commits and PR checks scan the merge
base-to-head range, including intermediate commits and merge diffs. Both use a
maximum range of 1,000 commits with a 1,000-commit shallow fetch. The original
Brain CB-03A2 feature branch maps to Brain `main`; the current Brain delivery
review branch `codex/cb-03a2-gitleaks-delivery-review` also maps explicitly to
`main`. App CB-03A2 feature branches map to `release-next`. A new branch without
a verified explicit base mapping fails closed;
story-based feature branches must name their actual story base. Missing refs,
non-ancestor push base, unresolved merge base, shallow boundary or range over
the cap also fails closed. Never deepen without a bound or fall back to full
history. Current tree state alone is insufficient because an intermediate
secret may later have been removed.

The trusted PR scanner and config come from the repository default branch.
The PR candidate is checked out as data with read-only contents permission,
credentials not persisted, submodules and LFS disabled, and no candidate code
executed. GitHub loads `pull_request_target` workflows from the default
branch. Therefore these workflows in local `release-next` worktrees do not
run for PRs until the same trusted workflow exists on each repository's
default branch. The push workflow is read-only as written, but its definition
and script come from the pushed branch and can be changed by that branch; it
is an advisory post-push signal, not a trusted required gate. The current
push workflow executes only the scanner wrapper, not application scripts, but
branch-authored workflow changes can still alter its behavior or permissions.

The workflow suppresses scanner output and creates no raw report, artifact or
detailed PR comment. Missing tools, checksum/version mismatches, scan errors
and findings fail closed. Config copies, wrapper scripts and workflows remain
modifiable by repository changes unless protected independently.

If `pre-commit install` finds an existing hook, stop and preserve it; do not
use `--overwrite`. The repositories currently retain any existing hooks and
the Gitleaks hook is installed only by the contributor. The CI check does not
depend on the local hook.

Branch policy is approved but not technically enforced by these files alone.
Feature pushes may complete before a failing post-push check. Story delivery
requires a green check only where an independently trusted required check is
actually enforced. Application `release-next` and production are PR-only with
required checks after separately approved and verified branch protections.
Brain `main` may still receive direct pushes during beta. GitHub documents
protected branches/rulesets on Free for public repositories; private
repositories require Pro, Team or Enterprise. Repository visibility was not
verified in this implementation pass. If these repositories are private on
Free, required checks and protected-branch enforcement are unavailable. See
the [GitHub protected-branch plan limits](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
GitHub also documents `pull_request_target` as loading the default-branch
workflow and warns against executing candidate code with secrets or a
privileged token. See [secure use of `pull_request_target`](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target).
GitHub's documented default event policy blocks `pull_request_target` in
public repositories unless the repository's Actions policy permits it. No
setting change or hosted run is authorized here.

## Findings and exceptions

Any finding blocks the check and must be handled by the user/platform owner as
a possible credential incident. Do not copy values into terminal captures,
CI logs, artifacts, PR comments, Brain, or chat. No repository/history scan or
credential action is authorized by adding this tooling.

The user is the sole exception approver during beta. Agents cannot create,
approve, broaden or renew exclusions. The centralized sanitized register is
[`security-scanning-exceptions.md`](security-scanning-exceptions.md). It may
contain only random opaque IDs, repository/ref/rule scope, allowed safe
category, rationale, owner approval reference, creation date, expiry, next
quarterly review and status. An absent, expired or overdue approval is
invalid. Do not add entries based on this synthetic-only implementation.

## Verification boundary

Validate scanner behavior only against isolated synthetic fixtures. A clean
fixture must pass; a known synthetic canary must block without appearing in
captured output. Also verify version mismatch, scanner/config errors, wrapper
parity and hook invocation. Full-history scans, real repository scans,
credential validation, revocation, rotation, history rewriting and GitHub
protection changes require their own authorization and gates.
