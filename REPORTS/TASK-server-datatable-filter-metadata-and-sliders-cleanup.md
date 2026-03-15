# Server-Driven Data Table Filter Metadata And Sliders Cleanup

## Closed
- backend is now the source of truth for live reusable filter metadata on the migrated list surfaces
- vendor pages no longer carry page-local filter definition arrays for categories, products, orders, or users
- sliders now use the canonical server-driven route/table/loading pattern
- the old slider client-managed index path was removed instead of left as parallel residue

## Follow-Up Closed
- backend focused verification and `octane:reload` were completed after the environment restriction was lifted
- one additional backend compatibility fix landed during that pass:
  - admin-user search now falls back to `like` outside PostgreSQL-backed environments
