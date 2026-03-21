# Chunk 6 Cleanup

## Title
Category sellability and browse-model rollout

## Chunk
Chunk 6: store-category authority alignment

## Cleanup Notes
- Kept the direct store-category sync surface backend-only in this slice; the main user-facing admin surface remains onboarding-set management.
- Preserved the broader one-direction rule:
  - this chunk blocks new non-sellable grants
  - it does not introduce a separate admin ability to demote categories or bulk-rewrite historical store grants
- Left the old `leaf_category_uuid` database naming in products untouched for now; the current semantic center is already carried through the newer primary-category alias and policy layer.

## Next Execution Gate
- Chunk 7: regression, migration, and cleanup
- Reverify create/edit product authoring, store remediation/readiness, and category browse together now that the full category/store authority chain is aligned.
