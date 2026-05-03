# Product/SKU Refactor Migration

## Migration Goal
Repair legacy products that currently have zero concrete SKUs without inventing sellable stock and without changing the variant-native commerce runtime.

## Command
- Dry run:
  - `php artisan products:ensure-internal-skus --dry-run`
- Apply:
  - `php artisan products:ensure-internal-skus --apply`

## Dry-Run Behavior
- finds products with zero variants
- lists:
  - product UUID
  - product SKU
  - product name
  - product status
  - recommended action
- recommended actions:
  - `create_internal_unavailable_sku`
  - `manual_price_required`

## Apply Behavior
- re-checks each product inside a transaction
- skips products that no longer need repair
- skips products that do not have a safe product base price
- creates one internal unavailable SKU only when safe:
  - `name` = product name
  - `sku` = product SKU when available and unique, otherwise generated unique fallback
  - `price` = product base price
  - `stock` = `0`
  - `available` = `false`
  - no `variant_attributes`

## Safety Constraints
- no positive stock is invented
- no product-level stock is introduced
- no fake default attributes are created
- no product is silently activated or made sellable
- existing cart/order/reservation runtime remains `variant_uuid`-based

## Operator Follow-Up
- review dry-run output before apply
- manually repair any product reported as `manual_price_required`
- re-run dry run after apply to confirm no remaining zero-SKU products
