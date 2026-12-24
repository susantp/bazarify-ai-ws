# CB-03A2 Mobile Trusted PR Pilot Plan

**Date:** 2026-12-24
**Mode:** PLAN_ONLY
**Status:** Planning finalized. The owner approved an owner-only review exception for the initial Mobile bootstrap only. This is not merge authorization and does not bypass any enforced GitHub rule. The pilot branch remains local and unpushed.

## Problem statement

Pilot the CB-03A2 trusted Gitleaks PR check in the public Mobile repository with the smallest security-only change set. The pilot must prove the workflow and scanner remain trusted while the PR head is treated only as data. It must not bring the unrelated Mobile application work on the existing Gitleaks feature branch into `main`.

## Confirmed facts

- GitHub identifies the exact repository as `susantp/bazzarify-app`: public, default branch `main`, and the connected account has admin permission. The live `main` head observed through GitHub is `6922c247fb5fe16ffca71fe7207486f8faf4106e`.
- GitHub's open-PR search returned no open Mobile PRs.
- The default branch has no `.github/workflows` directory in the resolved local `origin/main` tree; GitHub's contents read also returned 404 for that directory. The trusted Gitleaks workflow therefore is not available from the default branch yet.
- The existing remote `codex/cb-03a2-gitleaks` branch is at `9f8c92acd545ebc2188aabce3d68a700fbb66aa5`. Its diff from `origin/main` spans 544 files, including application changes. It is not a safe pilot PR head and must not be merged as the pilot.
- Signed-in GitHub settings show the active `dnt push` ruleset has **0 targets** and explicitly will not be applied. It has rules requiring PRs, one approval, blocked deletion and blocked force-push, with an empty bypass list; none are effective until it targets branches. The classic Branch protection page has no rules. There are no effective required status checks.
- Signed-in Mobile Actions settings show Actions enabled and all actions/reusable workflows allowed. Full-SHA pinning is not required by repository settings. Default `GITHUB_TOKEN` permissions are read/write, and workflow PR creation/approval is enabled; the pilot must explicitly set `permissions: contents: read` and must not use secrets or write permissions. Fork workflow approval is required for first-time contributors only. The `pull_request_target` event itself has not yet been exercised, and no workflows exist on `main`.
- Signed-in Manage access shows zero collaborators: only the owner can contribute. No independent eligible reviewer is available now. The ruleset's one-approval rule is inert because it targets zero branches; do not invite anyone or treat owner self-review as an independent approval.
- Signed-in Vercel dashboards confirm both projects are linked to their named GitHub repositories and production branch tracking is `release-next`. Consumer's current Production Deployment card is Ready, created Dec 6 from `release-next` commit `a89c79dd1138d6353a82efaaa1672c4de32f73c6` ([deployment](https://vercel.com/susanta-paudels-projects/bazzarify-consumer/65bkWnC2Z4wWQPRMEZoSTzRtQxxk)). Vendor's is Ready, created Dec 18 from `release-next` commit `94bb51bf1e1f68663b873d620203815cf448cf22` ([deployment](https://vercel.com/susanta-paudels-projects/bazzarify-vendor/FnjubRsAH3ByyuvDSCDsUex5eYNy)). GitHub defaults are Consumer `release-next` and Vendor `main`, so Vendor's production target differs from its repository default. These are current dashboard observations; the earlier Vercel MCP calls returned 403. No Vercel setting was changed.
- Earlier approved CB-03A2 synthetic verification covered the Gitleaks workflow, wrapper and configs across five repositories. Recheck that evidence and the exact Mobile files before any future bootstrap; it is not hosted trusted-PR evidence.

## Assumptions and unresolved evidence

- The local `origin/main` SHA matched the GitHub `main` SHA at planning time. Recheck live `main` and open PRs immediately before creating a future pilot branch.
- Actions are enabled with all actions allowed, but trusted `pull_request_target` behavior has no hosted proof because the workflow is absent from `main`. Require an exact-commit, least-privilege test after the trusted workflow is bootstrapped.
- No branch rules currently protect Mobile `main`; configuring a target and required status check needs separate owner authorization. The current Actions repository default is write-capable, so explicit workflow-level permissions are mandatory.
- An independent review gate cannot be met with the current zero-collaborator access list. The owner approved the owner-only review exception for the initial bootstrap only. No collaborator invitation, merge, or bypass is authorized. The exception does not waive a branch rule if one is later enforced.
- Consumer and Vendor Vercel production branches and latest Ready deployments are now verified in signed-in UI. Consumer `release-next` is production-impacting, and Vendor also deploys production from `release-next` even though its GitHub default is `main`. These observations do not authorize deployment or branch promotion.

## Recommended implementation slice

After user authorization and preflight completion, create a new branch from freshly verified Mobile `origin/main`:

```text
codex/cb-03a2-mobile-pr-pilot
  base: main at the then-current verified SHA (currently 6922c247fb5fe16ffca71fe7207486f8faf4106e)
  PR target: main
```

Do not reuse `codex/cb-03a2-gitleaks`; its application diff is too broad. Keep the bootstrap PR to these four files, matching the already-tested approved Mobile implementation:

1. `.github/workflows/gitleaks.yml` — push advisory scan plus trusted `pull_request_target` job, least permissions, pinned action SHA, bounded event range, and explicit fail-closed base handling. Add a narrowly scoped first-push mapping for `codex/cb-03a2-mobile-pr-pilot` to `main`; do not add a generic base fallback.
2. `.gitleaks.toml` — byte-identical approved shared configuration template.
3. `scripts/security/gitleaks-check.sh` — pinned Gitleaks release and checksum validation, bounded scans, redacted diagnostics, no candidate-controlled config or executable use in the PR path.
4. `.pre-commit-config.yaml` — local staged-content hook entrypoint, with no automatic global hook installation.

Exclude unrelated `.gitignore` changes, broad Mobile app changes, lockfiles, deployment files, and generated artifacts. If review shows the hook needs a small tracked installation note, propose it separately rather than expanding this pilot silently.

## Trusted bootstrap and PR isolation

1. **Preflight:** freshly verify live `main` SHA and open PRs. Preserve the approved owner-only bootstrap exception in the PR record. Do not target `main` with the current ruleset unchanged: its one-approval requirement would block merges with zero collaborators. No rule is currently effective, and this plan does not authorize enabling or bypassing one. Confirm workflow-level token permissions are read-only; no secrets or write token are used. Record the reviewed baseline SHA.
2. **Bootstrap PR:** after a separate user authorization to open the PR, submit the minimal four-file change to `main`. Because `pull_request_target` reads the workflow from the base repository's default branch, this PR cannot receive a trusted Gitleaks PR check from the workflow it introduces. The owner-only manual review exception applies only to review of this bootstrap diff. It does not authorize merging and cannot override a rule. No independent review is available.
3. **Bootstrap merge gate:** merge only after a separate explicit user approval. Do not change rulesets or protections as part of this step. Once merged, verify the live `main` SHA and the workflow, wrapper and configuration at that exact SHA.
4. **Trusted-check proof PR:** only after bootstrap, create a separate disposable pilot branch from the updated `main` and a synthetic-only PR targeting `main`. The workflow must execute from the trusted base branch. Check out the PR head into a separate candidate directory as data; use the base branch's scanner script and configuration. Do not run candidate scripts, tests, package installation, build steps, or other candidate-controlled code. Do not expose secrets or write permissions.
5. **Required-check gate:** after successful trusted workflow proof and separate owner authorization, configure an appropriately scoped ruleset for `main` and require the exact unique Gitleaks job. The owner-only bootstrap exception does not cover later enforcement or merges. Resolve the review policy separately: arrange an eligible reviewer before enforcing one approval, or get explicit policy approval for an owner-only PR + status-check rule. Read back effective `main` rules and prove missing, failed, and skipped checks block merging. Keep settings work outside the code PR and under a separate authorization.

The push-triggered scan is advisory because it executes workflow content on the pushed branch. It must have `contents: read` only, no secrets, no write token, no cache or artifact publication, and no ability to satisfy the trusted PR gate. The candidate-branch workflow needs an explicit first-push mapping from `codex/cb-03a2-mobile-pr-pilot` to `main` and a bounded merge-base-to-head range. Missing/ambiguous base, incomplete shallow history, or a range over the approved cap must fail closed; never fall back to full history.

## Verification and pass/fail criteria

Before the bootstrap PR is proposed:

- Confirm exactly the four intended files differ from the verified `main` SHA; preserve unrelated local changes and do not include the existing 544-file Mobile branch diff.
- Verify the scanner version is exactly the approved version, action references are full SHAs, and the downloaded archive checksum is checked before execution.
- Confirm PR-path scanner/config/script are loaded from the trusted default branch; the candidate checkout is used only as scan input.
- Re-run approved synthetic tests in disposable repositories: clean range passes; a synthetic finding blocks; a finding added in one commit and removed later is still detected in the bounded range; candidate changes to workflow/config/wrapper cannot weaken the trusted scan; missing/invalid base, shallow history, and cap overflow fail closed; diagnostics are redacted; scanner download/checksum failure blocks.
- Verify no test uses or scans real Mobile history or credentials and no raw scanner finding appears in logs/artifacts.

For the later hosted proof PR, pass only if the trusted workflow runs on the exact base/head SHAs, the clean synthetic case passes, finding/tampering cases fail safely, the logs remain sanitized, the check has one stable unique name, and no candidate-controlled code executes. A missing, skipped, untrusted, out-of-range, unredacted, or unexpectedly privileged job is a failure and stops rollout. A green push job alone is not proof.

## Rollback and release impact

The pilot changes GitHub verification only; no EAS build, Play upload, Vercel deployment, application runtime, credentials, or user data should be touched. Consumer and Vendor production branch tracking is verified as `release-next`; the Vendor default-branch mismatch means a `main` PR is not itself a production release, while changes promoted/pushed to either web project's `release-next` can trigger production deployments. Mobile is the selected pilot and no Vercel setting or deployment is in scope. If the bootstrap causes a regression, revert through the approved repository review path and verify the restored live workflow SHA. Do not force-push, add bypass actors, disable deployment protections, or alter Vercel settings.

Vercel's documented behavior is that commits to a project's configured production branch create production deployments. Therefore the Consumer branch must be read from the signed-in Consumer project settings before any Consumer rollout; GitHub's default branch is not sufficient evidence. See [Vercel Git deployments](https://vercel.com/docs/git) and [Vercel Git configuration](https://vercel.com/docs/project-configuration/git-configuration).

## Dependencies and next approval

- Parent: [CB-03A2 trusted PR workflow rollout plan](https://github.com/susantp/bazarify-ai-ws/blob/codex/cb-03a2-gitleaks/REPORTS/TASK-closed-beta-cb-03a2-trusted-pr-workflow-plan.md).
- GitHub's `pull_request_target` behavior and untrusted-code warning: [secure use guidance](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target).
- Public repositories on GitHub Free are eligible for protected branch rules; the actual Mobile rule state still needs readback: [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- The owner-only review exception is approved for the initial bootstrap diff review only. Before opening a PR, the user must separately authorize PR creation. Before merging, obtain a separate explicit merge authorization and ensure no enforced rule is bypassed. Any invitation, ruleset targeting, approval-count change, or required-check setting change requires separate authorization. No scan, merge, invitation, or settings change is authorized by this plan.

## Affected modules

Brain planning only. Future pilot scope is the Mobile GitHub workflow and scanner files listed above. No application implementation is in scope.

## Side effects

None performed. A later merge would add a GitHub workflow and local pre-commit configuration. GitHub Actions runs will consume hosted runner time; Vercel/Play production effects are explicitly excluded.

## Verification steps

This document was checked against Mobile repository metadata, open-PR search, signed-in GitHub ruleset/branch/Actions/access pages, the configured `origin/main` tree, and signed-in Vercel production environment and overview pages for Consumer and Vendor. No tests or scans were run for this documentation-only plan.
