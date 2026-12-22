# CB-03A2 Gitleaks rollout — implementation plan

## Problem statement

Implement the approved Gitleaks policy across Brain, Backend, Vendor, Consumer and Mobile without exposing findings, suppressing unresolved issues, or conflating source scanning with credential incident closure.

## Current execution status (2026-12-22)

Implementation and evidence are in the [implementation report](TASK-closed-beta-cb-03a2-gitleaks-implementation.md) and [verification report](TASK-closed-beta-cb-03a2-gitleaks-verification.md). The five uncommitted local branches add 1,000-commit-bounded push and PR ranges, fail closed on absent/incomplete history, and use a default-branch trusted scanner/config for the PR data checkout. Actual pre-commit and range synthetic tests passed for all five repositories. No real repository/history scans, hosted runs, settings changes or pushes occurred.

The trusted PR workflow is not present on any current origin/main, so it is not active until separately delivered there. The push workflow is branch-authored and advisory. GitHub Free supports required branch protections for public repositories; private repositories require a paid plan. Repo visibility and Actions policies were not checked. Do not claim hosted or merge enforcement.

## Confirmed facts

Policy is approved as recorded in the [CB-03A analysis](TASK-closed-beta-cb-03a-credential-logging-analysis.md) and the [CB-03A2 analysis](TASK-closed-beta-cb-03a2-gitleaks-analysis.md). CB-03A1 source remediation is pushed, while owner incident assessment is still open. Existing tracked scanner coverage is not established in Brain or the four application repos. Resolve roots and reconcile all branches at implementation time. At planning time the version was unselected. The follow-on implementation selected Gitleaks 8.30.1 after synthetic verification; it remains local and is not enforced by GitHub branch protection.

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

The local implementation phase has added the pinned scanner, configs, wrappers, disposable-fixture-tested pre-commit definitions and workflows to five uncommitted isolated worktrees. No hook was installed in a configured checkout, no hosted workflow ran, and no required check or branch protection was configured or verified. The planned hosted and full-history rollout remains incomplete.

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
