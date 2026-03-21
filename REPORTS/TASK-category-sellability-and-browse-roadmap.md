# Task Roadmap

## Title
Category sellability and browse-model rollout

## Locked Decisions
- Product assignment should no longer be leaf-only.
- A product may be assigned to any sellable category node.
- Category sellability is inferred from attached specifications and/or attributes.
- This rollout is one-directional:
  - schema presence can enable sellability
  - no explicit non-sellable management path will be added now
- Consumer category pages should show both child categories and products at every level.
- Mobile category browse should use a horizontal child-category rail with products below.

## Chunk 1
Category domain semantics and backend contract foundation

### Status
- completed

### Goal
- Replace the current leaf-only semantic center with a sellable-node semantic center.

### Scope
- define the canonical product category field semantics
- introduce or rename toward a primary assigned category concept
- define how sellability is inferred from category schema
- define how store-category assignment and vendor authoring authorization map to sellable nodes
- preserve compatibility where needed during transition

## Chunk 2
Vendor product authoring selector redesign

### Status
- completed

### Goal
- let vendors explore the category tree but explicitly commit any sellable node

### Scope
- change category selector from forced third-column finalization to explicit commit
- distinguish navigation path from committed category
- load specs/attributes/variants from the committed node
- warn/reset dependent authoring state when the committed category changes

## Chunk 3
Simple-product authoring contract for sellable categories without variant attributes

### Status
- next

### Goal
- close the gap between inferred sellability and the current mandatory-variant submission model

### Scope
- decide how products behave when a committed sellable category has specs but no variant attributes
- align vendor authoring and backend validation/persistence so those categories are truly authorable
- keep the result coherent with the existing product/variant model instead of introducing ad hoc exceptions

## Chunk 4
Backend category browse contract redesign

### Goal
- make category browse category-context based rather than route-depth based

### Scope
- category show/list contract should support:
  - current category context
  - path/breadcrumb
  - immediate children
  - product feed for that category context
- decide and implement category-context product aggregation semantics

## Chunk 5
Consumer app category-page redesign

### Goal
- turn every category level into a usable shopping surface

### Scope
- root/sub/third-level pages should all support:
  - child-category horizontal scroll
  - product feed below
- remove the current “children only until deepest route” assumption
- keep route structure or simplify it, but the UX must become category-context driven

## Chunk 6
Category schema management consequences

### Goal
- align category editing behavior with inferred sellability

### Scope
- ensure category editing clearly reflects that attached specs/attributes enable sellability
- keep the rollout one-directional
- do not implement explicit demotion to non-sellable
- document deferred governance for future schema-removal impact handling

## Chunk 7
Store-category authority alignment

### Goal
- bring store category grants and product-authoring authorization onto the same sellable-node model

### Scope
- revisit store onboarding/default category assumptions that were previously leaf-shaped
- align store category grants with the new category sellability semantics
- ensure vendor authoring authorization checks respect store-assigned sellable categories
- preserve remediation/guard behavior for stores that are not product-authoring-ready
## Chunk 8
Regression, migration, and cleanup

### Goal
- remove leaf-only residue and close cross-repo drift

### Scope
- clean stale naming/assumptions
- reverify product authoring create/edit
- reverify app category browse at all levels
- reverify store onboarding and store-category authorization behavior
- reconcile any leftover route-depth or leaf-only conditionals
