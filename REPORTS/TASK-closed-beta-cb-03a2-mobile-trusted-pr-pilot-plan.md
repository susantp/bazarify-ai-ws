# CB-03A2 Mobile Trusted PR Pilot Plan

**Date:** 2026-12-24
**Mode:** PLAN_ONLY with authorized bootstrap outcome recorded
**Status:** Bootstrap PR #37 is merged at live `main` `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. An Active Actions policy now permits only `push` and `pull_request_target` for `.github/workflows/gitleaks.yml`. Advisory run #10 passed; trusted PR run #11 was attributed to PR #39's exact head but its scan step failed with an opaque wrapper error. A clean trusted pass is not established; required-check enforcement remains separately gated. PR #39 was closed without merging and its temporary remote ref was deleted.

## Problem statement

Pilot the CB-03A2 trusted Gitleaks PR check in the public Mobile repository with the smallest security-only change set. The pilot must prove the workflow and scanner remain trusted while the PR head is treated only as data. It must not bring the unrelated Mobile application work on the existing Gitleaks feature branch into `main`.

## Confirmed facts at preflight (before PR #37 was merged)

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
- GitHub's public-repository policy initially blocked `pull_request_target`; the exact workflow-scoped Actions policy is now Active. The first trusted run after that policy reached the scan step but failed opaquely. A clean trusted pass and trustworthy diagnosis remain outstanding.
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
- The owner-only review exception applies only to review of the initial bootstrap diff. PR #37 creation and merge have since been separately authorized and completed without bypassing an enforced rule. The next trusted synthetic PR requires separate authorization. Any invitation, ruleset targeting, approval-count change, or required-check setting change also requires separate authorization; none was performed here.

## Execution and verification outcome — 2026-12-24

- PR #37 merged with expected head `72d661e51b5880558a812e56dfc2d438f7b0e0b5`; result is live `main` `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. The merge contains exactly the four files listed in the implementation slice. The remote feature branch was not deleted.
- `actionlint` v1.7.12 passed after the official asset matched both GitHub release API digest and upstream checksum manifest. The workflow uses a dynamic job name: **Gitleaks Advisory Push** for `push`, **Gitleaks Trusted PR** for `pull_request_target`. One unconditional job avoids a skipped job emitting the trusted name on push. Hosted push run #3 confirmed the advisory check name.
- Actual Gitleaks 8.30.1 synthetic-only tests passed: clean first push mapped to `main`; an added-then-removed synthetic finding was detected and redacted; missing/malformed bases and a 1,001-commit range failed closed; and a candidate config disabling defaults could not suppress the trusted scan while a candidate canary was not executed.
- Correction: the earlier AWS-shaped synthetic text was not detected by the default config, so the first marker assertion was inconclusive. The final test used a random, non-valid token-shaped marker and confirmed detection/redaction. No synthetic values are retained here.
- Hosted advisory run [#3](https://github.com/susantp/bazzarify-app/actions/runs/51519050435) passed for `264436b3fa7dbca1554979b2ad0e90b0e84ded11` → `72d661e51b5880558a812e56dfc2d438f7b0e0b5` (one commit). Post-merge run [#4](https://github.com/susantp/bazzarify-app/actions/runs/51520702554) passed for prior `main` `6922c247fb5fe16ffca71fe7207486f8faf4106e` → merge `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9` (three commits). The first-push advisory run also passed at the initial pilot commit.
- The bootstrap PR had no trusted PR run because `main` did not contain the workflow when that PR was opened. A synthetic PR against the now-bootstrapped `main` remains necessary to prove the trusted path. No full-history scan ran; historic exposure is unknown. Required-check settings, rulesets, invitations and other repository settings were not changed. New first pushes without an explicit trusted base mapping fail closed.
- Temporary fixtures and the isolated actionlint binary were removed. No application runtime, EAS, Play, deployment, credential or user-data action occurred.

## Trusted PR verification attempt — blocked before job startup (2026-12-24)

- Reverified the configured Mobile repository and live `main` at `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. Created a disposable synthetic-only head `codex/cb-03a2-pr-proof-32a2e95e-check1` from that base and opened draft [PR #38](https://github.com/susantp/bazzarify-app/pull/38). Its single commit `33bf7b14bd245317f8db1210e97ed89c2e603b68` changed only a candidate Gitleaks config, a harmless candidate canary script, and a synthetic fixture. The candidate config attempted to disable default rules; it contained no credential and was never executed by the trusted path.
- The advisory push run [#7](https://github.com/susantp/bazzarify-app/actions/runs/51536649772) passed on the synthetic head. This is push-path evidence only.
- The `pull_request_target` run [#8](https://github.com/susantp/bazzarify-app/actions/runs/51536712634) concluded `startup_failure` before creating any job. The signed-in Actions UI gave the concrete reason: GitHub restricts `pull_request_target` on public repositories by default unless an Actions policy allows the event. The run had no job records; this is a repository-level policy blocker, not a Gitleaks detection result or runner-step failure.
- The clean trusted check therefore did not pass, and candidate tamper resistance, marker detection, trusted redaction, and non-execution of candidate code remain unverified in hosted PR context. No trusted job ran, so do not infer any of these results from the successful advisory run. No workflow retry or Actions policy change was made.
- PR #38 was closed without merging. GitHub deleted its remote synthetic branch, and the isolated local worktree and local branch were removed. `main` and its workflow/settings were untouched.
- **Next gate at that time:** owner review of a narrowly scoped Actions policy. This was later authorized and saved; see the verification section below. Do not infer trusted-check success from the earlier advisory push run.

## Trusted PR verification after scoped policy (2026-12-24)

### Effective Actions policy

Before saving, the signed-in repository Actions Policies page showed no existing policies. The user explicitly authorized a repository policy only for this workflow and these events. GitHub's saved policy was read back in its editor as Active:

- Name: `Allow Gitleaks workflow push and trusted PR events`.
- Included workflow path: `.github/workflows/gitleaks.yml` only.
- Allowed events: `push` and `pull_request_target` only.
- Actor restriction: off. Lockfile requirement: off.
- No repository-wide allowance, branch ruleset/protection, required-check configuration, or other setting was changed.

The `pull_request_target` caution was reviewed. The workflow at `main` sets `permissions: contents: read`, checks out the trusted scanner/configuration from the default branch, checks candidate content into a separate directory as data, and runs no candidate scripts, builds, dependency installs, or tests. Checkout credentials are not persisted. These controls were confirmed from live `main` before testing.

### Disposable attempt and result

- Live Mobile `main` was fetched and verified at `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. No open PR existed. A unique temporary branch was created at that base through GitHub's ref API, then received one harmless clean fixture commit. Branch creation first made the subsequent push range bounded from the known `main` ref rather than an all-zero first-push event.
- Draft [PR #39](https://github.com/susantp/bazzarify-app/pull/39) targeted `main` with base SHA `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9` and head SHA `71919908f45d0c3b7c410d0d771ad22cbdb9b9fa`. It changed one synthetic text fixture only.
- The advisory push run [#10](https://github.com/susantp/bazzarify-app/actions/runs/51547868571) passed on the one-commit push range `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9..71919908f45d0c3b7c410d0d771ad22cbdb9b9fa`.
- GitHub separately created **Gitleaks Trusted PR** run [#11](https://github.com/susantp/bazzarify-app/actions/runs/51547943594) and attributed it to PR #39 and the same exact head SHA. Setup and all three trusted/base/candidate checkouts passed. The trusted scan step then returned failure with only the wrapper's generic `Gitleaks check blocked` message and an opaque scan reference. The wrapper suppresses Gitleaks stdout and stderr. Since that same message covers scanner findings as well as checksum/download/runtime and other guarded failures, the available hosted evidence cannot distinguish a detected finding from an infrastructure/runtime error.
- The clean trusted case therefore **did not pass**. No synthetic detection, redaction or candidate-config tampering test was run. These are pending, not passed. The successful advisory push check is not trusted-PR evidence.
- PR #39 was closed without merging. The temporary remote branch was deleted, and the temporary worktree/local branch were removed. A fresh remote check confirmed `main` remained `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9` and the temporary branch ref was absent. No application code, default branch, deployment, credential, user data, or required-check setting changed.

### Blocker and next gate

An authorized repository maintainer must privately diagnose the scan reference from run #11, or revise the wrapper to safely distinguish scanner findings from infrastructure failures without emitting secret material, then obtain a clean trusted PR pass. Only after that clean pass should the harmless synthetic detection/redaction and candidate-config-isolation cases run. Do not report this trusted check as operational yet. Leave the Active workflow-scoped Actions policy in place as authorized; branch protection and required-check enforcement remain separately gated.

## Affected modules

The four Mobile GitHub workflow/security files listed in the implementation slice were merged. No application code changed.

## Side effects

The merge adds bounded Gitleaks push and trusted PR workflow paths plus the local staged-content hook configuration. The pilot changed only the scoped Mobile Actions workflow-execution policy, opened and closed disposable PR #39 without merging, pushed/deleted its temporary branch, and removed its local test worktree. `main` remained unchanged. No application, Vercel, EAS or Play deployment occurred.

## Verification steps

The current refs, PR file list, workflow jobs, policy readback and run logs were checked through GitHub and the configured Mobile worktree. `actionlint` and the actual pinned Gitleaks wrapper were exercised against disposable synthetic fixtures only before the policy attempt. No full-history or real-credential scan was performed. The latest hosted trusted-PR attempt is documented above: GitHub attributed the job correctly, but the wrapper failure was opaque, so trusted behavior remains unverified.

## Local diagnosis and wrapper fix — 2026-12-24

- Read-only GitHub diagnostics reconfirmed PR #39's base `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`, head `71919908f45d0c3b7c410d0d771ad22cbdb9b9fa`, and failed trusted job #11. Its scanner step was the only failing step; setup and trusted/base/candidate checkouts passed. Existing logs remain generic and did not reveal the cause.
- Reproduced in disposable independent trusted, base, and candidate checkouts at those exact commits with pinned Gitleaks 8.30.1. The trusted wrapper failed before scanning: it called `git fetch --no-local`, and Git reported that `fetch` does not support that option. Removing the unsupported option allowed the same bounded one-commit PR #39 range to pass locally. This explains the hosted failure from source and reproduction; the past hosted run itself has not been rerun.
- The wrapper now emits fixed, sanitized reason codes for invalid arguments/repository/range, range-fetch and range-limit failures, scanner installation/download, checksum mismatch, version mismatch, invalid config, scan findings, scanner execution failure, and correlation-ID/output-sanitization failure. It never prints scanner output or untrusted values. Gitleaks uses an explicit exit code `10` for findings so the wrapper can distinguish findings from other scan failures. A clean-directory config preflight detects invalid config before scanning. The bounded 1,000-commit cap, trusted config path, candidate-as-data boundary, pinned version/checksums and fail-closed handling remain in place.
- Verification passed locally: `bash -n`; `actionlint` v1.7.12; exact PR #39 clean synthetic range; harmless custom-rule detection across a marker-added then marker-removed commit; candidate `.gitleaks.toml` tampering did not suppress the trusted config; and injected failures produced only their expected safe categories for arguments, refs, config, download, checksum, version, scan execution and correlation-ID generation. Detection output contained no marker. The Gitleaks 8.30.1 official Darwin ARM64 archive matched the existing wrapper checksum. No real repository history or credentials were scanned.
- Only `scripts/security/gitleaks-check.sh` changed in the isolated local Mobile branch `codex/cb-03a2-mobile-pr39-diagnostics`, based on verified `main` `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. The change is locally committed at `deebbc84961ac7e2411cbb173562a5fca378ef06` and remains unpushed. PR #39 remains closed and no hosted run or new PR was created.

### Next gate

Review the local Mobile diff and tests. A separate authorization is required before publishing this fix or opening a new trusted-PR verification. The locally passing synthetic result is not hosted evidence; only a future bounded trusted run on a reviewed PR can establish hosted behavior. Required-check enforcement remains separately gated.

## Cross-machine resume handoff

### Verified state

- Start in the Brain checkout and follow its mandatory kernel. Resolve Mobile with `python3 scripts/workspace.py mobile` before reading its repository or running Git commands. Use only that configured repository; do not search for or substitute another checkout.
- A fresh SSH read of the configured Mobile origin confirmed `main` at `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. The exact diagnostics branch `codex/cb-03a2-mobile-pr39-diagnostics` was absent from the remote refs. The key was available and SSH succeeded.
- The local diagnostic commit is `deebbc84961ac7e2411cbb173562a5fca378ef06`, based directly on that `main`, with one file changed: `scripts/security/gitleaks-check.sh`. It is not published. The full cross-repo correction branch commits and their local-only status are listed in the Brain Active Context checkpoint.
- At this handoff's initial preflight, live `main` mapped only `codex/cb-03a2-mobile-pr-pilot` to `main` for an all-zero first-push event. The user later authorized a branch-specific diagnostic mapping; the local implementation and resulting delivery blocker are documented below.
- Actual pinned Gitleaks 8.30.1, after official archive SHA-256 verification, passed local synthetic Linux x64 checks for clean bounded scan, intermediate add/remove detection and redaction, candidate-config isolation, invalid and 1,001-commit ranges failing closed, and sanitized malformed-config handling. This ran in emulated Linux x64 Docker on an ARM64 host. No GitHub-hosted run, real credential scan, or full-history scan occurred. Temporary test files were removed.

### What transfers and what does not

Brain contains the sanitized cause, intended wrapper behavior, test cases/results, exact verified Mobile base and local commit ID, and the first-push blocker. It does not contain the raw diff or the unpushed Mobile Git object. Therefore, the exact implementation cannot be fetched or reconstructed byte-for-byte from a new machine using Brain alone. If the original local branch is unavailable, recreate the fix from the verified `main` after approval by inspecting the trusted wrapper and implementing the documented safe failure classification and supported bounded fetch behavior. Do not infer that an old chat's permission authorizes this work.

### Safe resume sequence

1. In a new session, open Brain first; read `AGENTS.md`, `CORE/DIRECTIVES.md`, `CORE/TASK_LIFECYCLE.md`, and `CORE/CONTEXT_ROUTER.md`, then the architecture route map, this report, and `MEMORY/ACTIVE_CONTEXT.md`. Resolve the Mobile key from Brain and stop if it is not `ok`.
2. From the resolver-returned Mobile root, refresh only `origin/main` and the exact diagnostic branch ref. Confirm `main` still equals the recorded base, whether the diagnostic branch exists, and whether an equivalent PR already exists. Do not use stale tracking refs as live evidence.
3. Before implementing or publishing, obtain explicit owner direction on the bounded first-push base/delivery route. The original narrow mapping is missing by design; without an approved mapping, stop before push. Any new mapping must be branch-specific and preserve no-unbounded-fallback behavior.
4. If the local commit is unavailable, recreate the single-file wrapper correction from the verified base. Keep the trusted configuration and candidate-as-data boundary, fixed sanitized categories, scanner-finding distinction, range cap, checksum/version verification, and fail-closed error handling. Do not add a broad fallback or expose scanner output.
5. Rerun `bash -n`, actionlint on the trusted workflow, and actual pinned Gitleaks synthetic tests in disposable trusted/base/candidate repositories: clean range; intermediate marker added then removed with redacted failure; candidate config tampering; missing, malformed and over-limit ranges; and sanitized configuration/download/checksum/version/execution errors. Verify binary checksums before use and remove only test resources created for the run.
6. Present the exact diff and local evidence, then stop for affirmative authorization before publication. If authorized and the first-push scope is valid, push only the named diagnostics branch and verify remote SHA plus the automatic advisory scan's exact bounded range and result. Stop on absent, skipped, failed, or unbounded evidence. A corrective PR still executes the old trusted wrapper from current `main`; a trusted PR proof needs a separately authorized correction merge and a later clean trusted run. No merge, setting change, required-check enforcement, deployment, production access, credential action, or full-history scan follows automatically.

The main chat is the work surface. Side chats may coordinate or monitor only after explicit user instruction; they do not receive implicit authority from this report. Do not hardcode a conversation ID or model requirement. This handoff is evidence and sequencing, not authorization for its next action.

## Mapping and synthetic verification follow-up

- The user authorized adding a first-push base mapping for only `codex/cb-03a2-mobile-pr39-diagnostics` to `main`. The workflow now keeps the existing pilot mapping, adds the diagnostics branch mapping, and retains an empty fallback for any other ref. Only `.github/workflows/gitleaks.yml` changed in this follow-up.
- The local diagnostics branch is at `12805dfb55eede6a6492eb4f9351e261a1b0f8a3`. It contains the previously reviewed wrapper fix `deebbc84961ac7e2411cbb173562a5fca378ef06` plus the workflow mapping commit. `bash -n`, actionlint v1.7.12, and `git diff --check` passed.
- Official Gitleaks 8.30.1 Darwin ARM64 was downloaded into temporary test storage and its SHA-256 matched the wrapper's pin. Actual-binary synthetic verification passed: mapped clean first push; missing first-push mapping and invalid base rejection; bounded subsequent push; clean trusted PR range; intermediate synthetic marker add/remove detection with marker absent from output; candidate config isolation (including malformed candidate config); malformed trusted-config diagnostic; and rejection of 1,001 commits with the fixed range-limit category. No real repository history, credentials, or full-history scan were used.
- The first over-cap fixture used an invalid synthetic Git object setup and failed before reaching the wrapper. It was rebuilt with valid chained synthetic commits; the corrected 1,001-commit case reached the wrapper and passed the fail-closed assertion. No source assertion was weakened.
- Live Mobile `main` remains `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`; the diagnostic branch is absent remotely, and an exact-head open-PR search returned no PR. Push was attempted normally through `github-susantp` and blocked by host-key verification. A direct configured-remote read first returned public-key denial; the shell's SSH-agent socket had no usable identities. No remote ref changed, no PR was opened, and no hosted workflow ran. Keep the local branch and its one-file change intact; do not change SSH or known-host configuration as a workaround.
- SSH diagnosis in both normal and elevated Git contexts: the alias resolves to `github.com:22`, has `IdentitiesOnly=yes` and one configured identity file, but the file is unreadable in both contexts; the visible agent socket has no usable identities in either context. The effective known-hosts files contain no GitHub entry. A read-only `ssh-keyscan` of only `github.com` produced an Ed25519 fingerprint matching GitHub's [official published fingerprint](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints). It was not added to known_hosts. The distinction is confirmed: missing host trust caused the alias push's host-key error; unavailable client identity caused public-key denial on direct-origin access. Owner must repair the existing authorized identity/trust availability in this execution context through approved setup; do not disable strict checking, accept an unverified key, change SSH config, or replace the configured remote.
- After the user reported loading and verifying the key, a new elevated `git ls-remote` via the existing alias still failed at host-key verification, before authentication. A fresh read-only GitHub API check reconfirmed main `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`, no remote diagnostic branch, and no matching open PR. No push was retried because host trust remains absent; no known_hosts or SSH setting was changed. The user's report and this execution context therefore disagree about effective trust/identity availability.
- Once SSH access is restored for this execution context, the owner-authorized next steps are to push only this diagnostics branch, verify the live head and automatic bounded advisory scan range/result, check for a duplicate PR, and open a draft PR against `main`. The main-branch trusted workflow still uses the old wrapper, so its PR check may fail; report it separately and do not merge. Any merge requires separate explicit authorization. No full-history scans, settings changes, deployments, production or credential actions are authorized.

For a new machine, the branch commits are not recoverable from remote refs; Brain contains test evidence and semantic reconstruction guidance, not the raw diff. Open Brain first, follow its kernel, resolve Mobile, and refresh live refs before work. This checkpoint does not transfer the prior owner's publication authorization to a new chat or machine. Side chats coordinate/monitor only by explicit user instruction; the main chat performs repository work.

## Secure SSH, branch push, and draft PR #40

- After the user reported that terminal SSH worked, a sanitized comparison found that the normal shell had no usable agent identity, while the elevated Git context had one. The configured alias resolved to `github.com:22`, `IdentitiesOnly=yes`, and one configured identity file that was unreadable in either shell context. The effective known-hosts files initially had no GitHub entry. No GitHub CLI executable was available; an existing OS credential-manager helper was configured.
- A read-only ED25519 host-key query matched GitHub's official fingerprint. Only the verified public `github.com` host key was appended to the effective known-hosts file; strict verification remained active. No SSH config, credentials, identity, or remote URL was changed. Elevated SSH then authenticated and read the intended refs.
- Live `main` was `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`. The exact branch `codex/cb-03a2-mobile-pr39-diagnostics` was pushed normally to `12805dfb55eede6a6492eb4f9351e261a1b0f8a3`. Its merge-base with main is main, and the first-push range contains exactly two commits. No other branch was pushed.
- Hosted [Gitleaks Advisory Push run #12](https://github.com/susantp/bazzarify-app/actions/runs/51755069249) passed. GitHub attributed it to the exact branch head. The explicit first-push base checkout step and `Scan pushed commit range` step both passed; logs included the expected main and head SHAs and wrapper success marker. The scan range was `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9..12805dfb55eede6a6492eb4f9351e261a1b0f8a3`, two commits, not full history.
- No duplicate PR existed. Draft [PR #40](https://github.com/susantp/bazzarify-app/pull/40) is open against `main` at base `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9`, head `12805dfb55eede6a6492eb4f9351e261a1b0f8a3`; it changes only `.github/workflows/gitleaks.yml` and `scripts/security/gitleaks-check.sh`.
- The separate [Gitleaks Trusted PR run](https://github.com/susantp/bazzarify-app/actions/runs/51755305012) failed on the PR head. Job setup and the trusted/base/candidate checkouts succeeded; only `Scan PR range with trusted scanner and config` failed. Live `main` still contains the older trusted wrapper with unsupported `--no-local`, and the hosted log is generic. This is consistent with the previously reproduced defect and the expected old-base limitation; it is separate from the passing advisory push run. PR #40 remains draft. Do not merge or enable auto-merge without separate explicit authorization. No full-history scan, settings change, deployment or production/credential action occurred.
- All six synthetic suites remain local evidence; no real repository history or credentials were scanned. Existing cross-repo CB-03A2 commits for Brain, Backend, Consumer, Vendor and Mobile remain local-only. No additional sibling branch was pushed.

## Hosted trusted PR validation after PR #40 — 2026-12-28

This addendum supersedes earlier checkpoint statements in this report that PR #40 remained draft/unmerged, Mobile `main` was still `32a2e95e…`, or trusted PR behavior was still unverified. Those statements remain as dated history of the earlier states.

### PR #40 merge and bounded push verification

- Immediately before merge, GitHub showed PR #40 targeting `main` at base `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9` and head `12805dfb55eede6a6492eb4f9351e261a1b0f8a3`. The merge used that expected head SHA, with no bypass. GitHub now reports PR #40 closed and merged; the merge commit and live `main` are both `956ca2c8abc12629bfbcbbdb2c9bc1dc0e28b6e4`.
- Post-merge [Gitleaks Advisory Push run #15](https://github.com/susantp/bazzarify-app/actions/runs/52229564407) completed successfully on the merge SHA. Its trusted main-to-head comparison was `32a2e95e8d312ff281c8927a9ac52c4d342fbeb9..956ca2c8abc12629bfbcbbdb2c9bc1dc0e28b6e4`, exactly three commits. Job logs showed the expected range endpoints and the wrapper success marker. No full-history fallback ran.

### Disposable hosted trusted PR cases

- From the verified merge commit, created disposable branch `codex/cb-03a2-trusted-pr-proof-956ca2c8` and draft [PR #41](https://github.com/susantp/bazzarify-app/pull/41), base `956ca2c8abc12629bfbcbbdb2c9bc1dc0e28b6e4`. The branch contained only harmless synthetic documentation/config fixtures, not application changes or real credentials.
- Clean case: hosted [Gitleaks Trusted PR run #18](https://github.com/susantp/bazzarify-app/actions/runs/52230285329) completed successfully on `cb2cea7b92d840ab3f166b783ad6f3c257ae9e36`. The trusted PR job scanned the bounded base-to-head range and passed.
- Detection/isolation case: the candidate added a broad candidate-only Gitleaks allowlist and a harmless, nonfunctional synthetic marker shaped for the pinned scanner's generic rule. At head `abb9e6b628ba232a0e9fe5c18c5282e0462c7e66`, trusted PR [run #24](https://github.com/susantp/bazzarify-app/actions/runs/52230843440) completed with the expected scan failure, and the corresponding Advisory Push [run #23](https://github.com/susantp/bazzarify-app/actions/runs/52230840790) passed. The trusted scan emitted the sanitized findings category and blocked marker; it did not print the marker or scanner output. The candidate allowlist did not suppress the finding, demonstrating that the scan used trusted configuration rather than the candidate's config.
- The trusted scan range for the detection case was `956ca2c8abc12629bfbcbbdb2c9bc1dc0e28b6e4..abb9e6b628ba232a0e9fe5c18c5282e0462c7e66`, four commits. It was bounded and below the configured 1,000-commit maximum. The clean case and the detection case were separate PR-head SHAs; the intentionally detected synthetic case is a successful security test, even though its workflow conclusion is `failure` by design.
- PR #41 is verified closed and unmerged at head `abb9e6b628ba232a0e9fe5c18c5282e0462c7e66`. The only disposable branch was deleted through GitHub's branch UI; GitHub showed it as deleted. No other branch was deleted.

### Result and boundary

The hosted trusted PR path now has direct evidence for a bounded clean pass, a redacted finding, and candidate-config isolation. PR #40's earlier trusted failure was consistent with the old `--no-local` wrapper on `main`; after the merge, the clean hosted case passed. The scoped Actions execution policy remains the only policy change. No branch protection, required-check setting, or other repository setting changed.

These checks used only harmless synthetic content. No real credential, repository history, or full-history scan was tested. Passing the trusted workflow is not evidence that historic repository content is clean and does not make the workflow a required merge check. No other merge, deployment, production action, or credential operation occurred.
