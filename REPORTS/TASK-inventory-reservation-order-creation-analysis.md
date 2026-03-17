# Inventory Reservation During Order Creation Analysis

## Goal
- reserve inventory atomically while creating orders
- reject oversell before order placement commits

## Current Attach Point
- `Modules/OrderManagement/app/Services/Order/Creator.php` already creates the order and order items inside a single database transaction
- cart items already carry `variant_attrs.uuid`, so reservation can bind to concrete variant identity without inventing a new cart contract

## Key Decision
- reservation authority is variant-scoped
- order creation now requires a concrete variant selection for reservable merchandise
- oversell failure should raise a validation-style error so the existing HTTP layer can surface it consistently

## Concurrency Direction
- lock the selected variant row with `lockForUpdate()`
- evaluate `availableToSellQuantity()` while inside the transaction
- create the reservation row in the same transaction as the order and order item

## Risks
- older tests or flows that relied on product-only cart lines must now use real variant-backed cart data
- fulfillment/cancel reconciliation is still a later chunk, so this slice only covers reservation creation and oversell rejection
