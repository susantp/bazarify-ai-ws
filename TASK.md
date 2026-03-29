# Active Task

## Title
Legacy order grand total remediation

## Status
Completed

## Scope
- analyze whether historical order rows still carry pre-fix payment-fee/grand-total drift
- add a guarded backend remediation path for legacy rows whose persisted grand total no longer matches stored monetary components
- verify the command against focused tests and the live dev dataset
- record the remediation outcome in the brain

## Reports
- `REPORTS/TASK-order-grand-total-legacy-remediation-analysis.md`
- `REPORTS/TASK-order-grand-total-legacy-remediation-implementation.md`
- `REPORTS/TASK-order-grand-total-legacy-remediation-verification.md`
