# Active Task

## Title
Harden vendor product edit semantics

## Status
Completed

## Scope
- prevent edit mode from presenting unsupported category reassignment as a safe operation
- move persisted product and variant image removals into the edit save transaction instead of deleting immediately
- add explicit backend update support and regression coverage for save-bound image removals

## Reports
- `REPORTS/TASK-vendor-product-edit-robustness-cleanup-analysis.md`
- `REPORTS/TASK-vendor-product-edit-robustness-cleanup-plan.md`
- `REPORTS/TASK-vendor-product-edit-robustness-cleanup-implementation.md`
- `REPORTS/TASK-vendor-product-edit-robustness-cleanup-verification.md`
- `REPORTS/TASK-vendor-product-edit-robustness-cleanup-cleanup.md`
