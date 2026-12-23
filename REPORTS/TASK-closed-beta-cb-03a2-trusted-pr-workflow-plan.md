# CB-03A2 trusted PR workflow rollout — plan

**Date:** 2026-12-22
**Mode:** PLAN_ONLY
**Status:** Local planning only; no workflow/default-branch or GitHub/Vercel settings changed.

## Problem statement

The five bounded Gitleaks push checks passed on their feature branches, but the workflows that run on `pull_request_target` are loaded from each repository's default branch. The current local feature workflow is not a trusted PR gate until it is installed on that default branch and its check is required where the hosting plan supports enforcement. This plan sequences that bootstrap without executing PR-controlled content or treating a green advisory push check as merge protection.

## Confirmed facts

- Actual GitHub defaults from read-only repository metadata: Brain `main` (private), Backend `main` (private), Consumer `release-next` (public), Vendor `main` (public), Mobile `main` (public). The trusted Gitleaks workflow is absent from each actual default ref, including Consumer `release-next`.
- Local feature heads are pushed and the bounded Gitleaks push jobs passed. Exact SHAs, merge bases and hosted run links are in the [implementation report](TASK-closed-beta-cb-03a2-gitleaks-implementation.md) and [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md).
- GitHub search found no open PR from the Gitleaks feature branch. Other open PRs at review time: Backend [#49](https://github.com/susantp/ecommerce/pull/49), Dependabot `actions/checkout` update targeting `main`; Consumer [#7](https://github.com/susantp/bazzarify-consumer/pull/7), draft CI maintenance targeting `release-next`. No open PRs were returned for Brain, Vendor or Mobile.
- Current approved policy allows direct Brain `main` pushes during beta. Application release and production branches remain PR-only under the Brain promotion runbook. Those policy targets are not proof of configured enforcement.
- GitHub Free supports protected branches for public repositories. Private repository branch protection requires a paid GitHub plan. Therefore Brain and Backend cannot currently be represented as enforceable required-check gates under the reported Free plan; public Consumer, Vendor and Mobile are eligible, subject to actual rules/settings and permissions checks.
- Read-only Vercel project lookup for Consumer returned 403 for the connected team scope. The actual Vercel Production branch and deployment effect of updating Consumer `release-next` are unverified. Treat `release-next` as potentially production-impacting until the owner verifies project Git settings.

## Assumptions and open evidence

- The five existing workflow files remain the reviewed source for the planned bootstrap; reconcile commits and inspect the exact default-branch diffs again before any implementation or merge.
- Vercel's configured Production branch may be `release-next`, but GitHub's default branch alone does not prove that. The owner must authorize Vercel team access or provide read-only confirmation of the linked Consumer project, repository and Production branch.
- GitHub Actions policy must permit `pull_request_target` for each public repository. That policy and current rulesets/branch protections were not inspected or changed.
- The existing open PRs may have advanced since the read-only search. Recheck before rollout.

## Security and platform constraints

GitHub states that `pull_request_target` uses the base repository's default-branch workflow and warns against checking out and executing untrusted PR code with its elevated token/secrets. The current design must keep the trusted scanner/config/workflow in the default-branch checkout, check out PR head and base only as data, use explicit refs, set `contents: read`, avoid secrets and write permissions, and leave checkout credentials unpersisted. Disable submodules/LFS and do not use candidate-controlled scripts, config, caches, artifacts or build steps.

Use a stable, unique required job name. A successful run is only a status check; it enforces merge policy only when branch protection/rulesets require that exact check. GitHub Free's private-repository limitation leaves Brain/Backend without that enforcement. Brain's approved direct-main policy remains direct and advisory; do not imply a protected required check there. For Backend, owner must either accept the private-repo enforcement gap, authorize a plan change, or select another control before claiming release blocking.

## Phased rollout proposal

### 0. Preflight and owner gates

**Owners:** user/platform owner and repository maintainers.

1. Recheck all configured roots, remote SHAs/defaults, feature/story/release refs, PRs and current workflow diffs.
2. Obtain read-only confirmation of the Vercel Consumer project/repository link and Production branch. Explicitly decide whether a Consumer `release-next` merge may trigger a production deployment and how to approve/monitor that deployment. Do not use a preview as proof of production routing.
3. Inspect GitHub Actions event policies and existing protections/rulesets for all five. Confirm visibility, Actions availability and status-check permissions. Do not change settings in this phase.
4. Decide the acceptable enforcement outcome for private Backend on Free, and reaffirm Brain direct-main policy. Record any unprotected surfaces as advisory.
5. Review Backend #49 and Consumer #7 and any newly found open PRs. Identify which need a trusted Gitleaks run before merge.

**Gate:** no trusted-workflow bootstrap until the user approves the Consumer deployment impact and the private Backend enforcement exception/alternative.

### 1. Bootstrap trusted workflow on default branches

**Order:** Brain `main`; Vendor `main`; Mobile `main`; Backend `main`; Consumer `release-next` last after its Vercel decision. Repository-owner approval is required for each destination; no promotion is implied by this order.

- Prepare a small reviewed workflow-only change from the existing exact feature branch into each actual default branch using the repository's approved branch process. For Consumer, use `release-next` as the PR target/default only after confirming the deployment effect.
- This first bootstrap cannot be protected by the Gitleaks PR workflow because that workflow is not yet on the default branch. Before merge, require manual review of the exact workflow/wrapper/config diff, local syntax/parity checks and disposable synthetic clean/finding tests. The feature push check remains advisory and is not a substitute for this bootstrap review.
- Preserve least privilege (`contents: read`; no secrets, write permissions or `id-token`), full-SHA action pins, pinned Gitleaks/checksum verification, explicit bounded refs, redacted output, fail-closed behavior and no candidate execution. The workflow checkout must not persist credentials. Do not add comments/artifacts containing scanner output.
- After the bootstrap commit lands, verify the exact default-branch SHA and workflow file there. Do not claim the gate active based only on the feature copy.

**Special case:** Brain direct `main` is allowed by approved policy. If the owner chooses a direct bootstrap commit, record that it has no trusted PR gate at the moment it is introduced and use the same independent review/synthetic checks. This is not approval to push now.

### 2. Verify trusted PR behavior without executing candidate code

**Owners:** CI maintainers and repo owners.

- Open a controlled synthetic PR after bootstrap, or use a separately authorized test PR, targeting each supported destination (`main` and/or `release-next` as applicable). Verify the workflow is sourced from the base default ref and the job selects the exact base and head SHAs.
- Exercise clean content, an intermediate synthetic marker added then removed, missing/shallow base, over-limit range, scanner/config/version failure and output redaction. Require a generic failing status with no marker in logs. Confirm cap 1,000, no deepen/unbounded fallback, submodules/LFS disabled, candidate files not run and no cached candidate state reused.
- Confirm trigger coverage for `opened`, `synchronize`, `reopened`, and `ready_for_review`; verify branch filters include intended target branches. Check that skipped conditions do not leave a required check indefinitely pending.
- For existing PRs #49 and #7, record whether a trusted run occurred after bootstrap. If not, agree an owner-approved way to create a new PR event or one-time verification; don't merge them based on an earlier push run. Do not silently change their heads or bases.

### 3. Enforce only where authorized and technically available

**Owners:** repository admins and user/platform owner.

- For public Consumer, Vendor and Mobile, after successful trusted PR tests and separate owner authorization, configure and read back rules requiring the exact unique Gitleaks job on the agreed release/production branches, with no bypass except explicitly approved administrators. Reconcile any GitHub ruleset overlap.
- For private Brain/Backend on Free, do not configure or describe required-check enforcement as available. Preserve Brain's direct-main policy. For Backend, keep the scan advisory until the owner separately chooses a supported enforcement path; no plan upgrade or visibility change is assumed.
- Test a protected PR with clean and synthetic-finding results; verify a failing/missing/skipped job blocks merge and direct pushes are rejected where required. A green push check alone is not this proof.

## Verification and rollback

Before each default-branch bootstrap, save the current live SHA and review its delta. After an approved merge/direct Brain update, verify the new live SHA, workflow file, action SHAs, branch base and run result. For each protected repo, verify effective rule readback and a controlled denial/pass scenario. Check Vercel deployment status separately for Consumer; do not conflate GitHub push success with deployment success.

If a trusted run is absent, skipped, uses an unexpected base/head, emits sensitive data, executes candidate-controlled content, or exceeds the range cap, stop the rollout and do not promote dependent branches. If a bootstrap breaks CI, use the repository's normal owner-approved revert PR (or approved Brain direct-main correction), then verify the restored workflow/ref. Never force-push, remove protections, add a bypass or fall back to a full-history scan.

## Dependencies, decisions and acceptance

- **P0:** owner confirms Consumer Vercel project/repository/Production branch and deployment handling; owner decides Backend private enforcement path/exception; owner authorizes each bootstrap destination.
- **P1:** bootstrap trusted workflow on actual default refs; synthetic tests and exact SHA/trigger verification pass.
- **P2:** separately authorized public-repo required checks verified effective; existing PRs receive trusted evidence before merge.

Accepted only when each relevant PR run identifies trusted default-branch workflow SHA, exact target base SHA, exact PR head SHA, bounded merge-base range (≤1,000), actual scanner version, successful redaction tests, no candidate execution and generic failure on synthetic findings. Enforcement is accepted only after ruleset/branch protection is read back and verified. Do not mark private Brain/Backend as enforced under GitHub Free; keep Brain direct-main behavior explicit.

## Official guidance

- [GitHub: Securely using `pull_request_target`](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target)
- [GitHub: Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- [GitHub: Workflow syntax, permissions and branch filters](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [GitHub: Protected branch availability and required checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Vercel: Git deployments and production branch tracking](https://vercel.com/docs/git)
- [Vercel: Project settings](https://vercel.com/docs/project-configuration/project-settings)
