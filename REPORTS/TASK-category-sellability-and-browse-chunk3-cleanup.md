# Chunk 3 Cleanup

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 3: backend category browse contract redesign

## Cleanup Notes
- Kept this slice backend-only from an end-user UI perspective:
  - no app route or consumer proxy migration was mixed in yet
- Preserved the legacy `payload.category` surface so existing app/proxy consumers do not break before the next chunk.
- Moved product summary selection into a reusable base search query to avoid divergent browse/search product contracts.

## Next Execution Gate
- Chunk 4: consumer app category-page redesign
- The next slice should consume the new browse payload so root, sub, and third-level category pages all show:
  - horizontal child-category refinement
  - product feed below
