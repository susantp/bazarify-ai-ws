# Store-Scoped Product And Order Authority Roadmap

## Chunk 1
- lock the authority model:
  - store is business authority
  - user fields are audit only

## Chunk 2
- product model cleanup
- introduce explicit audit fields if missing
- stop treating `user_uuid` as product owner

## Chunk 3
- order item authority cleanup
- add `store_uuid` snapshot to order items
- stop treating vendor user uuid as the primary order-item authority field

## Chunk 4
- policy and query cleanup
- vendor order list/detail/action behavior becomes store-authorized
- super-admin retains global order visibility

## Chunk 5
- data migration and cleanup
- backfill store authority and audit fields where needed
- remove or repurpose legacy pseudo-owner semantics

## Notes
- preserve auditing intentionally
- do not keep legacy `user_uuid` ownership just because it exists pre-production
- vendor UI implications should follow the backend authority model, not lead it
