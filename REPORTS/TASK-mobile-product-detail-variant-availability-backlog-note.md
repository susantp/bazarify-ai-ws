# Task: Mobile Product Detail Variant Availability Backlog

## Deferred
- project variant-level `available_to_sell` through the consumer product-detail contract
- then render variant-level stock confidently on the Expo product detail screen

## Current State
- product-detail UI in mobile already has availability-oriented behavior and messaging
- but the actual `consumer` product-detail contract does not currently guarantee `variant.available_to_sell`
- mobile was briefly tightened against that field and failed at runtime because the field is not yet canonical at the `consumer -> mobile` boundary

## Desired Direction
- backend `consumer` product-detail endpoint should project variant `available_to_sell`
- consumer schema should mirror that field explicitly
- mobile schema should then tighten back to the updated consumer contract
- product-detail UI should render:
  - per-variant available quantity
  - disabled/unavailable variant state
  - bottom CTA inventory message from backend-backed variant availability

## Boundary Rule
- mobile must mirror the actual consumer contract it calls
- until consumer adopts variant-level `available_to_sell` on detail, mobile must treat that field as optional rather than inventing a stricter contract

## Not In Scope Of The Immediate Fix
- no backend consumer detail projection was added in the immediate runtime fix
- no variant-level stock UI was hardened as canonical yet
- the completed slice only:
  - removed the crash
  - improved shared fetch-boundary diagnostics
  - recorded the cross-repo contract-drift rule
