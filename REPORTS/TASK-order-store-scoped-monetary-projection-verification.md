# Task: Order Store-Scoped Monetary Projection Alignment

## Focused Verification
- backend:
  - `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`
    - `1 passed (17 assertions)`
- vendor:
  - `bunx tsc --noEmit` passed
  - targeted ESLint on the touched order files only showed the existing `baseline-browser-mapping` warning

## Verified Outcomes
- vendor order index now returns and renders a store-scoped total instead of platform `grand_total`
- vendor order show now returns backend-projected store-scoped totals
- super-admin order show remains on full platform totals
- backend response normalizes `visible_grand_total` from minor-unit aggregate storage into major-unit contract output

## Important Note
- this slice hardens monetary projection semantics, not shipping-allocation semantics
- vendor-scoped shipping remains intentionally unprojected until item-level shipping attribution exists in persisted order data
