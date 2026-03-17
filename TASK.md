# Active Task

## Title
Inventory checkout summary alignment

## Status
Completed

## Scope
- reuse backend-derived cart inventory snapshot on checkout and payment screens
- block checkout continuation when the cart contains unavailable items
- surface low-stock and out-of-stock state in checkout summary lines
- keep the slice aligned with the existing backend/proxy contract instead of inventing a new one

## Reports
- `REPORTS/TASK-inventory-checkout-summary-alignment-analysis.md`
- `REPORTS/TASK-inventory-checkout-summary-alignment-implementation.md`
- `REPORTS/TASK-inventory-checkout-summary-alignment-verification.md`
- `REPORTS/TASK-inventory-checkout-summary-alignment-cleanup.md`
