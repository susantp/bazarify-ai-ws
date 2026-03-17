# Order Authority UX Analysis

## Current Mismatch
- backend order authority is now store-scoped for vendor visibility
- vendor UI still behaved like vendors owned the whole order:
  - list used global-ish item semantics
  - detail allowed whole-order status updates
  - labels and totals implied platform-wide authority

## Risks
- vendors could mutate a platform-wide order status even though their authority is only over store-owned items
- list/detail pages could mislead vendors about what they are allowed to act on
- super-admin and vendor surfaces were not clearly differentiated

## Direction
- super-admin keeps full-order visibility and status control
- vendor gets store-authorized order visibility only
- vendor order UI must be explicit that it represents the vendor’s item slice, not whole-order control
