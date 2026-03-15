# Server-Driven Data Table Filter Metadata And Sliders Cleanup

## Closed
- backend is now the source of truth for live reusable filter metadata on the migrated list surfaces
- vendor pages no longer carry page-local filter definition arrays for categories, products, orders, or users
- sliders now use the canonical server-driven route/table/loading pattern
- the old slider client-managed index path was removed instead of left as parallel residue

## Remaining Limitation
- backend runtime verification and `octane:reload` still need to be run from the normal local Docker-capable environment because this sandbox cannot reach the Docker socket
