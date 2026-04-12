# Active Task

## Title
Fix consumer variant available_to_sell projection

## Status
Completed

## Scope
- remove the invalid SQL selection of `Variant::ATTR_AVAILABLE_TO_SELL` from the consumer product detail query
- keep `available_to_sell` present through normal Eloquent appended serialization instead of fake column selection
- record the actual code fix and verification limitation for this slice

## Reports
- `REPORTS/TASK-consumer-variant-available-to-sell-projection-fix-analysis.md`
- `REPORTS/TASK-consumer-variant-available-to-sell-projection-fix-plan.md`
- `REPORTS/TASK-consumer-variant-available-to-sell-projection-fix-implementation.md`
- `REPORTS/TASK-consumer-variant-available-to-sell-projection-fix-verification.md`
- `REPORTS/TASK-consumer-variant-available-to-sell-projection-fix-cleanup.md`
