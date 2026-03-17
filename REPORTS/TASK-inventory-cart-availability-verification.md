# Inventory Cart And Checkout Availability Verification

## Commands
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/Consumer/tests/Feature/Http/Controllers/Cart/CartInventoryAvailabilityTest.php --compact'`
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/Consumer/tests/Feature/Http/Controllers/Order/PlaceControllerInventoryTest.php --compact'`
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/OrderManagement/tests/Unit/Services/CreatorInventoryReservationTest.php --compact'`

## Results
- `CartInventoryAvailabilityTest.php` passed: `2 passed (6 assertions)`
- `PlaceControllerInventoryTest.php` passed: `1 passed (3 assertions)`
- `CreatorInventoryReservationTest.php` passed: `2 passed (9 assertions)`
