# Unified Server-Driven Data Table Filter Metadata Direction

## Direction
- backend list endpoints should eventually expose filter metadata alongside rows and pagination
- vendor pages should map that metadata into the reusable server-driven table instead of hardcoding filter definitions locally

## Reason
- keeps Spatie Query Builder filter keys and UI filter config aligned
- reduces page-local duplication
- makes the reusable table more truly data-driven

## Current Status
- not implemented in Chunk 3
- recorded as the stronger next-step refinement for the list system
