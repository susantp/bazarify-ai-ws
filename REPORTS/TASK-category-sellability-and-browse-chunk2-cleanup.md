# Chunk 2 Cleanup

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 2: vendor product authoring selector redesign

## Cleanup Notes
- Kept this slice vendor-focused; no backend browse contract changes were mixed in.
- Removed the old implicit assumption that the third selected category node is always the final category.
- Preserved the current authoring bootstrap contract, but filtered out legacy `unknown` ancestor placeholders during edit hydration.

## Next Execution Gate
- The next slice returns to the planned browse work:
  - backend category browse contract redesign
- Sellability is now explicitly tied to attributes, so there is no separate specs-only sellable branch to resolve first.
