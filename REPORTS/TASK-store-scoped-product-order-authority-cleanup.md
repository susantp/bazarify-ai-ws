# Task
Store-scoped product and order authority cleanup: cleanup

## Outcome
- product authority is now modeled around `store_uuid`
- direct user pseudo-ownership on products is replaced with explicit audit intent
- order items now snapshot store authority and creator audit explicitly
- vendor order index/show/policy checks now resolve through store-authorized items instead of raw vendor-user ownership
- vendor-facing product and order payloads are aligned with the new contract
- dev-mode friction was reduced enough to finish focused backend verification despite the long-lived Octane service remaining unreliable in this Desktop environment

## Intentionally Deferred
- broader manual runtime verification of vendor order processing flows in the full UI
- any future cleanup that removes the compatibility `vendor` alias from order-item payloads once all consumers are moved to explicit audit/store fields

## Next Chunk
- vendor order-management UX refinement against the new authority model
  - review which order actions should be item-scoped for vendors versus full-order for super-admin
  - tighten any remaining UI assumptions that still think in terms of vendor-user ownership rather than store-owned items
