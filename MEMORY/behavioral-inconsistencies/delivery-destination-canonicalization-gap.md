# Behavioral Inconsistency Report: Delivery Destination Canonicalization Gap

Date: 2026-02-17  
Status: Documented (no code changes applied)  
Scope: `mobile -> consumer -> api` order placement and saved address domain

## Summary
The system currently has no canonical backend delivery destination model. Order placement accepts a generic `shipping_information` array and persists it as-is, making destination identity dependent on caller payload shape rather than backend normalization.

This conflicts with the target invariant that delivery destination identity should be canonicalized in core API and independent of input mode (saved address, typed, map).

## Current Behavior (Observed)

### 1) Order placement input is unstructured
- `PlaceOrderRequest` only validates `shipping_information` as required array.
- No mode-specific validation and no normalization contract.
- File: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Order/PlaceOrderRequest.php`

### 2) Core API persists whatever `shipping_information` receives
- `PlaceController` forwards raw `shipping_information` to order creator.
- `Creator` writes `shipping_information` directly into order create payload.
- Files:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Order/PlaceController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`

### 3) Orders snapshot destination in `orders.shipping_information` JSON
- `orders` table already has `shipping_information` JSONB.
- Order model casts it as JSON and treats it as persisted snapshot data.
- Files:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_002222_create_orders_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/Order.php`

### 4) Saved addresses use a legacy shape
- `user_addresses` currently stores: `street`, `city`, `state`, `country`, `zip`, `phone`, `is_default`.
- Missing canonical destination fields (`recipient_name`, `address_line`, `locality`, `region` standardization, `postal_code`, lat/lng/place_id/label/note, etc.).
- Files:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/database/migrations/2025_05_04_065000_create_user_addresses_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Models/UserAddress.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Profile/StoreAddressRequest.php`

### 5) `order_addresses` exists but is effectively unused
- Migration creates `order_addresses` with only `id` and timestamps.
- Model has no fillables/relations used in order creation flow.
- Files:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_010425_create_order_addresses_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderAddress.php`

## Why This Is A Problem
- Destination identity depends on caller-specific payload shape.
- No backend authority to normalize three input modes into one canonical representation.
- Saved addresses and order snapshots are schema-divergent and not explicitly interoperable.
- Increases risk of inconsistent delivery records and downstream fulfillment ambiguity.

## Target Behavioral Contract (Needed)
Core API must canonicalize all order destination inputs to one structure before persistence:
- `recipient_name`
- `phone`
- `address_line`
- `locality`
- `city`
- `region`
- `country`
- `postal_code`
- `latitude` nullable
- `longitude` nullable
- `place_id` nullable
- `label` nullable
- `note` nullable

Input mode must not affect persisted destination identity.

## Constraints To Preserve
- Keep response envelope unchanged.
- Keep request graph unchanged (`mobile -> consumer -> api`).
- No backend external geocoding calls.
- Prefer evolving existing tables/models over parallel entities.
- Order destination must remain immutable snapshot.

## Recommended Next Task Scope (For Fine-Tuned TASK.md)
1. Define backend canonical `DeliveryDestination` data/value object.
2. Add a normalizer in core API for 3 input modes:
   - saved address (`saved_address_id`)
   - typed address (fields + optional `place_id`)
   - map mode (lat/lng + display address text)
3. Evolve `user_addresses` additively to support canonical fields (backward compatible).
4. Update place-order request validation to mode-aware rules and normalized output.
5. Persist normalized destination snapshot into `orders.shipping_information`.
6. Add tests proving all three modes produce identical canonical destination shape.
7. Add memory invariant:
   - "When extending core API persistence, evolve existing Laravel domain models and tables instead of creating parallel entities unless the domain truly does not exist."

## Implementation Readiness
This report captures the concrete gap, current file anchors, and minimal-safe evolution path. A follow-up fine-tuned `TASK.md` can proceed directly to implementation without re-discovery.
