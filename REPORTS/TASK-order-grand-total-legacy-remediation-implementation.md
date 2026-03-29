# Legacy Order Grand Total Remediation Implementation

## Backend
- added one-time command:
  - `order:backfill-grand-totals`
- file:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Console/BackfillOrderGrandTotals.php`

## Behavior
- iterates orders with persisted money fields only
- normalizes raw stored minor-unit values instead of using casted floats for comparison
- skips malformed rows or negative computed totals
- updates only mismatched `grand_total`
- supports `--dry-run`

## Wiring
- registered the command in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Providers/OrderManagementServiceProvider.php`

## Tests
- added focused command coverage in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Feature/BackfillOrderGrandTotalsCommandTest.php`
- tested both:
  - dry-run leaves legacy rows unchanged
  - committed run fixes only mismatched rows and leaves already-correct rows intact
