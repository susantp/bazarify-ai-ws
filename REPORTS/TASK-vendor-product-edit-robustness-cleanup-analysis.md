# Analysis

- Edit mode still allowed vendors to select a different category path even though backend update semantics do not reconcile persisted variants/specifications across category migrations.
- Existing product-image and variant-image removals were executed immediately through the separate image delete API, which broke the expected "Save" boundary of the edit flow.
- Backend update already handled image additions and variant mutation, but it had no explicit contract for removing persisted images during update.

## Decision

- Lock category reassignment in edit mode.
- Move persisted image removals to draft-local UI state and submit them as explicit UUID lists during update.
