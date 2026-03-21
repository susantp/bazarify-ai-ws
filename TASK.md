# Active Task

## Title
Order list summary contract fix

## Status
Completed

## Scope
- repair the `/orders` runtime contract mismatch between backend summary rows and vendor list schema
- keep order list payloads summary-shaped instead of requiring detail payload fields like `items`
- align backend index select fields with the list UI columns it actually renders

## Reports
- `REPORTS/TASK-order-list-summary-contract-fix.md`
