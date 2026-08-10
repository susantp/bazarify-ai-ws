# Domain
API Contracts And Canonicalization

## Summary
Backend contracts are authoritative. Frontends and BFF layers must mirror backend DTO and envelope semantics, while backend services normalize caller-specific payloads into canonical domain representations before persistence or equality checks.

## Architectural Invariant
- Backend DTO, request validation, and controller behavior are canonical for contracts.
- Response envelopes preserve `data` and `metaData` semantics end-to-end.
- Domain identity must not depend on caller-specific field shape when multiple input variants exist.
- When a domain already exists, evolve its current models and tables instead of creating parallel entities.

## Common Failure Modes
- Duplicate logical records when equality compares one DTO shape but add/update paths provide another.
- Order destination behavior depending on raw payload shape instead of backend normalization.
- Contract drift between backend DTOs and consumer/vendor/mobile schemas.
- Treating transport payloads as business data before normalization.
- Treating canonical envelope presence as failure presence when `metaData` exists on both happy and sad paths.

## Affected Repositories Or Modules
- `backend` sibling (`/Users/apache/techbizz/bazzarify-docker/src/backend`)
  - `Modules/Consumer/**`
  - `Modules/OrderManagement/**`
  - `app/DTOs/**`
- `bazzarify-consumer`
  - `src/app/api/v1/**`
  - `src/modules/core/schemas/**`
- `bazzarify-app`
  - consumer-facing request payload emitters

## Implementation Anchors
- Response envelope:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/schemas/ApiResponseSchema.ts`
- Cart identity:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/StoreCartItemRequest.php`
- Delivery destination normalization:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/DeliveryDestinationNormalizer.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Order/PlaceOrderRequest.php`

## Source References
- `MEMORY/behavioral-inconsistencies/cart-line-identity-variant-duplication.md`
- `MEMORY/behavioral-inconsistencies/delivery-destination-canonicalization-gap.md`
- `MEMORY/behavioral-inconsistencies/transport-boundary-missing-root-cause.md`
- `REPORTS/TASK-remote-error-contract-clarification-implementation.md`
- `MAP/behavior-map.md`
- `KNOWLEDGE/INVARIANTS.md`
- `MAP/behavior-map.md`
