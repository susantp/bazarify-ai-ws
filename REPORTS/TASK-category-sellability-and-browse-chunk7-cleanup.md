# Chunk 7 Cleanup

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 7: regression, migration, and cleanup

## Cleanup Notes
- Kept this closeout intentionally narrow:
  - fixed the real user-facing app route residue
  - did not reopen backend schema renames or deeper authoring-context refactors
- Left these as accepted technical residue for now:
  - legacy `leaf_category_uuid` database/DTO naming where compatibility still depends on it
  - three-column category authoring context naming such as `subChild`
  - current Expo route-file depth, since the UX already moved to a category-context browse model without requiring a route-tree rewrite

## Outcome
- The category sellability and browse-model rollout is complete through Chunk 7.
