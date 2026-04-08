# Task: Admin Store Category Management Backlog

## Deferred
- add a separate admin flow for per-store category management that is distinct from store-type onboarding defaults

## Current State
- store onboarding currently manages category defaults at the `store_type` level
- the onboarding bulk-apply action is additive:
  - it adds missing onboarding categories into `store_categories` for stores of the selected type
  - it does not remove extra categories already assigned to a store
- runtime product-authoring authority continues to resolve from `store_categories`, not directly from onboarding-set tables

## Gap
- admins can define the default onboarding set for a store type
- admins can bulk-apply missing defaults to existing stores of that type
- but there is no dedicated admin surface for curating category authority for one specific store when that store should intentionally diverge from its type default

## Desired Direction
- add a dedicated admin/store-category management flow for individual stores
- this flow should allow explicit per-store curation of runtime category authority in `store_categories`
- the UI/behavior should make the distinction clear:
  - onboarding set = default template for stores of a type
  - store categories = actual runtime authoring authority for one store
- if removal is supported, it should be explicit and store-scoped rather than inferred from onboarding bulk-apply semantics

## Boundary Rule
- store-type onboarding remains the authority for defaults
- `store_categories` remains the authority for runtime product authoring
- per-store curation should update runtime authority directly instead of overloading onboarding management with one-off store exceptions

## Not In Scope Of The Current Slice
- no per-store admin category UI was implemented here
- no new backend store-category mutation endpoint was added here
- no onboarding bulk-apply semantics were changed here
- this note exists so the need for store-specific category curation is preserved as a separate backlog item instead of being folded into onboarding defaults
