# Task: Order Payment Fee Configuration UI Backlog

## Deferred
- add admin/vendor UI for editing payment-method fee configuration

## Desired Direction
- configuration should edit backend DB-backed payment-method settings, not code constants
- UI should expose:
  - payment method code
  - active/inactive state
  - flat fee amount
- UI should validate against backend-owned semantics and display current effective values

## Not In Scope Of Completed Slice
- no operational UI shipped here
- no real multi-method checkout rollout shipped here
- current production-ready meaning is limited to:
  - COD fee amount is DB-backed
  - backend is the source of truth for fee preview and persisted order totals
