# CB-03A2 Gitleaks rollout — implementation

**Date:** 2026-12-22
**Mode:** APPLY
**Scope:** Local synthetic-only implementation across Brain, Backend, Consumer, Vendor and Mobile.

## Hardening follow-up (2026-12-22)

The first-push path now uses an explicit base mapping for the current branch only: Brain `codex/cb-03a2-gitleaks` → `main`; Backend, Consumer, Vendor and Mobile same-named feature branch → `release-next`. A job-level environment value makes the mapping available to both the conditional checkout and scanner steps. An additional shallow checkout supplies that base without persisted checkout credentials. The wrapper computes merge-base against the pushed head and scans only that bounded range. Any other new branch has no mapping and fails closed until its actual story/release base is explicitly configured; it does not infer a base from a naming convention or default branch.

The five existing local implementation worktrees now use bounded commit-range checks. Push mode validates the event before/head SHAs and scans that range, including merge diffs. PR mode computes the merge base from bounded local refs and scans merge-base to head. All refs are exact 40-character SHAs, the head is verified, and the range is capped at 1,000 commits. New-branch zero bases, missing refs, non-ancestor bases, unresolved merge bases, shallow boundaries and over-limit ranges fail closed; there is no unbounded fetch/deepen fallback.

The PR workflow uses pull_request_target. GitHub loads this workflow from the repository default branch. It checks out default-branch scanner/config separately from target-base history and PR head data, uses contents:read with checkout credentials not persisted, disables submodules/LFS, and executes only the trusted scanner. The candidate worktree is never used as a script/config source. Verified defaults are Brain main, Backend main, Consumer release-next, Vendor main and Mobile main; the workflow is absent from all five actual default refs, including Consumer release-next. The local PR workflow is not active until delivered to those refs. No hosted event was run.

The push workflow scans the bounded range with the candidate branch copy. It requests read-only contents permission and does not persist checkout credentials, but its YAML and scanner wrapper can be altered on that same branch. Treat it as a post-push advisory check; it is not a trusted required gate. The exact residual GitHub Free limits and owner gates are in the [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md).

## Controlled first-push delivery (2026-12-22)

The five same-named feature refs were pushed normally after base/range preflight. Live origin SHAs match the local tips. The first push used the explicit mapped base, and every hosted Gitleaks job completed successfully with both base checkout and bounded scan steps successful:

| Repo | Live feature SHA | Mapped base / merge base | Commits scanned | Hosted run |
|---|---|---|---:|---|
| Brain | `ce6df8806d385af78e58a42018b63ea4e50ce726` | `main` / `5bd16d30a248b94ee45c1381cc89ea7f6d35e2b4` | 4 | [run 1](https://github.com/susantp/bazarify-ai-ws/actions/runs/51313009358) |
| Backend | `009d06678bc51caf704603c88cc0c61757131d7e` | `release-next` / `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | 3 | [run 1](https://github.com/susantp/ecommerce/actions/runs/51313319422) |
| Consumer | `e6beb47e93e3c9e6ef4d1089d0a097e1fd34e8da` | `release-next` / `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | 3 | [run 1](https://github.com/susantp/bazzarify-consumer/actions/runs/51313436016) |
| Vendor | `2407668df0a8b824d83a5dd8f758d8da76434b77` | `release-next` / `94bb51bf1e1f68663b873d620203815cf448cf22` | 3 | [run 1](https://github.com/susantp/bazzarify-vendor/actions/runs/51313576819) |
| Mobile | `9f8c92acd545ebc2188aabce3d68a700fbb66aa5` | `release-next` / `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | 3 | [run 1](https://github.com/susantp/bazzarify-app/actions/runs/51313665427) |

The scan intervals are each merge-base-to-feature-head, never full history. These push checks remain branch-authored and advisory; success does not establish required-check or protected-branch enforcement. No PR or merge was created.

## Problem statement

Implement the approved pinned Gitleaks gate without scanning repository content/history, publishing scanner output, or changing live repository hooks and settings.

## Confirmed facts

- All five configured roots resolved through Brain. Clean isolated worktrees were created on local branch codex/cb-03a2-gitleaks from Brain main 5bd16d30a248b94ee45c1381cc89ea7f6d35e2b4, Backend release-next 925ef5f6bd77cb9c8f2ebb1600f85c49db658dad, Consumer release-next a89c79dd1138d6353a82efaaa1672c4de32f73c6, Vendor release-next 94bb51bf1e1f68663b873d620203815cf448cf22, and Mobile release-next 1abd4d51fdf94255d12ee3f493c40076dd19d2ba.
- The selected scanner is Gitleaks 8.30.1. Its official release page identified it as the latest stable release at verification time: https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1.
- Brain contains a canonical policy, TOML config template and empty sanitized exception register. Each of the five worktrees has an identical root config, pre-commit configuration, wrapper and GitHub Actions workflow. Runtime checks are self-contained within each repository.
- The wrapper pins release checksums for macOS ARM64/x64 and Linux ARM64/x64, verifies the installed binary version, suppresses scanner output and creates no raw report. It disables both inline allow comments and repository-local Gitleaks ignore files.
- Each workflow pins actions/checkout to full SHA 3d3c42e5aac5ba805825da76410c181273ba90b1 and requests read-only contents permission. Push mode scans a bounded event commit range using the branch copy and is advisory. PR mode is `pull_request_target`; it invokes the default-branch scanner/config against separately checked-out candidate data. Both ranges cap at 1,000 commits and fail closed when required ancestry is unavailable. The wrapper uses `--log-opts=-m` so merge commits are included. The trusted PR workflow is not active until present on each default branch.
- Existing configured source checkouts are clean. Each of the five implementation branches has three local commits, is clean, and remains unpushed. No actual repository, Git history, credential or production service was scanned or changed.

## Assumptions

The selected Gitleaks release and official checksums remain acceptable for the local review. GitHub branch protection and required-check configuration are separate, unauthorized actions and are not assumed to exist.

## Root cause analysis

No consistent repository-local scanner config, staged hook integration and Actions workflow was established across the five repositories. A local hook alone is bypassable and is not installed automatically.

## Affected modules

The five repository root configs, pre-commit definitions, scripts/security/gitleaks-check.sh wrappers, Brain policy/template/register, and .github/workflows/gitleaks.yml files.

## Solution strategy

Use one byte-identical default-rule config and wrapper across all repositories. The wrapper verifies the exact scanner version and platform archive digest, scans staged content for the local hook or checked-out files in CI, and emits only a generic status with a random opaque scan ID. The CI checkout uses a full Action SHA and minimal permissions.

## Side effects

- Contributors must install the local hook with pre-commit install. Existing hooks are left alone; installation must stop if an existing pre-commit hook would need overwriting.
- Gitleaks 8.30.1 is manually pinned. No auto-upgrade process or GitHub branch protection is configured here.
- The workflow is a file-level scan of a shallow checked-out tree, not a full-history scan.

## Verification steps

Actual installed pre-commit hook tests, cross-repository parity, redaction, failure, checksum and architecture evidence are in the [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md). See the [approved plan](TASK-closed-beta-cb-03a2-gitleaks-plan.md) for gates that remain separate.

## Trusted-range fetch correction — 2026-12-24

The Mobile PR #39 trusted scan failure was reproduced against its recorded base/head in a separate trusted/base/candidate checkout layout. All five implementation branches had the same wrapper bytes and the same defect: PR mode passed unsupported `--no-local` to `git fetch`. The range fetch failed before Gitleaks started. The option is removed. The wrapper now emits fixed categories for invalid arguments/repository/ranges, failed fetches and range caps, install/download, checksum, version, config, findings, scanner execution, scan-ID generation and cleanup. Scanner findings use a dedicated exit code; all raw scanner output remains suppressed.

The identical correction is committed locally in each implementation branch: Brain `02f9a91b4d95b49bc48b964d40c3335a056a76aa`, Backend `e262c911aea0a0aad5face891a9059d6bc736e39`, Consumer `195461909bac184e19a938ad98043e29b366694d`, Vendor `61f8c91faa0df3e39ca23367a2818b41e48244f2`, and Mobile `fc25b945bd395684665e4b3e80de68764406f873`. The separate Mobile diagnostic branch is `deebbc84961ac7e2411cbb173562a5fca378ef06`. These are local commits only; no branch was pushed and no hosted workflow was run. Detailed evidence and limits are in the verification report.

## Default-branch bootstrap follow-up — 2026-12-28

The earlier statement that all defaults lack the Gitleaks workflow is superseded. Brain PR #1 is merged at `0b2faa0133d036e6de02889459021f8e6cf54bd9`; Mobile `main` is at `956ca2c8abc12629bfbcbbdb2c9bc1dc0e28b6e4`. Both now contain trusted PR workflows. Backend `main` (`b7af417434ab9f0bcfe57e49d60e38b3f444351e`), Consumer `release-next` (`a89c79dd1138d6353a82efaaa1672c4de32f73c6`) and Vendor `main` (`bb81591c509f8098b1c518efcd3d8babf760e9b8`) do not. The exact current names, feature refs, hosted evidence and Brain naming collision are recorded in the [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md#current-default-and-feature-branch-check-name-audit--2026-12-28). This audit made no workflow or sibling changes.
