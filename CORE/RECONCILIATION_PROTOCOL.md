# Reconciliation Protocol

Use reconciliation to detect repository drift between the governance workspace and sibling application repositories.

## When To Reconcile
- At the start of structural tasks
- After major architecture changes
- When updating invariants, behavior maps, or runbooks
- When repository layout or tooling changes are suspected

## Required Inputs
- `MEMORY/.memory-baseline`
- `last_commit.txt`
- Current workspace structure
- Current sibling repository structure
- Relevant manifests, entry points, and test/build tooling

## Required Output
- Update `RECONCILIATION/LAST_SCAN.md` with:
  - timestamp
  - repository structure summary
  - languages detected
  - frameworks detected
  - major modules detected

## Reconciliation Rule
- Reconciliation records observed reality. They do not replace invariants or incident history.
