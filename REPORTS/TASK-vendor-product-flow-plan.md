# Vendor Product Flow Plan

## Problem Statement
- The vendor product creation/update flow does not yet deliver a marketplace-grade experience for prerequisite store setup, assigned-category product authoring, and dynamic attribute/variant management.
- The backend authority is materially stronger than the vendor UI shape, but the current vendor implementation remains too implicit, too stateful, and too patch-friendly for a flow this central.
- This plan defines the simplest durable direction before implementation.

## Confirmed Facts
- Backend remains the authority for:
  - vendor store requirement
  - product store scope
  - assigned-category enforcement
  - product persistence and mutation
- Vendor UI already uses:
  - no-store route guard on product create/edit entry
  - assigned-category route for category selection
- The current no-store UX still redirects vendors to `/` and loses intent.
- Store creation is currently exposed as a dashboard sheet flow, not as a proper prerequisite interruption flow.
- Product create/update orchestration remains fragmented across multiple hooks and utilities with duplicated but divergent logic.
- Typing is weakest around the most complex parts of the flow:
  - category-driven variant generation
  - multipart payload construction
  - create/update orchestration
- Existing variant hydration and update semantics are currently fragile:
  - vendor reconstructs editable variant state using string formatting conventions
  - create/update payloads do not present variants as explicit command shapes
  - backend update handling can ignore malformed existing rows rather than surfacing deterministic errors
- Current brain memory on this topic needs reconciliation because historical diagnostics predate some backend and vendor route improvements.

## Assumptions
- The desired product behavior is:
  - vendor without store cannot meaningfully author products
  - the app should guide them into store setup instead of silently bouncing them away
  - successful store setup should return the vendor to the intended product flow
  - categories remain super-admin prepared and store-assigned, not vendor-authored
- The goal is not just “make it work”; it is to make the flow structurally easier to reason about and safer to evolve.

## Root Cause Analysis
- There are two separate problems and they should not be solved as one blob:
 - There are three separate problems and they should not be solved as one blob:
  1. entry-flow UX problem:
     - no-store vendor path is frustrating and lossy
  2. internal product-draft architecture problem:
     - create/update state orchestration is too coupled and too implicit
  3. variant lifecycle problem:
     - existing and new variants are handled through fragile formatting-dependent state instead of explicit identity and commands
- If these are solved together in one undifferentiated change, the likely outcome is more entanglement.
- The correct plan is staged:
  - first fix capability-entry continuity
  - then reshape the authoring flow architecture around explicit responsibilities
  - within that reshape, give variants their own explicit lifecycle contract

## Affected Modules
- Brain workspace:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/distilled/vendor-store-and-product-ownership.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MAP/behavior-map.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
- Backend:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`

## Solution Strategy
### Phase 1: Reconcile brain truth first
- Update current-state memory after implementation so the brain reflects:
  - assigned-category enforcement exists
  - no-store product route guard exists
  - current remaining gap is UX continuity and flow architecture quality
- Do not rewrite historical diagnostic files; add current-state updates only where appropriate.

### Phase 2: Fix prerequisite store-entry UX
- Introduce a dedicated vendor store-prerequisite interruption flow instead of redirecting to `/`.
- Behavior target:
  - vendor enters product create/edit without store
  - UI explains store is required before product management
  - vendor can launch store setup directly
  - successful store setup returns to the intended destination
- Keep backend store requirement as canonical authority.
- Keep the route-entry guard as UX boundary only; do not shift rule ownership to frontend.

### Phase 3: Normalize product authoring around explicit draft stages
- Reshape the vendor product authoring flow around explicit stages:
  - basic info
  - category selection
  - specification capture
  - variant definition
  - image completion
  - submission
- Avoid a monolithic hook that owns every concern.
- Create shared authoring orchestration for create/update where behavior is genuinely shared.
- Keep create/update differences isolated to:
  - initial hydration
  - existing media removal
  - immutable/edit-only field rules

### Phase 4: Normalize variant lifecycle explicitly
- Introduce an explicit vendor-side variant draft model instead of relying on title-cased or concatenated string keys as the primary identity mechanism.
- Distinguish variant row states clearly:
  - existing persisted variant
  - new draft variant
  - removed/deactivated variant if that behavior is supported
- Build one canonical serializer from variant draft rows to backend multipart payload.
- Keep attribute selection and variant row generation deterministic:
  - stable attribute ordering
  - stable derived row identity for unsaved variants
  - explicit mapping between existing persisted variant UUID and editable row
- Tighten backend update behavior where needed so malformed existing-row references fail clearly rather than being silently skipped.

### Phase 5: Strengthen types and boundaries
- Replace weak generic typing in product authoring with explicit types for:
  - selected category path
  - specification values
  - variant selection state
  - derived variant draft rows
  - serialized payload input
- Reduce use of broad index-signature bags and `z.custom` shortcuts.
- Make naming reflect actual identifiers and intent:
  - remove `slug` naming where UUID is the actual identifier
  - correct inaccurate payload names such as `TProductIndexPayload.categories`

### Phase 6: Improve UX feedback where the user acts
- Keep toast usage concise and step-level.
- Move validation closer to the active stage:
  - category missing -> category step
  - variant incompleteness -> variant section
  - store prerequisite -> dedicated prerequisite view
- Do not treat submit-time toast errors as the primary workflow guard.

## Side Effects
- Vendor flow changes will affect:
  - route-entry behavior
  - store setup continuity
  - create/update authoring state organization
  - testing surface across product create/edit
- Memory updates will be required after implementation because current understanding has already evolved.
- Backend changes may be minimal or unnecessary if the current authority surface is sufficient; that should be proven during implementation, not assumed.

## Verification Steps
- Vendor verification:
  - no-store vendor attempting product create is guided into store setup, not dropped to dashboard/home with lost intent
  - successful store setup returns to intended product create flow
  - assigned categories load correctly for vendor with store
  - category change updates specifications/attributes in a controlled way
  - create and update flows preserve parity for shared behaviors
  - existing variants hydrate into editable rows deterministically
  - new variants and existing variants serialize to backend in a predictable, typed way
  - malformed existing-variant references are surfaced clearly, not ignored silently
  - validation feedback appears near the active workflow step
- Contract verification:
  - vendor continues to use assigned-category endpoint
  - backend remains canonical authority for store/category authorization
  - no duplicate business-rule authority is introduced in vendor UI
- Code-quality verification:
  - targeted typecheck/lint/build in `/Users/apache/techbizz/bazzarify-vendor`
  - no new baseline regressions in touched files
  - module responsibilities are clearer after the change, not more mixed
- Brain verification:
  - update `TASK.md`
  - add implementation/verification/cleanup reports
  - update distilled/current memory only where understanding materially changed

## Architecture Validation
- Respects `MEMORY/invariants.md` by keeping backend as mutation and authorization authority.
- Preserves existing product/category/store contracts rather than inventing a parallel authority.
- Uses the smallest durable staged approach instead of a full rewrite.
- Aligns with current brain direction:
  - structural UX ownership over redirect patching
  - stronger module boundaries
  - strict typing and intention-revealing code
  - battle-tested marketplace workflow behavior

## Implementation Sequence
1. Define the vendor store-prerequisite UX boundary and return-intent contract.
2. Implement the entry-flow fix with minimal disruption to the existing product form.
3. Refactor product authoring orchestration into clearer shared create/update structure.
4. Introduce explicit variant draft modeling and canonical variant serialization/update handling.
5. Tighten types and identifier naming during the refactor, not as a separate cosmetic pass.
6. Verify end-to-end behavior and then update brain memory to current truth.

## Decision
- Proceed with a staged implementation, not a one-shot rewrite.
- Treat prerequisite-entry UX and product-draft architecture cleanup as part of one task sequence, but as separate sub-problems with separate verification criteria.
