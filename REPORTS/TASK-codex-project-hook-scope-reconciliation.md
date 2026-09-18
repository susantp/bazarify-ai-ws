# Codex Project Hook Scope Reconciliation

## Problem Statement

The original Bazarify Codex context registration was user-wide. It needed to be
scoped to Bazarify so other projects such as `elegance-ai-ws` would not receive
Bazarify context. The project hook had been committed, but Brain documentation
still described the retired user-wide setup and lacked a live Desktop result.

## Confirmed Facts

- Brain is the Git root at `/Users/apache/techbizz/bazzarify/brain`.
- The project hook is `.codex/hooks.json`, committed and pushed on Brain `main`
  as `b9ec553`.
- No `~/.codex/hooks.json` or `~/.codex/hooks/` directory remains. Unrelated
  `~/.codex/config.toml` settings remain; Codex added per-definition trust
  hashes under `[hooks.state]`.
- CLI hook review found one project `SessionStart` hook and one project
  `SubagentStart` hook. After review, both showed trusted and active.
- A fresh Codex Desktop task on the Brain project returned:
  “Bazarify workspace detected. Current repository role: brain.”
- `backend`, `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, and
  `bazzarify-docker` are independent Git roots. The Brain repo's project hook
  does not automatically register in those projects.

## Assumptions

- The requested isolation target is the Brain Codex project, while independent
  sibling project registrations are a separate scope decision.
- The shared Python handler remains the source of behavior; this slice changes
  Brain documentation and current-state evidence, not hook implementation.

## Root Cause Analysis

The initial setup treated Codex user-level hooks as the baseline and documented
that registration as covering the Bazarify ecosystem. That conflicted with the
user's project-isolation requirement. Moving the registration into the Brain
repo fixed leakage for unrelated projects but narrowed automatic coverage to
the Brain Git root; the previous runbook and reports were not reconciled.

## Affected Modules

- `RUNBOOKS/agent-context-hooks.md`
- `MEMORY/change-log.md`
- `MEMORY/ACTIVE_CONTEXT.md`
- `REPORTS/TASK-agent-context-hooks-implementation.md`
- `REPORTS/TASK-agent-context-hooks-verification.md`
- `.codex/hooks.json` (already committed as `b9ec553`; no change in this slice)

## Solution Strategy

- Make the runbook describe the verified Brain project-local setup, trust flow,
  and independent-sibling boundary.
- Append a dated change-log correction without erasing the historical record of
  the original user-wide rollout.
- Add follow-up evidence to the original hook reports and preserve the known
  unverified SubagentStart Desktop event.

## Side Effects

- Brain documentation now explicitly limits the current project hook to the
  Brain Git root. Opening a code sibling as an independent Codex project will
  not automatically load this hook until that sibling is configured.
- Codex's user config contains the trusted hashes for the two Brain project
  hook definitions; it contains no user-wide Bazarify hook registration.

## Verification Steps and Results

- Reviewed `~/.codex/config.toml` hook state: both exact Brain project hook
  definitions have persisted trust hashes.
- Reviewed the CLI hook screen: `SessionStart` and `SubagentStart` each showed
  one installed, one active, and zero needing review.
- Desktop SessionStart passed in a new Brain project task using the exact
  injected phrase above.
- Desktop SubagentStart delivery remains unverified.
- Documentation links and claims were checked against the current project
  config and `CORE/SOURCE_OF_TRUTH.md`.
- `git diff --check` passed; `.codex/hooks.json` parses as JSON; the new
  changelog heading appears exactly once.
- Residue cleanup passed: no new code symbols, aliases, placeholders, or
  unowned TODO/FIXME items were added. The standalone reconciliation report is
  accurately named, and the existing hook implementation/verification reports
  remain paired.
