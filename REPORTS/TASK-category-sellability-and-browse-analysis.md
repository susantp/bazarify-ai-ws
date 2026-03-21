# Task Analysis

## Title
Category sellability and browse-model rollout

## Current Problem
- Vendor product authoring is hard-wired to a third-level category selection:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCategory.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/ui/CategoryDropdown.tsx`
- Backend product persistence and naming still reinforce a leaf-only assumption:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Models/Product.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- Consumer app category browse is route-depth driven instead of category-context driven:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/categories/[child]/index.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/categories/[child]/[subchild]/index.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/categories/[child]/[subchild]/[grandchild]/index.tsx`
- Current browse UX assumes:
  - upper levels are navigation only
  - deepest level is where products finally appear

## Product Truth
- Taxonomy depth and sellable assignment depth are not the same concern.
- A category tree can be multi-level while still allowing product assignment on broader nodes.
- Bazarify should not force third-level assignment just because the current category picker and browse routes were built that way.

## Agreed Direction
- Products should be assignable to any sellable category node.
- Sellability should be inferred from linked attributes because sellable categories must support variant combinations.
- Specifications do not determine sellability:
  - they may exist on a sellable category
  - they may be absent on a sellable category
  - a specifications-only category remains navigational/browse only
- Categories without attributes remain navigational/browse nodes only.
- The system should not introduce a manual “make non-sellable” control in this rollout.
- Category sellability is one-directional for now:
  - attribute attachment can make a category sellable
  - this rollout will not implement an admin ability to explicitly force categories back to non-sellable

## Vendor Authoring Consequences
- The vendor category selector must stop assuming only the third column is commit-worthy.
- Authoring must distinguish:
  - navigation path while exploring the tree
  - committed category actually bound to the product
- Specifications, attributes, and variant schema must derive from the committed category node.
- Category changes that would invalidate dependent authoring state must be explicit and reset intentionally.

## Consumer Browse Consequences
- Every category page should become a browse surface, not a pure “drill down until products exist” surface.
- Each category page should support:
  - category context/breadcrumb
  - immediate child categories
  - product feed for that category context
- On mobile, child categories should be horizontally scrollable near the top with products shown below.

## Backend Consequences
- `leaf_category_uuid` no longer matches the desired business meaning.
- The category browse contract should become category-context based instead of route-depth based.
- Products should keep one canonical primary category, but category browse should support category-context discovery at broader levels.
- The earlier store-category assignment rollout is part of the impacted domain:
  - store authorization and onboarding defaults were shaped around leaf-category assumptions in parts of the system
  - store-assigned category authority must evolve alongside product assignment so vendor authoring does not become more flexible than store authorization
  - this means category sellability, store category grants, and product authoring authorization must be treated as one connected model

## Important Policy Constraint
- Attribute-linked categories become sellable by default.
- This rollout should not add the reverse administrative power to explicitly demote categories to non-sellable.
- If future schema-removal behavior needs governance, that should be a later follow-up rather than part of this first implementation.

## Recommended Model
- Category node can be:
  - browsable
  - sellable
- In this rollout:
  - all categories remain browsable
  - sellability is inferred from attribute presence
- Product stores one primary assigned category node.
- Store category grants should also target sellable category nodes under the same semantics instead of remaining implicitly leaf-only.
- Category browse pages can still show products for category context beyond only directly assigned leaf nodes.

## Why This Fits Bazarify
- It removes a rigid technical constraint that is not a product requirement.
- It preserves schema-driven authoring instead of pretending empty categories are fully authorable.
- It turns category pages into real shopping surfaces at every level.
- It avoids inventing a separate sellability toggle domain before the simpler inferred model is proven.
