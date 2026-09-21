# Product Authoring P5 Publication — Analysis

## Decision

Publication is a separate administrator action after review approval. Approval
continues to create or update the product as non-public `PENDING`; it never
publishes. The publication boundary is a dedicated backend command and route,
so admin review remains decoupled from draft create/edit and publication.

## Contract

- Only an authorized administrator may publish a product.
- The action accepts a product currently in `PENDING` and transitions it to
  `ACTIVE`.
- Repeated publication and publication of any other status fail closed.
- The existing generic product-status endpoint cannot bypass the boundary for
  `PENDING -> ACTIVE`.
- No standalone state-machine framework is introduced.

## Scope boundary

This slice owns the backend publication contract and regression coverage. The
vendor review UI remains responsible for review-state transitions; it does not
silently publish approved products. The follow-up admin publication UI now
consumes this contract in the paired edit/publication UI slice.
