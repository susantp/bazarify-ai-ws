# Behavioral Inconsistency Report: Cart Line Identity Mismatch For Variant Adds

Date: 2026-02-16  
Scope: `consumer -> api` add-to-cart flow (`POST /api/v1/consumers/cart/items`)  
Status: Confirmed root cause

## Executive Diagnosis
Variant products duplicate on repeated add because the add path builds a `CartItemData` object with `variant_attributes`, but cart merge lookup (`Cart::indexOf`) reads `variant_attrs.uuid` from the incoming object. For `CartItemData`, that lookup resolves to `null`, so variant lines never match and are always appended.

Simple products merge because both existing and incoming variant UUIDs resolve to `null`, which accidentally satisfies the current equality check.

## End-To-End Trace (Add Path)
1. Consumer BFF forwards add request to backend cart endpoint:
   - `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/consumers/cart/items/route.ts`
2. Backend add controller executes atomic cart mutation:
   - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Controllers/Cart/AddLineItemController.php:22`
   - Calls `$cart->addOrIncrement($dto)` at `:34`
3. Request payload is converted to `CartItemData`:
   - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/StoreCartItemRequest.php:66`
   - Variant is stored in property `variant_attributes` at `:76`
4. Merge decision is done in cart service:
   - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:66`
   - `indexOf()` criteria at `:80`
5. Persistence is Redis whole-cart JSON write (no row-level upsert):
   - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart/RedisCart.php:35`

## Required Questions Answered

### 1) How cart line identity is determined
There are two identity mechanisms:
- Merge identity (used to decide update vs append):
  - `Cart::indexOf()` compares `product uuid` + `variant uuid` extraction from incoming object.
  - File: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:78`
- Display/removal identity (`line_id`):
  - Generated as HMAC(product_uuid + ':' + variant_uuid_or_null).
  - Files:
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Cart/CartItemData.php:79`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/CartLineId.php:16`

### 2) What fields are used for line matching
Current match predicate in `Cart::indexOf()`:
- `existing_item.uuid === incoming.uuid`
- `existing_item.variant_attributes?->uuid === data_get(incoming, 'variant_attrs.uuid')`
- File: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:80`

Notably, `line_id` is **not** used in add/increment merge lookup.

### 3) Why simple products merge correctly
For simple products:
- Existing line variant UUID is `null`.
- Incoming add payload has no variant, so `data_get(incoming, 'variant_attrs.uuid')` also resolves to `null`.
- Equality passes (`null === null`), so existing line quantity increments.
- Files:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:80`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:98`

### 4) Why variant products insert duplicates
For variant products on add:
- Incoming object type is `CartItemData` with property `variant_attributes`.
- `indexOf()` reads `variant_attrs.uuid` (different property name).
- On `CartItemData`, `data_get(incoming, 'variant_attrs.uuid')` becomes `null`.
- Existing variant UUID is non-null, so comparison fails.
- `addOrIncrement()` treats as missing and appends a new line.

Evidence:
- Incoming add DTO uses `variant_attributes`:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/StoreCartItemRequest.php:76`
- Merge lookup reads `variant_attrs.uuid`:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:80`
- Append path executes when no match:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:69`

### 5) Where select/update criteria diverge
Divergence is type/path-dependent:
- Add path (`StoreCartItemRequest -> CartItemData`) provides `variant_attributes`.
- Increment/decrement path (`IncrementCartItemRequest/DecrementCartItemRequest -> CartItemToUpdateData`) provides `variant_attrs`.

`Cart::indexOf()` is written to one key shape (`variant_attrs.uuid`) while accepting both DTO types.

Files:
- Add DTO shape: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Http/Requests/Cart/StoreCartItemRequest.php:76`
- Update DTO shape: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Cart/CartItemToUpdateData.php:16`
- Unified lookup with mismatched accessor: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:80`

### 6) Whether database constraints allow duplicate logical lines
Yes, duplicates are allowed by design in current cart persistence because cart lines are not DB rows:
- Cart is persisted as a Redis JSON blob per user key.
- No SQL unique index or upsert constraint is involved in cart mutation.

File:
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart/RedisCart.php:35`

Related note: `order_items` DB table constraints do not govern active cart line uniqueness.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2025_08_27_010311_create_order_items_table.php`

### 7) Whether `variant_attrs` participates in equality comparison
Yes, it is explicitly part of equality logic in `Cart::indexOf()`, but only via `data_get(incoming, 'variant_attrs.uuid')`.
- File: `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php:80`

Therefore participation exists, but is ineffective for add DTOs because of key mismatch (`variant_attributes` vs `variant_attrs`).

## Why Duplicates Can Share Identical `line_id`, `sku`, `variant_attrs`
Each appended duplicate line recalculates `line_id` from the same `(product_uuid, variant_uuid)` pair, producing the same deterministic hash every time.
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Data/Cart/CartItemData.php:79`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/CartLineId.php:16`

Because merge failed before append, multiple entries can coexist with identical logical identity fields.

## Deterministic Fix Target (For Maintainer)
Fix must normalize merge identity access so `indexOf()` reads variant UUID consistently for both accepted incoming DTO types. Until this is unified, variant adds will continue to append duplicates.

No code changes applied in this investigation.
