# Chunk 1 Cleanup

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 1: category domain semantics and backend contract foundation

## Cleanup Notes
- Kept the legacy `leaf_category_uuid` column in place for compatibility during the rollout.
- Introduced semantic aliasing (`primary category`) in code first instead of forcing a schema rename in the same slice.
- Did not touch vendor/app category UX yet; those belong to later chunks.
- Left store onboarding/admin grant management unchanged in this chunk to avoid mixing grant-management UI changes into the backend semantic foundation.

## Next Chunk
- Chunk 2: vendor product authoring selector redesign
