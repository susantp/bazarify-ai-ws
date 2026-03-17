# Inventory Mobile App Alignment Analysis

## Goal
- make the inventory work visible to the Expo consumer app instead of stopping at backend authority

## Current UX Gap
- product detail did not show the user how much of a variant was actually sellable
- `Add To Cart` / `Buy Now` still looked available even when the selected variant should not be sold
- checkout on COD optimistically showed success and routed home before the order request finished
- cart increment used a generic retry message instead of the actual stock failure coming back from the backend

## Decision
- expose `available_to_sell` on variant payloads
- wire the Expo app to that field for product-level stock messaging and action disabling
- keep backend as the stock authority and let the app surface backend inventory errors directly
