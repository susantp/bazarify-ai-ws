# Server-Driven Data Table Filter Metadata And Sliders Plan

## Chunk 1
- add a shared backend filter-metadata shape and expose it on live list endpoints:
  - categories
  - products
  - orders
  - users
  - sliders

## Chunk 2
- add shared vendor schemas/types for backend-provided filter metadata
- update `ServerDataTable` and `TableFilterToolbar` so filter rendering comes from backend metadata rather than page-local arrays

## Chunk 3
- remove page-local filter definitions from categories, products, orders, and users
- migrate sliders onto the canonical server-driven route/table/loading pattern

## Chunk 4
- verify static/runtime behavior, reconcile the brain, and commit by slice

## Constraints
- preserve server-rendered list ownership
- keep URL search params as applied-filter authority
- keep draft-first filter composition with explicit submit
- preserve existing backend allowed-filter enforcement through Spatie Query Builder
