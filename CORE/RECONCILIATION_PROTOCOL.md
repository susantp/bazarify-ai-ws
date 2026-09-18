# Reconciliation Protocol

Use reconciliation to detect repository drift between the governance workspace and sibling application repositories. When the user says `calibrate`, this protocol is the execution procedure behind the binding rule in `CORE/DIRECTIVES.md`.

## When To Reconcile
- At the start of structural tasks
- After major architecture changes
- When updating invariants, behavior maps, or runbooks
- When repository layout or tooling changes are suspected
- When the user says `calibrate`
- Before making current-state claims from brain reports after sibling repositories may have changed

## Required Inputs
- `MEMORY/.memory-baseline`
- Current workspace (brain) structure
- `CORE/SOURCE_OF_TRUTH.md` for sibling identity and role
- Current sibling repository evidence for the routed work surface
- Relevant manifests, entry points, tests, contracts, branches, pull requests, and task reports when they materially affect authority

## Evidence Refresh By Execution Context

### Connected GitHub / Chat Mode

A chat agent with connected GitHub access does not need a local `git pull` merely to make current-state observations. Refresh the routed sibling set from upstream directly:

1. Confirm the repository identity and configured/default branch.
2. Inspect the latest upstream commits for the relevant branch or branches.
3. Inspect active release/story/feature branches or open pull requests when the task context points to them.
4. Re-read brain files or sibling files that changed since the previous calibration when those changes affect the current claim.
5. Do not scan unrelated siblings or every branch by default; route first, expand with evidence.

### Local Codex / Local Agent Mode

When operating on local clones, refresh the relevant local repositories before edits or commits:

1. Inspect `git status`, current branch, configured remotes, and upstream tracking state.
2. Fetch the remote before deciding the local checkout is current.
3. Preserve dirty/uncommitted work; never discard or overwrite it to make the tree match remote.
4. Reconcile divergence using the repository's branch/task intent and normal Git policy; fast-forward/pull/rebase only when safe for that state.
5. Re-read brain or sibling files that changed through the refresh before planning or editing.

A local working tree can legitimately be ahead of, behind, or intentionally divergent from a default branch. Refreshing evidence is required; forcing every checkout onto the newest default-branch commit is not.

## Authority Resolution

Calibration is not a timestamp contest. After refreshing evidence, determine what is authoritative for the specific claim using the conflict hierarchy in `CORE/SOURCE_OF_TRUTH.md` plus repository/task evidence.

Consider together:
- the active user request and active task/report context
- sibling/domain ownership from `CORE/SOURCE_OF_TRUTH.md`
- branch purpose: default, release, story, phase, hotfix, or intentionally preserved branch
- merged vs unmerged state and commit parentage
- whether work is complete, partial, experimental, superseded, or deliberately held behind a gate
- current code at the branch that actually owns the task
- public/runtime contracts and producer/consumer parity
- tests, runtime evidence, migrations, deployment state, and operational verification when relevant
- durable brain invariants and confirmed architecture boundaries

Do **not** assume any of the following automatically wins:
- the newest commit by timestamp
- the default branch
- the most recently edited report
- a historical verification report
- a repository name or generic framework convention

When evidence conflicts, prefer the authority that actually owns the behavior and is valid for the current task state. If the conflict cannot be resolved from evidence, keep it explicit instead of guessing.

## Calibration Status Vocabulary

Use these labels when they make the reconciliation clearer:

- `CONFIRMED` — brain claim and relevant current evidence agree.
- `IN PROGRESS` — current implementation exists but is intentionally incomplete or not yet integrated.
- `DRIFT` — brain claim and current authoritative evidence disagree.
- `HISTORICAL` — evidence was valid for an earlier state but is no longer current authority.
- `UNKNOWN` — available evidence is insufficient; do not infer.

For architecture-heavy investigations, it is also useful to separate `BRAIN CLAIM` from `CURRENT CODE` before assigning one of the statuses above.

## Required Output

For a full reconciliation scan, update `RECONCILIATION/LAST_SCAN.md` with:
- timestamp
- execution context used for refresh
- repository/ref structure summary
- languages/frameworks/modules that materially changed
- for each sibling claim: observed ref/evidence and calibration status
- unresolved drift or unknowns

For task-scoped calibration, record the same evidence in the active task report instead of expanding `LAST_SCAN.md` unnecessarily.

## Reconciliation Rule
- Reconciliation records observed reality when sibling evidence is reachable through the current execution context.
- When canonical local sibling roots from `CORE/SOURCE_OF_TRUTH.md` are unavailable but connected upstream access exists, use upstream evidence and state that the observation is upstream rather than local-runtime evidence.
- When neither local nor connected upstream evidence is reachable, record identity/framework claims as **carried-forward/unverified** — do not invent substitute paths or present unreachable claims as freshly observed.
- Reconciliation records do not replace invariants, source-of-truth ownership, active task state, or incident history.
