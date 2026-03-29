# Active Task

## Title
Order payment fee configuration and total alignment

## Status
Completed

## Scope
- analyze order/cart/payment total calculation from backend through consumer proxy and app
- move the current hard-coded payment fee into a DB-backed backend configuration path
- align backend, consumer, and app so payment fee comes from backend authority rather than app hardcodes
- keep payment-method configuration UI as explicit backlog, not part of this slice

## Reports
- `REPORTS/TASK-order-payment-fee-config-and-total-alignment-analysis.md`
- `REPORTS/TASK-order-payment-fee-config-and-total-alignment-implementation.md`
- `REPORTS/TASK-order-payment-fee-config-and-total-alignment-verification.md`
- `REPORTS/TASK-order-payment-fee-config-ui-backlog-note.md`
