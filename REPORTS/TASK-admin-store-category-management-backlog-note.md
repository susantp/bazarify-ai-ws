# Task: Admin Store Category Management Backlog

## Deferred
- add a separate admin flow for per-store category management that is distinct from store-type onboarding defaults

## Current State
- store onboarding currently manages category defaults at the `store_type` level
- the onboarding bulk-apply action only adds missing onboarding categories into `store_categories` for stores of the selected type
- it does not remove extra categories already assigned to a store
- runtime product-authoring authority continues to resolve from `store_categories`, not directly from onboarding-set tables

## Desired Direction
- add a dedicated admin flow for curating runtime `store_categories` on one specific store
- keep the distinction clear:
  - onboarding set = store-type default template
  - `store_categories` = per-store runtime authoring authority
- if removal is supported, it should be explicit and store-scoped rather than inferred from onboarding bulk-apply semantics

## Not In Scope Of The Current Slice
- no per-store admin category UI was implemented here
- no new backend store-category mutation endpoint was added here
- no onboarding bulk-apply semantics were changed here
- this note exists so the need for store-specific category curation is preserved as a separate backlog item instead of being folded into onboarding defaults
