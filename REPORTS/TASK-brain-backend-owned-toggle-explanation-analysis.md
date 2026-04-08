# Analysis

## Confirmed Facts
- Vendor product authoring currently renders a raw `Availability` switch in `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/VariantGrid.tsx` without nearby helper copy explaining the semantic boundary.
- The same surface implicitly shows some effects of `available = false` by dimming the row and disabling image operations, but those behaviors do not explain the business meaning of the toggle.
- Backend product domain remains the semantic authority:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Variant.php`
  - `available` is an actor-controlled boolean
  - `available_to_sell` is backend-derived from availability, stock, and reservations
- The user explicitly wants this lesson persisted in the brain, not left as one-off discussion.

## Interpretation
- This is a UX/contract rule, not a request to move logic into UI.
- When the UI exposes a non-obvious control over backend-owned semantics, the surface should explain what the actor controls and what backend computes.
