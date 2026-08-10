# Reconciliation Protocol

Use reconciliation to detect repository drift between the governance workspace and sibling application repositories.

## When To Reconcile
- At the start of structural tasks
- After major architecture changes
- When updating invariants, behavior maps, or runbooks
- When repository layout or tooling changes are suspected

## Required Inputs
- `MEMORY/.memory-baseline`
- Current workspace (brain) structure
- Current sibling repository structure **when those paths are reachable on this machine**
- Relevant manifests, entry points, and test/build tooling when reachable

## Required Output
- Update `RECONCILIATION/LAST_SCAN.md` with:
  - timestamp
  - repository structure summary
  - languages detected
  - frameworks detected
  - major modules detected
  - for each sibling claim: `observed` | `carried-forward/unverified` when the absolute path is not accessible here

## Reconciliation Rule
- Reconciliation records observed reality when siblings are reachable.
- When sibling roots from `CORE/SOURCE_OF_TRUTH.md` are not present on the current machine, record identity/framework claims as **carried-forward/unverified** — do not invent local substitute paths, and do not present unreachable claims as freshly observed.
- Reconciliation records do not replace invariants or incident history.
