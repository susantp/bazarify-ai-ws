# Consumer Home Categories Backend Fix

## Analysis
- Consumer `GET /api/v1/consumers/home/getHomeCategories` was failing with a backend 500.
- Root cause was in backend consumer category-feed services:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/HomeService.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/VendorService.php`
- Both services queried `Category::class` but still eager-loaded product-only relations copied from product feeds:
  - `Product::RELATION_IMAGES`
  - `Product::RELATION_VARIANTS`
- Categories do have images through `HasImages`, but they do not have product-variant relations.

## Implementation
- Replaced the mistaken product relation eager loads with the real category images relation:
  - `Category::RELATION_IMAGES`
- Removed the unnecessary category-feed attempt to load product variant data.
- Added focused consumer coverage in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/tests/Feature/Http/Controllers/Home/HomeCategoryControllerTest.php`
- The new test covers both:
  - home categories feed
  - vendor categories feed

## Verification
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan test Modules/Consumer/tests/Feature/Http/Controllers/Home/HomeCategoryControllerTest.php --compact'`
  - `2 passed (6 assertions)`
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-consumer`

## Rule Reinforced
- Category summary feeds must stay category-shaped.
- Do not copy product-feed eager loads into category queries unless the category model actually owns those relations.
