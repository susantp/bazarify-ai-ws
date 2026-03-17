# Inventory Reservation During Order Creation Verification

## Intended Checks
- focused creator test still persists destination correctly with variant-backed order creation
- reservation rows are created during successful order placement
- oversell rejects and rolls back both order and reservation writes

## Commands
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php --compact'`
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php --compact'`
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderItemFulfillmentTest.php --compact'`

## Results
- `CreatorDeliveryDestinationPersistenceTest.php` passed: `1 passed (3 assertions)`
- `CreatorInventoryReservationTest.php` passed: `2 passed (9 assertions)`
- `OrderItemFulfillmentTest.php` passed: `1 passed (4 assertions)`
