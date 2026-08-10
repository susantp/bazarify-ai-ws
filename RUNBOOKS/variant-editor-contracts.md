# Variant / Combinatorial Editor Contracts

Triage for editors that author records keyed by a combination of independent dimensions (product variants by attribute × value, pricing by region × tier, feature flags by env × cohort).

Related invariants: `KNOWLEDGE/INVARIANTS.md` -> `Sparse-Variant Edit Parity`, `Variant Editor Parity`.

Scope for variant editor specifically: `bazzarify-vendor` hook `useVariant`, components `AttributeSelector`, `VariantGrid`, `ProductVariant`; backend `CreateProductRequest`, `UpdateProductRequest`, `RetailProductStrategy::update`, `RetailVariantOpsInterface::deleteMany`, `VariantAttributeCap`.

## Sparse-Matrix Source-of-Truth

The editor's displayed row set is the authoritative record set, never a synthetic cartesian product of dimension selector state. An editor that renders every `values[A] × values[B] × …` combination invents records for sparse matrices (canonical case: bulk-imported data) and shows empty "duplicates" the user never created.

- **Data store** (e.g. `variantData` keyed by the combo) drives rendered rows.
- **Dimension-selector state** (e.g. `variantSelections`) drives only what the user can toggle, not which rows exist.

### Toggle Semantics

- Toggle value ON in an already-active dimension: seed new rows = `value × cartesian(other active dimensions' selected values)`, preserving existing rows.
- Toggle value OFF in an active dimension: drop only rows containing that value at that dimension's index; never regenerate from cartesian.
- Toggle dimension from empty to non-empty (or vice versa): rebuild from cartesian of the new selection set, preserving data by key where keys still match.

### Hydration

Loading an existing entity for edit: seed the data store with exactly the records that exist. Do not expand into cartesian "to be helpful". The user did not request every combination; the backend did not store every combination; inventing them is a lie about the entity's state.

### Diagnostic Signature

User reports variants "duplicated" or "showing twice — one empty one with data" after bulk/partial import. DB inspection shows strictly fewer rows than the grid displays. The UI confused selectable values with existing records.

## Variant Editor Eight-Rule Contract

Create-vs-edit parity applies to every rule below; hooks, components, and state machines must not branch silently on `mode`.

### 0. Create vs Edit Parity
Every rule applies identically to both flows except where explicitly differentiated. When they diverge (for example `removed_variant_uuids` may only be empty on create), the divergence is spelled out in code comments and reflected in backend validation.

### 1. Row Identity
UUID or stable `tmp-<uuid>`, never array index. Server-persisted rows key on `uuid`; pre-persist rows key on a session-lifetime `tmp-<uuid>` allocated at row creation and cached per `comboKey` in a ref. React keys, focus targets, image input refs, and bulk-selection state all use `rowId`, never `index`. Index-only keys re-mount inputs on every mutation and break focus, image refs, and selection.

### 2. Explicit Per-Row Affordances
Every grid row exposes an explicit delete control. Deleting a UUID-backed row stages its UUID in `removed_variant_uuids[]` (separate top-level FormData field, not embedded in the variants array) so the backend soft-deletes it atomically in the update transaction. Deleting a `tmp` row is a local-only drop. UUID-backed delete shows a confirmation dialog; local-only drops may skip confirmation.

### 3. Cartesian Is Opt-In
Initial 0 -> 1 dimension transition may bootstrap a cartesian to unblock authoring. Every subsequent value toggle and every new row beyond the bootstrap goes through one of:
- explicit "Add variant" creating one row from selected attribute values,
- explicit "Generate missing combinations" filling holes in the existing matrix,
- "toggle value ON in an active dimension" which seeds `value × cartesian(other actives)` per Sparse-Variant rules.

Never regenerate the entire grid from cartesian in response to a single-value change on an already-active dimension.

### 4. Cascade-Delete Confirmation
Removing an attribute value that would delete more than one existing row requires an explicit confirm dialog disclosing row count and how many are server-persisted. Create-mode copy: "drop variants you configured". Edit-mode copy: "stage saved variants for deletion". Server-persisted rows remain protected by the `nonRemovable` lock unless the confirmation flow explicitly unlocks them (currently the lock remains — removal of a value used by a saved variant is blocked at the selector level).

### 5. Attribute Dimension Cap (3, Shopify convention)
Enforced at three layers:
- backend — `CreateProductRequest::withValidator` / `UpdateProductRequest::withValidator` via `VariantAttributeCap`,
- hook — `useVariant` rejects dimension-expanding toggles past the cap with `{ ok:false, reason:"cap" }`,
- UI — `AttributeSelector` disables "add a value" on inactive attributes once the cap is hit with a tooltip.

### 6. Grandfather Clause
Edit-mode product with current count > `MAX_ATTRIBUTE_DIMENSIONS` (legacy / migration / bulk-import artefacts) remains editable: effective cap is `max(MAX_ATTRIBUTE_DIMENSIONS, initialActiveAttributeCount)`. No new dimensions past the current count; existing attributes may be edited, values toggled, rows deleted. Applied at both backend (`UpdateProductRequest` passes `max(3, VariantAttributeCap::countForProduct($product))`) and frontend (`useProductAuthoring` passes the same formula to `useVariant` via `attributeCap`).

### 7. Bulk Edit Is rowId-Driven
Bulk selection uses `rowId` so selection survives any grid mutation that preserves rows (value toggles, reorder, bulk price/stock apply). Bulk `apply` mutates only selected rows. The bulk bar is a convenience over the same per-row mutation API, not an authoritative path.

### 8. FormData Envelope
Staged deletions travel as `removed_variant_uuids[N]` alongside `removed_product_image_uuids[N]` and `variants[N][removed_image_uuids][M]`. Backend treats absent or empty `removed_variant_uuids` as "no deletions" and rejects non-empty arrays on create (`size:0` rule).

## Composes With

- `RUNBOOKS/ssr-determinism.md` — client components in the variant editor must avoid browser-only APIs in render-time helpers.
- `KNOWLEDGE/INVARIANTS.md` -> `User-Visible Atomicity` — do not write placeholder records on the user's behalf.
- `KNOWLEDGE/INVARIANTS.md` -> `Live-Catalog Sample Parity` — editor affordances reflect live entity state, not a synthetic ideal.
