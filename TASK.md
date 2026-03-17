# Active Task

## Title
Inventory cart and checkout availability prechecks

## Status
Completed

## Scope
- add reusable inventory availability checks for cart add/increment and checkout
- keep backend as the single stock authority while returning consumer-app-compatible error envelopes
- precheck cart mutations against variant available-to-sell semantics
- verify stock failures surface cleanly at the HTTP controller layer

## Reports
- `REPORTS/TASK-inventory-reservation-analysis.md`
- `REPORTS/TASK-inventory-reservation-roadmap.md`
- `REPORTS/TASK-inventory-cart-availability-analysis.md`
- `REPORTS/TASK-inventory-cart-availability-plan.md`
- `REPORTS/TASK-inventory-cart-availability-implementation.md`
- `REPORTS/TASK-inventory-cart-availability-verification.md`
- `REPORTS/TASK-inventory-cart-availability-cleanup.md`
