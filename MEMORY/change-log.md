# Memory Change Log

## 2026-02-17
- Implemented mobile AuthGuard route-scoped guest redirect to prevent profile preemption of account address-create navigation from cart/order flow:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Updated behavior anchors and auth invariants for guard segment-scoping rule.

## 2026-02-16
- Initialized workspace memory baseline in INIT MODE.
- Added behavior anchors for response envelope, auth authority, route namespaces, and communication paths.
- Added architecture invariants and drift-sensitive risk anchors.
- Added behavior map classification for auth, consumer, vendor, envelope, and communication graph scopes.
- Recorded baseline commits for consumer, vendor, api, mobile, infra, and local memory workspace status.
- Added behavioral inconsistency report for variant cart line duplication with root-cause trace and deterministic fix target:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/cart-line-identity-variant-duplication.md`
- Implemented canonical variant UUID extraction in cart merge lookup and added regression tests:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CartMergeIdentityTest.php`
- Updated memory anchor for cart merge identity invariant across DTO shapes.
- Added container command runbook anchor for backend test/format execution via `docker compose ... exec frankenphp ...`.
- Added Bun command runbook anchor for `consumer` and `vendor` repositories.
- Extended Bun command runbook anchor to include `app` (`mobile`) repository.
- Added backend runtime note: core API runs on FrankenPHP Octane and requires containerized `php artisan octane:reload` after backend PHP/config changes.
- Documented delivery destination canonicalization gap and implementation-ready scope for follow-up fine-tuned task:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/delivery-destination-canonicalization-gap.md`
- Implemented canonical delivery destination normalization and dual persistence (operational relational + immutable snapshot):
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/DeliveryDestinationNormalizer.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderAddress.php`
- Added additive schema evolution for canonical destination fields:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/database/migrations/2026_02_17_001000_add_canonical_destination_columns_to_user_addresses_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_02_17_001100_add_operational_destination_columns_to_order_addresses_table.php`
- Added delivery destination regression/unit tests:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/DeliveryDestinationNormalizerTest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php`
- Updated memory invariants for destination canonicalization and persistence-evolution policy.
- Documented mobile navigation inconsistency for address-create redirect to profile from cart/order flow with exact auth-guard branch trace:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/address-create-redirect-to-profile-from-cart-flow.md`
