# Legacy Order Grand Total Remediation Verification

## Focused Test
- backend:
  - `Modules/OrderManagement/tests/Feature/BackfillOrderGrandTotalsCommandTest.php`
- result:
  - `2 passed (13 assertions)`

## Live Dev Dataset
- first dry-run:
  - `Inspected orders: 62`
  - `Mismatched orders: 2`
  - `Updated orders: 2`
  - `Skipped malformed orders: 0`
  - `Transaction: rolled_back`

- committed run:
  - `Inspected orders: 62`
  - `Mismatched orders: 2`
  - `Updated orders: 2`
  - `Skipped malformed orders: 0`
  - `Transaction: committed`

- post-remediation dry-run:
  - `Inspected orders: 62`
  - `Mismatched orders: 0`
  - `Updated orders: 0`
  - `Skipped malformed orders: 0`
  - `Transaction: rolled_back`

## Sample Corrected Orders
- `ORD-20260125-233029-723eacb3`
  - before: `sub_total 111`, `payment_fee 10`, `grand_total 111`
  - after: `grand_total 121`
- `ORD-20260218-014827-eff5f6ad`
  - before: `sub_total 198`, `payment_fee 10`, `grand_total 198`
  - after: `grand_total 208`
