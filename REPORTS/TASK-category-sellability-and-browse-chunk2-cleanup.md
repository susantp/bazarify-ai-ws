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
- Before continuing to backend/app browse redesign, the rollout needs a product-authoring contract decision for sellable categories that have specs but no variant attributes.
- Current system still requires variant payloads, so those categories are not fully usable yet.
