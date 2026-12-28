# CB-03A2 Gitleaks rollout — implementation plan

## Problem statement

Implement the approved Gitleaks policy across Brain, Backend, Vendor, Consumer and Mobile without exposing findings, suppressing unresolved issues, or conflating source scanning with credential incident closure.

## Confirmed facts

Policy is approved as recorded in the [CB-03A analysis](TASK-closed-beta-cb-03a-credential-logging-analysis.md) and the [CB-03A2 analysis](TASK-closed-beta-cb-03a2-gitleaks-analysis.md). CB-03A1 source remediation is pushed, while owner incident assessment is still open. Existing tracked scanner coverage is not established in Brain or the four application repos. Resolve roots and reconcile all branches at implementation time. The exact version must be selected through owner-approved synthetic testing; it is not selected or enforced yet.

## Assumptions

Repository maintainers can configure local hooks and required GitHub Actions checks. A restricted ephemeral execution context can prevent raw match values from reaching terminal captures, shared logs or persistent artifacts; prove this with synthetic canaries before any history scan. If containment cannot be proven, stop the scan and resolve the issue first.

## Root cause analysis

No consistent repository-level Gitleaks gate or full-history evidence is verified across the five approved repos. Without pinned, required checks and safe output handling, a finding can be missed, a merge can proceed, or scanner output can disclose the match itself.

## Affected modules

Brain, Backend, Vendor, Consumer and Mobile repository hooks, scanner configuration, GitHub Actions workflows, required status settings and sanitized baseline/remediation records. No runtime application modules are in scope.

## Scope

- Add consistent Gitleaks configuration and local pre-commit enforcement in all five repos.
- Add required GitHub Actions checks on push and PR, with unresolved findings blocking merge.
- Run an initial full-history scan with explicit coverage of repository refs and sanitized result handling.
- Establish only narrow user-approved baselines in the allowed categories, with sanitized rationale, approval reference, mandatory expiry and quarterly review date in the Brain register.
- Test scanner output and artifacts to ensure no match value is disclosed.
- Establish a Brain canonical policy/config template and five independently executable repository configs with exact version parity.
- Cover all branches and implement the approved feature, story, application release/production, and Brain main push distinctions.

Out of scope: credential validity testing, credential use, automatic revocation or rotation, provider/production access, repository history rewriting, application logging work (CB-03A3), hosted retention/debug work (CB-03A4), release promotion and deployment.

## Approved governance policy

- **Canonical authority:** create the durable security policy/config template in Brain (proposed home: `KNOWLEDGE/security-scanning-policy.md`). Derive independently executable configurations in Brain, Backend, Vendor, Consumer and Mobile. Runtime scans in each repository must not depend on another checkout. Test equivalence/drift against the Brain authority.
- **Exclusions:** the user is the sole exclusion approver during beta. Agents cannot approve, broaden or silently renew an exclusion. Keep one centralized, sanitized Brain register with a random unique opaque ID not derived from a secret, repository/ref/rule scope, safe category, rationale, owner approval reference, creation date, mandatory expiry, next quarterly review, and status. Expired or overdue entries are invalid and fail closed. No raw finding or secret-derived identifier enters Brain.
- **Version integrity:** use the exact same approved Gitleaks binary version locally and in CI. Block version mismatch. Pin each GitHub Actions reference to a full commit SHA and verify the downloaded/tool checksum. Disable automatic upgrades. Review the pin monthly; expedite security updates. Every update needs owner approval and synthetic regression tests. Record approved version, upgrade history and rollback instructions in Brain.
- **Output handling:** redact findings fully before shared output. Brain may contain sanitized metadata only. Raw reports are reviewable only in a restricted authorized location and are never persisted as CI artifacts or detailed automatic PR comments. Remove task-created temporary reports securely after authorized review. Model a completed scan with a finding separately from execution/setup failure and output-sanitization failure; all three are non-green and block promotion. On sanitization failure, stop immediately without displaying or persisting the raw report.
- **Branch and promotion policy:** scan every branch in all five repositories. Direct feature-branch pushes are allowed and receive post-push checks; a failed check does not undo an already completed push and must block story delivery. Feature-to-story delivery remains controlled and requires green scanner checks before the approved destination merge. Application `release-next` and production branches are PR-only with required checks and no direct pushes. Brain direct `main` pushes remain allowed during beta, subject to the scanner. Existing unmerged features, including CB-03A1, must pass before promotion. A post-push Actions result alone cannot protect an unprotected feature or Brain `main` branch. GitHub protection configuration is a separate gate requiring explicit owner authorization and verified private-repository capability. Until protections are authorized, configured, and verified, record this as approved policy but not enforced and do not claim application release/production refs are protected. See the [branch-promotion runbook](../RUNBOOKS/git-branch-promotion.md).

These decisions define policy; no scanner, version, config, hook, workflow, required check or branch protection is installed or enforced by this plan-only phase.

## Solution strategy

Roll out safe synthetic-only detection first, then local and required CI gates, then controlled full-history scans after ref coverage and output containment are proven. Treat finding response as owner-led and keep baselines narrow and reviewable.

## Proposed rollout

### 1. Preflight, canonical template and version approval

**Owners:** repository maintainers and CI owners; user/platform owner for incident decisions. **Priority:** P0. **Dependencies:** CB-03A1 owner-led incident assessment; verified resolver roots and branch/ref reconciliation.

- Confirm the exact five roots from Brain’s resolver and establish a clean, reviewable branch in each repository. Record refs and scanner coverage without recording match values.
- Author the canonical Brain security policy/config template and schema for the centralized sanitized exception register; derive a standalone runnable config per repo and add a parity check against Brain authority.
- Choose one exact Gitleaks release and verify the same runtime version locally and in CI. Pin every GitHub Actions reference to a full commit SHA, verify checksums, disable automatic upgrades, add the monthly review and expedited-security-update process, and record upgrade/rollback history. Require synthetic regression tests and user/platform-owner approval for every upgrade.
- Review rule behavior, all-branch/full-history semantics and exit codes against current authoritative Gitleaks documentation during implementation.
- Route raw scanner output only to a restricted ephemeral process boundary. CI logs, artifacts, summaries, Brain reports and commit messages must expose only sanitized counts/status and opaque references; verify this with synthetic-only canaries before scanning repository history.
- Define an owner-approved procedure for triaging a real match without copying secret material to chat, logs, artifacts or Brain. A detected credential remains an incident for the user/platform owner.

**Acceptance:** five roots and all branch refs are recorded; the Brain authority and five independently executable configs are documented with passing parity checks; local and CI report the identical approved version; full-SHA Action pins and checksum verification pass; owner-approved version/upgrade record and rollback instructions exist; synthetic tests prove output and artifacts remain sanitized; a real-match handoff is documented with owner, authorization and no-value handling.

### 2. Local pre-commit gate

**Owners:** maintainers of all five repositories. **Dependencies:** step 1.

- Install a repository-local pre-commit hook with the exact approved Gitleaks version and that repository’s independently executable config. Scan staged changes on every branch; fail closed on version mismatch, execution error, finding or sanitization failure.
- Positive synthetic canary must block commit; clean synthetic fixture passes. Hook bypass cannot substitute for CI enforcement.
- Provide concise contributor instructions that do not include raw finding output.

**Acceptance:** all five repository hooks block a synthetic canary, pass clean content, fail closed on version mismatch, scanner execution or sanitization failure, and emit no test value to terminal captures. Each repo has a documented local install/verification path. No merge or promotion can rely on a hook bypass.

### 3. Required GitHub Actions push and PR checks

**Owners:** CI/repository administrators and maintainers; user/platform owner approves exceptions. **Dependencies:** step 1; local gate may roll out in parallel after safe output review.

- Add a pinned Gitleaks job to push and pull-request workflows in each repo, triggered for all branches. Check out the relevant branch/ref explicitly. Use the same binary version and independently executable repo config as local; pin Actions by full commit SHA and verify checksums. Use least-privilege permissions.
- Emit only sanitized status/count and random opaque scan IDs. Do not persist raw reports, upload raw artifacts, or create detailed automatic PR comments. Verify secure temporary report removal.
- Configure required checks only after the separate explicit owner authorization for GitHub protections. Verify actual settings and private-repository capability, not just workflow YAML. Scanner error, unresolved finding, version mismatch, missing job or sanitization failure must block the relevant promotion with no automatic bypass.
- Exercise positive synthetic-canary blocking and clean-pass on push and PR paths; ensure CI logs, annotations, artifacts and comments remain sanitized.

**Acceptance:** all five repositories show exact-version, all-branch push/PR jobs; authorized required-check settings are independently verified; synthetic findings fail both event types; clean synthetic content passes; scanner error, version mismatch, missing job, unresolved finding or sanitization failure prevent a successful required status; no raw result appears in logs/artifacts/comments. Until protections are separately authorized and verified, mark branch enforcement as planned and unverified.

### 4. Controlled full-history scan and baseline decisions

**Owners:** user/platform owner for incident/exceptions; maintainers for sanitized coverage and remediation; repository/CI owners for scan execution. **Dependencies:** steps 1–3; explicit confirmation that output handling is safe.

- Reconcile all local and remote-tracking branch refs for each repo; record exact all-branch coverage and scan commit before scanning. Use full history and ensure the invocation covers every branch ref, not only the current checkout. Include existing unmerged feature refs, specifically CB-03A1.
- Run each repository scan in a restricted, non-shared context with output suppressed or sanitized before display/persistence. Do not copy raw reports to Brain. First validate the exact containment with synthetic canaries.
- Treat unresolved or potentially active credentials as release blockers and route them to the owner. Do not validate/use credentials, revoke/rotate them, or rewrite history without separate explicit authorization.
- Baseline only a verified false positive, safe fixture, remediated history, or a specific user-approved exception. Only the user may approve an exclusion during beta; agents cannot approve or broaden one. Add a sanitized metadata-only entry to the centralized Brain register using a random unique non-secret-derived ID, narrow scope, owner decision, mandatory expiry and quarterly review date. Expired, missing or overdue entries fail closed. Never add blanket path, rule or history exclusions.
- Re-scan after each separately authorized remediation and record only sanitized closure evidence.

**Acceptance:** results for all five repositories identify scan SHA, every branch ref and full-history coverage without exposing matches; completed-with-finding, execution failure and sanitization failure are distinct sanitized states and each blocks promotion; only the user approves narrow allowed exclusions; all register entries have random opaque IDs, mandatory unexpired dates and quarterly review. Brain contains metadata only; no raw artifacts or detailed automatic PR comments exist.

### 5. Cross-repository verification and handoff

**Owners:** all maintainers and CI owners; user/platform owner owns incident decisions. **Dependencies:** steps 1–4.

- Verify local hooks, push/PR Actions for every branch, synthetic positive/negative cases, exact version parity, failure behavior and clean worktrees in all five repos.
- Confirm scanner version/config consistency and review differences that are intentionally repository-specific.
- Verify controlled feature-to-story delivery requires passing checks. Verify application `release-next`/production are PR-only with required checks and no direct pushes only after protections have separate owner authorization; otherwise report target policy as unenforced and block promotion. Verify direct Brain `main` pushes remain permitted by the approved beta exception.
- Reconcile local, tracking and live remote refs for every implementation branch; no feature-to-story or release promotion is implied by scan setup.
- Present only sanitized verification. Stop at the Verification Gate before cleanup or any additional change.

**Acceptance:** every approved repository passes the complete gate matrix and all-branch coverage review; exact version and config parity hold; no unresolved finding, mismatch, scanner failure or sanitization failure can promote; only user-approved, narrow, unexpired baselines exist in the Brain register; application release/production protection is verified after separate authorization; live refs match delivered branches; credential incident state remains separately owner-controlled.

## Test matrix

| Case | Local pre-commit | Actions push | Actions PR | Expected |
|---|---:|---:|---:|---|
| Synthetic canary | Run in disposable fixture | Run in disposable fixture | Run in disposable fixture | Block; value absent from output/artifacts |
| Clean synthetic fixture | Pass | Pass | Pass | Required check succeeds |
| Version mismatch | Fail closed | Fail closed | Fail closed | No mergeable success |
| Scanner execution failure | Fail closed | Fail closed | Fail closed | No mergeable success; distinct sanitized execution-failure status |
| Sanitization failure | Fail closed, stop output | Fail closed, stop output | Fail closed, stop output | No raw report persisted or displayed; no mergeable success |
| Unresolved finding | Block | Block | Block | Merge/release blocked |
| Approved narrow baseline | Reviewed outcome | Reviewed outcome | Reviewed outcome | User-only approval, random opaque ID, narrow scope, mandatory expiry and quarterly review |
| All-branch full-history coverage | N/A | Scan every branch/history ref explicitly enumerated | N/A | Five repos, exact covered refs recorded, sanitized result only |

## Side effects

False positives or scanner outages may block work; maintainers must restore scanner availability, not disable required checks. If scanner output containment fails, stop the scan, remove only task-created temporary artifacts, and redesign safe output before proceeding. Never roll back to no required scanner, a broad exclusion, or unsanitized artifact handling. Do not mutate any live credential or repository history as a scanner response.

## Rollback

Recovery from scanner failure means restoring the scanner and its safe output path. Never remove a required check, broaden exclusions, or persist unsanitized reports to restore workflow throughput.

## Remaining decisions

- Name the config, CI and quarterly-review operators per repo; user/platform owner remains the only beta exclusion approver.
- Select the exact pinned Gitleaks version, checksum source, config format, hook manager, GitHub Action SHAs and workflow pattern after maintainers review compatibility; define monthly review and expedited security update path.
- Obtain separate explicit authorization before changing GitHub protections; confirm required-check capability/settings for each private repo and record which protections are actually enforced. Until then release/production branch policy is approved but not technically enforced.
- Confirm secure restricted report review location, temporary artifact deletion mechanism, sanitized CI/status behavior, and how random opaque metadata IDs link to the owner’s private incident process.
- Confirm safe all-branch full-history execution and ref coverage strategy without persisting raw reports. Every existing unmerged feature, including CB-03A1, needs green scan evidence before promotion.

These are implementation details, capability checks and operational ownership gaps; approved scanner, repository scope, exact-version parity, all-branch coverage, output policy, promotion distinctions, sole user exclusion authority, baseline categories, mandatory expiry and quarterly review policy are fixed. Branch protections and scanner checks remain planned until verified.

## Verification steps

Run the test matrix in a disposable synthetic fixture for all five repos. Verify clean-pass, positive detection, fail-closed scanner errors, sanitized terminal/CI/artifact output and required-check enforcement for both push and PR. Then, only after safe output is proven and execution is separately authorized, record exact scan commit/ref coverage and sanitized outcomes for the full-history scans. Validate each baseline’s allowed category, narrow scope, owner decision and next quarterly review date. Do not run these checks as part of this planning task.

## Trusted PR rollout for the remaining repositories — 2026-12-28

This addendum reuses the policy and test matrix above and the completed [Mobile trusted PR pilot](TASK-closed-beta-cb-03a2-mobile-trusted-pr-pilot-plan.md#hosted-trusted-pr-validation-after-pr-40). It plans the remaining Backend, Vendor, Consumer and Brain rollout. It does not authorize implementation, pushes, PRs, branch-setting changes, deployments or history scans. Earlier statements that no repository had integrated Gitleaks now apply only to the four repositories in this addendum; Mobile `main` already has the workflow and synthetic hosted evidence described in its pilot report.

### Current ref, workflow and deployment evidence

Roots were resolved from Brain on 2026-12-28. GitHub repository metadata and refs were read through the authorized connector; Vercel production deployment records and Laravel Cloud environment records were read without changing settings. Full SHAs below identify the observed refs/deployments, not a future rollout base.

| Repo | GitHub visibility and default branch | Observed branches | Production/deployment evidence and risk | Open PR / workflow context |
|---|---|---|---|---|
| Vendor (`susantp/bazzarify-vendor`) | Public; default `main` at `bb81591c509f8098b1c518efcd3d8babf760e9b8` | `release-next` at `94bb51bf1e1f68663b873d620203815cf448cf22`; preserved original local `codex/cb-03a2-gitleaks` is `61f8c91faa0df3e39ca23367a2818b41e48244f2`, one commit ahead of its remote `2407668df0a8b824d83a5dd8f758d8da76434b77` | Vercel production tracks `release-next`. A clean security-only PR branch from `main`, `codex/cb-03a2-vendor-main-pr`, is now at `5578e1fec991211349713477b0ec5128302349a4`; its Vercel Preview build failed after compilation and TypeScript/static generation, when the Vercel Bun runtime crashed. No production deployment occurred. | Draft [PR #6](https://github.com/susantp/bazzarify-vendor/pull/6) targets `main`, contains only four Gitleaks files, and has a passing bounded advisory push run [#2](https://github.com/susantp/bazzarify-vendor/actions/runs/52250606840). The trusted PR check is not yet available because this workflow is not on `main` and `pull_request_target` is blocked by the current Actions event policy. |
| Consumer (`susantp/bazzarify-consumer`) | Public; default `release-next` at `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | `main` at `c56a49691c53c8517c8c180f64bce06bca75b4ef` | Vercel production tracks `release-next`; latest observed production deployment was `READY` at the same SHA. Because `release-next` is also GitHub default, the trusted workflow cannot exist on its default/base branch until a bootstrap is merged there. That merge may start a production Vercel deployment even though the diff contains only security tooling. | Draft [PR #7](https://github.com/susantp/bazzarify-consumer/pull/7) already targets `release-next`; it is unrelated CI work and must be preserved/reconciled before starting. The current default workflow listing contains Docker image workflows and no Gitleaks workflow. |
| Backend (`susantp/ecommerce`) | Private; default `main` at `b7af417434ab9f0bcfe57e49d60e38b3f444351e` | `release-next` at `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | Laravel Cloud has an `ecommerce` environment named `relese-next`, attached to branch `release-next`, but its status is `stopped`; its last successful deployment record is commit `44530875f6664ece6a4cea3c119f7734a630c098` (2026-10-22). The same Cloud account's running `techbizz-pos` production app is connected to `susantp/elegance-backend`, a different repository, so it is not evidence of a running Bazarify `ecommerce` production deployment. Do not start the stopped environment or push to `release-next` as part of this plan. Confirm intended Bazarify production ownership/branch before any deployment or promotion. | Open Dependabot PR #49 targets `main`; preserve it. The default workflow listing has PHPStan and other workflows, no Gitleaks workflow. |
| Brain (`susantp/bazarify-ai-ws`) | Private; default `main` at `839ae436610655bda1c4d96bf8b019c17fbe1f12` | `main` is the approved direct-push target during beta; no production branch | No application deployment target. A Brain `push` scan is post-push and cannot reject a direct update after the ref moves. | Draft [PR #1](https://github.com/susantp/bazarify-ai-ws/pull/1) targets `main`; current head is `d2c9dc7fe267ce7ecf7cf7f3bc4d24bdc79dfa55`. Its trusted PR check is not established because the Gitleaks workflow is not yet on `main`. The original implementation branch remains preserved separately at `3b0e375f6bdb499d9bdc0215e9d34e56477e74cc`. |

No current Gitleaks workflow was listed on the observed default branches on 2026-12-28. Vendor and Brain now have feature-branch workflows with passing hosted advisory push runs, but neither workflow is on its default `main`; no trusted PR check is established for either. Effective classic branch protections/rulesets were not verified for these four repos: the connected GitHub integration returned 403 for branch-protection reads. This is an access limitation, not evidence that rules are absent or active. Read back applicable effective rules in the signed-in owner UI during any later execution; Mobile's prior UI finding does not transfer to another repository.

The CB-03A2 wrapper corrections were initially recorded as local-only branch refs. Current Vendor state supersedes that initial entry: the preserved original Vendor local branch `codex/cb-03a2-gitleaks` (`61f8c91faa0df3e39ca23367a2818b41e48244f2`) remains one commit ahead of remote (`2407668df0a8b824d83a5dd8f758d8da76434b77`), while the separate clean `codex/cb-03a2-vendor-main-pr` branch was created from `main`, pushed, and opened as draft PR #6. No history was overwritten. Backend `codex/cb-03a2-gitleaks` `e262c911aea0a0aad5face891a9059d6bc736e39`; Consumer `195461909bac184e19a938ad98043e29b366694d`; Mobile `fc25b945bd395684665e4b3e80de68764406f873`; and the original Brain branch `codex/cb-03a2-gitleaks` `3b0e375f6bdb499d9bdc0215e9d34e56477e74cc` remain separate refs. Preserve them. Future implementation must re-resolve roots, inspect worktree/status and reconcile bases before using any ref; do not cherry-pick or overwrite a whole feature branch merely to reuse the corrected `scripts/security/gitleaks-check.sh` behavior.

### Current delivery checkpoint — 2026-12-28

Vendor PR #6 is a draft against `main` at `bb81591c509f8098b1c518efcd3d8babf760e9b8`, with head `5578e1fec991211349713477b0ec5128302349a4`. Its diff is limited to `.github/workflows/gitleaks.yml`, `.gitleaks.toml`, `.pre-commit-config.yaml`, and `scripts/security/gitleaks-check.sh`. The first-push mapping explicitly selects `main`; the hosted push run succeeded after checking out that explicit base. Local verification passed actionlint v1.7.12, shell syntax, and actual Gitleaks 8.30.1 synthetic cases for clean first push, marker-added-then-removed detection/redaction, later push, candidate-config isolation, missing/invalid base, and the 1,000-commit cap. No real credential or full-history scan ran.

The same commit's Vercel Preview [deployment](https://vercel.com/susanta-paudels-projects/bazzarify-vendor/4pEG1GJMkH2yd34GWFBAnW2FXbvd) is `ERROR`: it ran Bun 1.3.14 with Next 16.3.5/Turbopack, compiled, completed TypeScript and static generation, then Bun crashed during build completion. A recent READY preview for Vendor commit `2407668df0a8b824d83a5dd8f758d8da76434b77` used the same Bun version but invoked `next build --webpack`, so it is not a like-for-like baseline and does not identify the crash as transient or deterministic. No Preview deployment exists for current `main`. An API retry specifying `target=preview` was rejected because the deployment API accepts only production, staging or custom environment identifiers; omitting the target was stopped by automatic review because the resulting environment would be ambiguous and could have production impact. No retry occurred. The failure is confined to Preview and no production deployment happened. Do not change app build/runtime settings as part of this security PR without separate scope.

Brain canonical Gitleaks policy/config, hook, wrapper and reports are delivered on isolated branch `codex/cb-03a2-gitleaks-delivery-review`: draft [PR #1](https://github.com/susantp/bazarify-ai-ws/pull/1), base `main` `839ae436610655bda1c4d96bf8b019c17fbe1f12`, current head `d2c9dc7fe267ce7ecf7cf7f3bc4d24bdc79dfa55`. The workflow explicitly mapped the first push to `main`; hosted [Advisory Push run #1](https://github.com/susantp/bazarify-ai-ws/actions/runs/52258295337) passed after checking out that base and scanning the bounded main merge-base-to-head range. The checkpoint-only follow-up push passed in [run #2](https://github.com/susantp/bazarify-ai-ws/actions/runs/52258601861) over its single-commit `a170683a91091d6181e7d6cc0b681534e924bd22..d2c9dc7fe267ce7ecf7cf7f3bc4d24bdc79dfa55` range. These are advisory post-push checks; no Trusted PR check is active because the workflow is not yet on default `main`. Actionlint 1.7.12 and shell syntax pass. Actual pinned Gitleaks 8.30.1 synthetic tests pass for clean mapped first push, added-then-removed marker detection with redaction, later push, missing mapping, over-1,000 commit range and candidate-config isolation. No real repository or full history scan ran. Vendor trusted-PR proof and required-check enforcement remain outstanding; settings changes and merges are not authorized by this checkpoint.

### GitHub Free enforcement boundary

Current official GitHub documentation says protected branches are available on GitHub Free for **public** repositories; protected branches for private repositories require GitHub Pro, Team or Enterprise. Repository rulesets have the same public/private availability boundary. Therefore Vendor and Consumer can potentially enforce required checks and PR-only updates on Free, subject to an authorized owner settings change and effective readback. Backend and Brain are private, so their Free-plan Actions results are advisory and cannot enforce the approved required-check/PR-only policy. The user previously chose to remain on GitHub Free; this plan does not change that choice. Keep Backend `release-next` promotion blocked until the owner chooses an eligible paid plan or explicitly changes the approved enforcement policy. Brain's approved direct-main exception remains a manual process and cannot be described as a protected scanner gate.

Public repository `pull_request_target` is blocked by GitHub's default event policy until an allowed Actions policy permits it. Mobile's workflow-scoped exception is for `susantp/bazzarify-app` only. Each public repo requires its own narrowly scoped event-policy review/readback before a trusted PR test. This event runs workflow code from the default branch with elevated trust; candidate content must remain data only. See [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets), and [secure use of `pull_request_target`](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target).

### Proposed rollout and gates

1. **Preflight and canonical baseline.** Re-resolve each key, reconcile the listed local-only correction branch against fresh live default/target refs, preserve all existing worktrees and open PRs, and verify exact branch protection, Actions and deployment settings with the owner. Record the actual target and expected SHA for each repo. Reconcile the tested Gitleaks 8.30.1 wrapper/version/config with the approved CB-03A2 version decision before use; do not infer approval from a local branch. Review and separately deliver the Brain canonical policy/config template before deriving any app config; it is not yet on default `main`, and a private Free post-push result cannot protect that delivery. Keep exact version/checksum parity, full-SHA Action pins and sanitized output.

2. **Vendor bootstrap and first hosted pilot (recommended first repo).** Vendor is the lowest-risk first hosted trusted-PR pilot because `main` is the GitHub default while Vercel production tracks `release-next`, it has no open PR, and public GitHub Free can enforce protected-branch rules. Confirm Vercel's preview behavior and production isolation first. Prepare a narrowly scoped security bootstrap branch from freshly verified `main`, using the reviewed corrected wrapper behavior and Vendor's independent config/hook. Run actionlint and actual pinned Gitleaks against disposable fixtures only: clean, synthetic detection with redaction, candidate-config tampering, invalid/missing/over-limit ranges, checksum/version/config/execution/sanitization failures, and candidate-as-data isolation. A first push can only be advisory because it is produced by the pushed branch. Since `main` does not yet contain the trusted workflow, the bootstrap PR cannot provide a Trusted PR check from that base; require a manual exact-diff/security review and an explicit owner decision before any bootstrap merge. Do not require an independent review until a qualified reviewer exists; do not reuse the Mobile-only owner exception as authorization. After a separately authorized merge to `main`, verify exact remote SHA and Vercel did not deploy it to production, then use disposable draft PRs against the now-bootstrapped `main` for clean pass, expected synthetic finding/redaction, and candidate-config isolation. The synthetic finding run should fail by design and must not reveal fixture text.

3. **Public enforcement, after workflow proof.** Only after Vendor synthetic hosted proof and separate owner authorization, read back or configure its rules for PR-only updates and require the unique `Gitleaks Trusted PR` check (never the advisory push context). Decide the review count with actual collaborator eligibility. Set bypass behavior deliberately and verify effective rules. Exercise clean pass and expected blocked cases; confirm a failed, missing or skipped trusted check prevents merge. Repeat the policy/readback independently for Consumer after its bootstrap and deployment gate. A per-workflow `push`/`pull_request_target` Actions allowance, if needed, is a separate per-repo settings authorization and verification.

4. **Backend and Brain, no implied enforcement.** Backend's `main` can host the trusted workflow after a separately reviewed bootstrap, and the workflow can produce status for PRs, but GitHub Free cannot require that status or prevent direct pushes on this private repo. Preserve the approved branch policy as unenforced and stop Backend release promotion pending an owner plan decision. Its stopped Laravel Cloud `release-next` environment and the unrelated live Cloud application must not be started, redeployed or conflated. Brain can receive its canonical security policy/template and a read-only trusted workflow on a separately authorized direct-main change, but its push result is necessarily post-push on Free. Do not claim Brain direct-main scanner enforcement.

5. **Consumer deployment gate.** Defer Consumer trusted-workflow bootstrap until the owner explicitly accepts the production deployment risk or selects another reviewed way to establish the workflow on default `release-next`. Merging the bootstrap into that default branch may trigger a Vercel production build/deployment. Draft PRs do not themselves replace the missing default-branch workflow for `pull_request_target`; a candidate-owned `pull_request` workflow is not equivalent trusted enforcement. Preserve PR #7 and do not merge/retarget it as part of this security rollout. Before any future Consumer merge, verify current Vercel target, intended deployed SHA, environment/build behavior, rollback deployment and API compatibility. A security-only diff can still start a production deployment.

6. **No full-history phase in this rollout.** Clean/synthetic trusted PR proof establishes workflow behavior only. The separate parent-plan gate for owner-authorized all-branch full-history scans, safe redacted results and narrow baseline decisions remains untouched and must not start automatically after these pilots.

### Shared hosted acceptance and rollback

- For each repository, a clean synthetic PR-head scan reports **Gitleaks Trusted PR** success on the exact PR head and a verified bounded merge-base-to-head range under the 1,000-commit limit. A marker-added-then-removed synthetic history causes the trusted check to fail with only the fixed sanitized finding category; no fixture string, raw scanner output, artifact, comment or candidate-provided config reaches shared output or controls the scan.
- Candidate config, workflow, hooks, scripts and build files are treated as untrusted data for `pull_request_target`: trusted scanner/config/workflow come from the base repo's trusted default branch, permissions are read-only, credentials are not persisted, no secrets are needed, and no candidate code/build/install/test is executed. A workflow/config tampering case cannot turn the trusted result green. Use separate checkout paths and the tested wrapper; pin actions to full SHAs and verify scanner checksum/version.
- New-branch first-push mappings are exact and trusted, explicit for each approved feature ref and its intended base. Subsequent pushes scan the event's bounded commit range. Missing/ambiguous base, shallow history, invalid ref, >1,000 commits, scanner/install/checksum/version/config failure or redaction failure rejects without unbounded fallback. The Advisory Push check is distinct from PR gating and must not impersonate or satisfy the Trusted PR context.
- For Vendor and Consumer, required checks and PR-only enforcement count only after a separate owner-authorized settings change and branch-specific readback. For Backend and Brain on Free, acceptance records the scanner run as advisory and the protected gate as **not enforceable**. Do not use GitHub integration 403 responses as proof of no rule.
- Stop on unexpected base/target SHA, deployment or Vercel preview behavior, candidate execution, output leakage, wrong job attribution, ambiguous range or a failed/inaccessible required check. Roll back an already delivered workflow change through the owning repo's separately reviewed revert PR; for a production-branch deployment, require the service owner to choose the deployment rollback, verify deployed SHA/health, and record evidence. Do not disable checks or bypass policy to restore throughput.

### Owner decisions and recommended sequence

- Approve the first Vendor bootstrap branch/PR and its manual bootstrap review path; name a reviewer if one-approval enforcement is desired. Existing Mobile bootstrap authorization does not carry over.
- Authorize or decline a Vendor-scoped `.github/workflows/gitleaks.yml` `pull_request_target` Actions event policy before hosted trusted tests; authorize any Vendor branch-rule changes separately after tests.
- Choose the Backend private-repository path: upgrade from Free to Pro/Team to enforce required checks, or retain Free and keep Backend release-next promotion blocked. The plan recommends the latter until the owner explicitly chooses an upgrade; a manual process is not technical enforcement.
- Decide whether and when to approve a Consumer security-only merge that may deploy to Vercel production `release-next`. Resolve the existing PR #7 and verify a rollback owner first.
- Confirm which Laravel Cloud application/environment is the intended Bazarify production service. Current read-only evidence shows the ecommerce `release-next` environment stopped and the running production app linked to a different repository.
- Separately authorize Brain main implementation and define its manual pre-push review/scan expectations while it remains a private Free repository.

The dependency order starts with **Brain canonical template delivery under separate owner authorization**, then **Vendor hosted pilot → Vendor authorized required-check setup → Backend/Brain enforcement decision and advisory implementation → Consumer only after production deployment approval**. Vendor is the proposed first repository for the hosted trusted-PR pilot. Exact sequencing may change after reviewer, GitHub plan, Cloud ownership and deployment decisions; no step authorizes a push, merge, scan or setting change by itself.

## Bootstrap and event-name status — 2026-12-28

Brain PR #1 is now merged at `0b2faa0133d036e6de02889459021f8e6cf54bd9`; its post-merge bounded push scan passed, and disposable hosted trusted-PR clean and synthetic-finding tests passed (with the finding blocked and redacted). Mobile's default branch also has a verified distinct-name trusted workflow and passed hosted clean/detection synthetic cases. Backend `main`, Consumer `release-next` and Vendor `main` still lack the workflow on their defaults; their passing feature-branch scans remain advisory. Current refs, run links and event names are recorded in the [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md#current-default-and-feature-branch-check-name-audit--2026-12-28).

The audit exposed a status-name collision on Brain: push and trusted PR executions both use `Gitleaks bounded range check`. Before any future required-check setup, give the single job distinct event-specific names (`Gitleaks Advisory Push` and `Gitleaks Trusted PR`) and verify emitted checks. This is proposed only; no workflow was changed. Also, Brain is private on GitHub Free, so even a naming correction cannot make its check enforceable as a required status under the current plan. No other default-branch workflow delivery, settings change, full-history scan, merge or deployment is authorized by this status note.
