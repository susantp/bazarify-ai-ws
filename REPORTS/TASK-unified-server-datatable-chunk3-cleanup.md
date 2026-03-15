# Unified Server-Driven Data Table Chunk 3 Cleanup

## Outcome
- Chunk 3 is complete.
- Categories and products now share the canonical server-driven table path.

## Deferred Cleanup
- Legacy `DataTable` still remains because orders and other surfaces still depend on it.
- Backend-provided filter metadata is recorded as the stronger next-step refinement but was not folded into this slice to avoid widening the contract change mid-migration.

## Next Step
- Chunk 4: migrate orders onto the same server-driven pattern.
