# Memory Change Log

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
