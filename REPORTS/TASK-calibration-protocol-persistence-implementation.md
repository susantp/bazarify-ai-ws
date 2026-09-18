# Task Implementation

## Title
Adaptive calibration workflow persistence

## Problem Statement
The Bazarify brain had a reconciliation protocol for local sibling reachability, but it did not encode the user-level `calibrate` command, connected-GitHub/chat execution, or the requirement to resolve authority contextually instead of treating the newest commit, default branch, or latest report as automatically current truth.

## Context Route Used
- Route: `brain-governance`
- Subroute: `reconciliation`
- Mode: `APPLY`
- Template: `TEMPLATES/APPLY.md`

## Confirmed Facts
- `bazarify-ai-ws` is the operational brain for the Bazarify ecosystem.
- Binding obligations belong only in `CORE/DIRECTIVES.md`.
- Sibling identity and roles belong only in `CORE/SOURCE_OF_TRUTH.md`.
- The existing `CORE/RECONCILIATION_PROTOCOL.md` described local-machine reachability but did not distinguish connected upstream access from local clone synchronization.
- Current upstream `main` was `5b4ff19967789c636742aaf70de69032c99a4ad9` at the final pre-write check, and there were no open pull requests in the brain repository.
- The user explicitly defined `calibrate` to include refreshing upstream evidence before reasoning, while also rejecting a static “latest commit always wins” interpretation.
- The user explicitly distinguished ChatGPT/connected-GitHub execution from local Codex execution: connected chat may inspect/write upstream directly, while local Codex should fetch and reconcile local clones before edits/commits.

## Assumptions
- Calibration should remain route-scoped; it must not force a blind scan of every sibling or every branch.
- Runtime observations, tests, contracts, branch purpose, merge state, and domain ownership may be stronger evidence for a particular claim than commit recency alone.

## Root Cause Analysis
The prior reconciliation model conflated “reachable on this machine” with “available evidence.” That works for a local workspace but is incomplete for connected chat agents. It also lacked an explicit authority-resolution step, which allowed two opposite failure modes: reasoning from stale brain/report snapshots, or overcorrecting by assuming the newest/default-branch code always supersedes active story/phase work.

## Affected Modules
- `CORE/DIRECTIVES.md`
- `CORE/RECONCILIATION_PROTOCOL.md`
- `MEMORY/DO_NOT_REPEAT.md`
- this report

No application sibling source code is changed.

## Solution Strategy
1. Add one binding `calibrate` directive in `CORE/DIRECTIVES.md`.
2. Expand `CORE/RECONCILIATION_PROTOCOL.md` with execution-context-specific refresh procedures for connected GitHub/chat and local Codex/local-agent operation.
3. Add contextual authority resolution using task/branch intent, merge state, ownership, code, contracts, tests, runtime evidence, and explicit in-progress state.
4. Add a small status vocabulary (`CONFIRMED`, `IN PROGRESS`, `DRIFT`, `HISTORICAL`, `UNKNOWN`) so unresolved state is reported instead of guessed.
5. Record the observed failure pattern as `M-19` in `MEMORY/DO_NOT_REPEAT.md`, pointing back to the authoritative directive/protocol rather than creating a second rule body.

## Side Effects
- A `calibrate` request may inspect more than the default branch when task evidence points to release/story/phase/PR state.
- Calibration remains selective: unrelated siblings and branches are not loaded merely because they exist.
- Local dirty work is preserved rather than overwritten during refresh.
- Connected chat observations are identified as upstream observations and are not misrepresented as local-runtime evidence.

## Verification Steps
- Loaded the mandatory kernel and `brain-governance` route map before drafting.
- Confirmed the canonical sibling roles from `CORE/SOURCE_OF_TRUTH.md`.
- Confirmed current upstream brain `main` and checked that no open PR was competing with this governance edit.
- Verified the binding obligation exists only in `CORE/DIRECTIVES.md`; the reconciliation file supplies procedure and the mistake ledger points to the authoritative rule.
- Verified the protocol explicitly rejects “newest commit/default branch/latest report automatically wins.”
- Verified both execution modes are represented: connected-GitHub/chat and local Codex/local agent.
- After commit, re-fetch the changed files and commit metadata to confirm the atomic tree contains exactly the intended brain changes.

## Residual Follow-up
`MEMORY/change-log.md` is intentionally not rewritten through the connected GitHub contents path in this slice because it is a large historical file and the connector exposes only whole-file replacement for mutation. Replacing it from a truncated/partially reconstructed payload would create a larger integrity risk than omitting the append. The authoritative workflow rule, execution protocol, mistake ledger, and this task evidence are persisted here; a later local closeout can append the history entry without rewriting existing history.

## Final Status
Implementation prepared as one focused brain-governance commit. No application runtime behavior is changed.
