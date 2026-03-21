# Order List Summary Contract Fix

## Analysis
- Vendor `/orders` was failing in `actionGetOrders` because the parsed schema still treated list rows like detail payloads.
- The summary-list drift had three concrete problems:
  - list schema still required `items`
  - list schema still required `shipping_total`
  - list schema assumed a stricter `buyer` object than the index contract guarantees
- Backend order index also was not selecting all fields the list UI renders, especially `payment_method`, `shipping_total`, `item_count`, and `item_quantity`.

## Implementation
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/schemas/orderSchema.ts` so `OrderListItemSchema` matches a summary contract:
  - no required `items`
  - optional `shipping_total`
  - optional `payment_method`
  - optional `item_count` / `item_quantity`
  - nullable/optional buyer summary
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/order/OrdersServerTable.tsx` to stop falling back to `record.items.length` on list rows.
- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderController.php` so the index select includes the list fields the UI actually renders.

## Verification
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php --compact'`
  - `1 passed (11 assertions)`
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`
- targeted ESLint passed on the touched order files, with only the existing `baseline-browser-mapping` warning

## Rule Reinforced
- List payloads should stay summary-shaped.
- Detail-only relations or heavy nested fields must not be required by list schemas unless the backend index explicitly owns and returns them.
