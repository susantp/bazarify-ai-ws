# Unified Server-Driven Data Table Chunk 5 Cleanup

## Cleanup
- removed the page-specific `/users` table implementation in favor of the shared `ServerDataTable` path
- kept backend canonical `users` authority and existing super-admin-only access rules intact
- limited filters to real backend-supported user/store dimensions instead of inventing UI-only status concepts

## Remaining Work
- Chunk 6 cleanup remains open for redundant table/path removal across the broader rollout
- final shared button-state polish remains the last slice for this rollout after cleanup
