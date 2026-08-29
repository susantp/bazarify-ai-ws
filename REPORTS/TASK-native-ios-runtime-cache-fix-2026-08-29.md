# Native iOS Runtime and Redis Cache Fix — 2026-08-29

## Problem statement

The iOS native runtime was blocked because the installed Xcode SDK had no
matching iOS Simulator destination. After the simulator was made available,
the native home screen exposed repeated 500 responses from the consumer home
routes.

## Confirmed facts

- The iOS 26.5 Simulator runtime was installed and a dedicated iPhone 17 Pro
  simulator was booted.
- The native app built successfully and rendered the real home screen.
- Backend `getHomeCategories` and `getJustForYouProducts` failed on the second
  request with an incomplete `Illuminate\\Database\\Eloquent\\Collection`.
- `config/cache.php` had `serializable_classes` set to `false` while
  `CachedQueryService` cached Eloquent collections.
- The consumer BFF proxied the same backend failures.

## Root cause analysis

The cache serializer was configured to disallow class restoration. The first
request wrote a serialized Eloquent collection, while a later worker read it
as `__PHP_Incomplete_Class` and failed at collection methods such as `count()`.
Reloading workers or clearing keys alone could not prevent the failure from
recurring.

## Affected modules

- Backend `Modules/Core/app/Services/CachedQueryService.php`
- Backend `Modules/Consumer/tests/Feature/Http/Controllers/Home/HomeCategoryControllerTest.php`
- Native iOS runtime and the consumer BFF home routes

## Solution strategy

Paginated query results are converted to transport-ready arrays before they
enter the cache. The paginator is reconstructed from arrays, avoiding PHP
object deserialization while preserving the JSON response shape. The
non-paginated object-returning helper bypasses caching when class restoration
is disabled. The global deserialization security boundary remains unchanged.

## Side effects

Paginated cache entries no longer contain live Eloquent objects. Existing
stale object entries must be removed or allowed to expire. The native app's
ignored local `.env` platform selection remains machine-local and was not
committed.

## Verification steps

- Containerized Pint: passed for both touched backend files.
- Targeted PHPStan: passed with no errors.
- Home-category feature test: 2 tests, 9 assertions passed, including the
  repeated-request regression.
- Backend categories and just-for-you routes: repeated requests returned 200.
- Consumer BFF categories and just-for-you routes: returned 200.
- Native iOS build: succeeded for iOS 26.5 Simulator.
- Native app: reached the real home screen with categories rendered.
- Metro after reload: no Axios 500 output; only the pre-existing
  `SafeAreaView` deprecation warning remained at that checkpoint.

## Delivery

Backend commit `ce3e687` was committed and pushed on
`product-authoring-pluggable-families/p7-commerce-contract-gate`.
