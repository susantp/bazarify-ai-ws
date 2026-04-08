# Task: Mobile Product Detail Variant Availability Completion Analysis

Date: 2026-04-09

## Confirmed Facts
- The backlog note identified the real gap correctly: product-detail variant `available_to_sell` was not canonical at the `consumer -> mobile` boundary.
- The missing source was backend consumer detail projection in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php`.
- `ProductService::show()` loaded variant `stock` and `available`, but omitted `Variant::ATTR_AVAILABLE_TO_SELL`.
- The consumer BFF route at `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/consumers/product/[slug]/route.ts` already validated and passed through the detail payload; it was not intentionally stripping the field.
- Consumer and Expo schemas still reflected the old uncertainty:
  - consumer variant schema did not require `available_to_sell`
  - Expo variant schema still marked `available_to_sell` optional
  - Expo detail UI still contained fallback logic (`?? 0`) that assumed the field might be absent

## Implementation Boundary
- Backend owns variant availability projection.
- Consumer owns schema validation for the proxied product-detail contract.
- Expo app owns rendering and interaction behavior against the canonical consumer contract.

## Verification Constraints
- Backend feature verification can run through the `frankenphp` container path.
- Consumer `bunx tsc --noEmit` is available locally.
- Expo app full `bunx tsc --noEmit` currently has unrelated pre-existing failures outside this slice, so app verification must be interpreted as targeted diff inspection plus known-global-typecheck caveat.
