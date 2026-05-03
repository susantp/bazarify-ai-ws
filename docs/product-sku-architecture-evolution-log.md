# Product/SKU Architecture Evolution Log

## 2026-05-04
### Summary
Applied the Product/SKU refactor so vendors can author products with no customer-selectable options while runtime commerce remains concrete-variant-first.

### Previous State
- vendor authoring required visible variants even for optionless products
- some cart validation boundaries tolerated missing `variant_uuid`, but runtime flows still required one
- future agents could mistake the pre-refactor audit as current architecture

### New State
- optionless products now persist exactly one internal SKU with zero attributes
- cart add/increment auto-resolves the only concrete SKU when selection is omitted
- product detail responses expose additive `selection` metadata
- vendor UI has an explicit no-options mode with one internal SKU editor
- mobile hides the selector when customer selection is not required
- bulk import now accepts optionless rows with empty `variant_attributes_json` while still using concrete variant SKU/price/stock/availability fields
- the real downloadable import template now includes an optionless sample row, and the catalog ZIP now exposes readable specification metadata for vendors

### Invariant Changes
- no change to variant-native commerce runtime invariants
- explicit enforcement added for:
  - no zero-SKU activation
  - no zero-SKU persisted product end state
  - optionless products still requiring one real SKU

### Compatibility Notes
- `variants[]` stayed intact for request and response compatibility
- `selection` metadata is additive and optional
- `ProductType` remains untouched
- product detail remains the SKU-selection source of truth; lighter listing payloads are still acceptable where listing pages do not perform SKU selection
- `specifications_json` stays keyed by canonical `specification_key`; `specification_label` is exported for readability and UUID aliases remain accepted at preflight for backward compatibility

### Deferred Work
- safe edit-time conversion between optionless and multi-option products
- broader browser/manual regression coverage across vendor and mobile flows
- operator review for any legacy zero-SKU products that lack a safe product base price
- optional relaxation of the current bulk-import image policy if product images should become sufficient for optionless rows in the future
