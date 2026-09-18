# Product authoring resumable mutation flow — consolidated plan

## Mode and scope

- Mode: `IMPLEMENTATION_IN_PROGRESS` — P0 contract baseline is frozen; next is
  P1 behavior-preserving vendor extraction.
- Route: `architecture-change`, with `vendor-ui` and `backend-api` ownership.
- Repositories in scope for implementation: `backend` and `bazzarify-vendor`.
- `brain` owns this plan and the later behavior-map/reconciliation updates.
- `bazzarify-consumer`, `bazzarify-app`, and `bazzarify-docker` are verification or contract-audit participants only unless evidence requires a change.
- No application code has changed for this workstream yet.

## Problem statement

Product create and edit are currently long, aggregate forms. The vendor components contain duplicated presentation and orchestration, while `useProductAuthoring` carries product fields, category bootstrap, specifications, variants, image staging, validation, and final submission in one large controller. The backend accepts one complete product mutation for create or update.

The intended product is a backend-owned, resumable mutation workflow. It must support create and edit, product-family-specific steps, autosave/resume, private edit revisions, backend validation, and a final atomic application of the mutation. Bulk import remains a separate upload/validation/queue workflow, but its final product persistence should converge on the same authoritative mutation rules where practical.

## Confirmed facts

### Current vendor boundary

- `Create.tsx` is 424 lines and `Edit.tsx` is 482 lines. They render nearly the same long card sequence with mode-specific differences.
- `useProductAuthoring.ts` is 986 lines and coordinates category selection, authoring schema, product fields, specifications, variants, media, validation, and one final multipart request.
- Create and update currently submit all product, variant, specification, image, and removal data through one request.
- Existing edit image and variant removals are staged in client state until final submission.
- The current authoring schema is backend-produced and versioned as `product-authoring.v1`; it already exposes stable field keys, capabilities, requiredness, validation hints, and unavailable fields.
- The vendor must render trusted components for backend-provided field/step keys. The API must never send executable component names.

### Current backend boundary

- `ProductController::store` and `update` validate the complete aggregate and wrap strategy persistence in a database transaction.
- `RetailProductStrategy` persists product identity, category, images, variants, variant images, and removals. `WholesaleProductStrategy` delegates retail persistence and adds its family-owned MOQ detail.
- Product family/profile authority is backend-owned. The client cannot select a strategy by submitting a type value.
- Product status `DRAFT` is a product lifecycle/visibility state. It is not currently a resumable authoring session.
- Product import already has a durable server workflow: upload, validate, review, process, and result reporting.

### Binding constraints

- Preserve `store_categories` authorization, immutable authoring-profile identity, global product SKU allocation, variant identity rules, and existing retail behavior.
- Respect user-visible atomicity: incomplete or failed mutations must not expose a partially applied live product or leave untracked staged media.
- Keep consumer/mobile buyer contracts unchanged during the vendor-only authoring slice; audit them when shared backend contracts change.
- Use the backend as the authority for business rules, field availability, step completion, authorization, and final persistence.
- Use the in-app browser for browser validation, not a host-browser workaround.

## P0 contract baseline — frozen 2026-09-18

The user approved this plan and directed implementation to proceed. These
defaults define the implementation boundary:

1. Progressive authoring means server-persisted step saves and resume, not just
   a visual stepper. An incomplete create draft stays private and is not a live
   catalog product.
2. Editing starts a private revision from the current product snapshot. The
   live product and its media remain unchanged until final commit succeeds.
   Draft saves use optimistic version checks. If the live target changed since
   the revision began, commit enters a recoverable conflict; do not silently
   merge or overwrite the newer product.
3. Every draft is bound to its author, target store, mutation mode, optional
   target product, captured authoring-profile identity/version, and workflow
   schema version. Authorization is checked on every draft read and mutation.
4. Draft lifecycle is separate from `ProductStatus`. A committed product may
   have product status `DRAFT`; its authoring draft is nevertheless closed.
5. The backend owns workflow steps, field availability, requiredness, section
   validation, and review readiness. The vendor maps stable keys to trusted
   renderers and cannot select a family or authorize fields.
6. Step saves may retain incomplete values while returning section errors.
   Review performs complete aggregate validation. Only a ready draft can
   commit, through the existing family persistence strategy and common
   authorization/finalization boundary.
7. New uploads are draft-owned staged media. Existing live media removals are
   intentions recorded on the draft and are applied only after successful
   commit. A failed commit leaves a recoverable draft and its staged media;
   abandon/expiry cleanup must be retry-safe and must not delete live assets.
8. Existing direct create/update endpoints remain supported during migration.
   Import convergence is deferred to P6; this work must not destabilize the
   verified import workflow. Retail remains the only active family scope.

Retention duration, the maximum number of concurrent drafts, and the exact
storage/reaper mechanics are operational policies to settle during P2/P3 after
checking existing configuration and runtime conventions. They do not block
P1's no-behavior-change extraction.

## Root cause analysis

The current UI is not merely too long. It combines four responsibilities in two page components and one hook:

1. rendering fields;
2. coordinating draft state;
3. deciding what the backend contract allows;
4. submitting the final aggregate mutation.

The backend has the opposite imbalance: it has a strong aggregate transaction and family strategy boundary, but no durable object representing an incomplete authoring session. A frontend-only stepper would reduce visual load while leaving the same coupling and would not support resume, private revisions, or cross-device recovery.

## Target architecture

### Backend-owned workflow contract

The backend returns a versioned declarative workflow for a draft:

- workflow/schema version;
- draft UUID, mode, target product, captured profile UUID/version;
- ordered step definitions and stable step keys;
- fields/capabilities available in each step;
- requiredness and validation hints;
- step completion and blocking reasons;
- available actions (`save`, `review`, `commit`, `abandon`);
- review summary and unresolved errors.

The vendor maps stable keys to trusted UI components. The vendor does not decide whether a product family, field, variant rule, or step is authorized.

### Draft aggregate

Introduce a `ProductDraft` root under `Modules/ProductManagement` with:

- UUID, owner/store, mode, optional target product UUID;
- captured authoring-profile UUID/version and workflow schema version;
- lifecycle status (`in_progress`, `ready_for_review`, `committing`, `committed`, `abandoned`, `expired`, `conflicted`);
- current step and optimistic version number;
- draft payload for typed section values;
- timestamps, last-saved time, expiry time, and audit actor.

Use draft-owned media staging records for uploaded files and their cleanup state. Keep the initial scalar/variant draft payload intentionally bounded and typed; introduce normalized draft child tables only when query, concurrency, or media identity requires them. The finalizer, not the draft JSON, remains the domain persistence authority.

### Final mutation authority

Extract a reusable application service around the current product strategy boundary:

```text
direct product request ─┐
draft review/commit ────┼→ common authorization + full validation
import processor ───────┘        → family strategy transaction
                                  → canonical product projection
```

The existing direct create/update endpoints continue to work during migration. Draft commit calls the same finalization service. Import convergence is a later bounded slice so the initial draft work does not destabilize the verified import workflow.

## Proposed code structure

### Vendor

```text
src/modules/product.management/authoring/
  ProductAuthoringShell.tsx
  ProductAuthoringStepper.tsx
  ProductAuthoringHeader.tsx
  ProductAuthoringFooter.tsx
  steps/
    BasicsStep.tsx
    DetailsStep.tsx
    OptionsStep.tsx
    MediaStep.tsx
    ReviewStep.tsx
  hooks/
    useProductDraft.ts
    useDraftAutosave.ts
    useDraftNavigation.ts
  state/
    productDraftReducer.ts
    productDraftTypes.ts
  validation/
    draftStepValidation.ts
    finalProductValidation.ts
  family/
    retailAuthoringSteps.ts
    familyStepRegistry.ts

src/modules/product.management/components/client/product/
  Create.tsx   # route/mode adapter
  Edit.tsx     # route/mode adapter
```

`Create.tsx` and `Edit.tsx` become thin adapters. The shell owns navigation and save state. Steps own their presentation. One draft controller owns the normalized state and commands so separate hooks do not create competing sources of truth.

### Backend

```text
Modules/ProductManagement/app/
  Models/ProductDraft.php
  Models/ProductDraftMedia.php
  Data/ProductDraft/...
  Http/Controllers/ProductDraftController.php
  Http/Requests/SaveProductDraftSectionRequest.php
  Http/Requests/CommitProductDraftRequest.php
  Services/Drafts/ProductDraftService.php
  Services/Drafts/ProductDraftWorkflowBuilder.php
  Services/Drafts/ProductDraftFinalizer.php
  Services/Drafts/ProductDraftCleanupService.php
  Policies/ProductDraftPolicy.php
```

Keep draft services inside `ProductManagement`. Do not create a second product persistence system or move family rules into the vendor app.

## API shape to design

The exact route names must follow existing module conventions, but the contract should provide these operations:

- start a create draft;
- start an edit revision for a product;
- load a draft and its workflow;
- save one step with an optimistic version;
- request full review/validation;
- commit a reviewed draft;
- abandon/cancel a draft;
- resume/list the current user's drafts.

Every governed response uses the existing envelope and every mutation is retry-safe. A stale version returns a recoverable conflict with the draft identity and current server version. Authorization is checked on every read and mutation, not only at draft creation.

## Chunked implementation plan

### P0 — Contract and invariant freeze — complete

The approved defaults above freeze the draft/revision model, status
separation, profile capture, media staging policy, conflict behavior, and
finalizer authority. No code was needed for this phase.

### P1 — Frontend extraction with no behavior change

Split the current create/edit presentation and controller into shared shell, steps, state, and trusted field renderers while retaining the existing single aggregate submit. Verify create/edit equivalence before adding persistence.

### P2 — Backend draft persistence

Add the draft root, profile/schema capture, authorization policy, section save/versioning, draft listing/resume, and cleanup. Do not alter live product create/update behavior.

### P3 — Backend workflow contract

Build workflow metadata from the authorized profile/capability registry. Add step completion, section validation, review, and full-aggregate validation without exposing executable UI decisions.

### P4 — Vendor autosave and resume

Connect the extracted shell to draft APIs. Add explicit save state, retry, offline/navigation warning, resume cards, and review. Keep validation visible at the action point.

### P5 — Private edit revisions and atomic commit

Create edit drafts from a product snapshot, detect stale target changes, stage media, and commit through the shared finalizer. The live product remains unchanged until commit succeeds.

### P6 — Import and family convergence

Audit the import processor against the finalizer and share only proven common mutation rules. Add family-specific workflow contributions only when the family is fully registered and supported. Do not activate unsupported families merely because their enum values exist.

Each phase is a separate implementation slice with its own verification gate. No phase is merged into a release branch without explicit approval after verification.

## Affected modules and repositories

- `bazzarify-vendor`: authoring shell, steps, state, draft actions, schemas, resume UI, in-app browser coverage.
- `backend`: draft models/routes/requests/services, workflow contract, finalizer extraction, policies, tests, cleanup command/job if needed.
- `brain`: this plan; later `MAP/behavior-map.md`, `MEMORY/ACTIVE_CONTEXT.md`, change-log, and distilled roadmap reconciliation after verified implementation.
- `bazzarify-consumer` and `bazzarify-app`: contract audit only for the vendor-only authoring slice; no expected UI change.
- `bazzarify-docker`: runtime verification only; no domain logic changes.

## Side effects and risks

- Staged images require durable ownership, cleanup, retry handling, and compensation on finalization failure.
- Abandoned drafts require expiry/reaper behavior and visible recovery for blocked or conflicted drafts.
- Concurrent edits require optimistic version checks and a recoverable conflict screen.
- Category/profile changes must not silently reinterpret an existing draft; the draft keeps its captured profile.
- Autosave must be idempotent and must not create duplicate variants, files, or drafts on retry.
- Splitting components without first defining state ownership could create divergent create/edit behavior; P1 must prove equivalence before persistence work.
- Backend worker reload and module-first placement remain required for backend slices.

## Verification strategy

### Static and contract verification

- Vendor type-check, lint, production build, stable React keys, and API envelope/Zod parity.
- Backend focused draft state, authorization, version conflict, profile capture, finalizer, media cleanup, and transaction tests; containerized Pint and PHPStan for changed scope.
- Cross-repository producer/consumer audit; confirm consumer/mobile have no accidental dependency on vendor authoring workflow.

### In-app browser verification

Using the in-app browser and seeded vendor personas:

1. start a create draft, save each step, reload, and resume;
2. verify backend-provided step availability for different profiles/capabilities;
3. abandon and recover drafts;
4. create an incomplete draft and confirm review blocks with field-level errors;
5. edit an existing product, save a private revision, and confirm the live product is unchanged;
6. commit the revision and confirm the aggregate update is visible only after success;
7. exercise stale revision conflict and retry;
8. run existing direct create/edit and import regression paths;
9. verify no browser console errors and no orphan staged media after cleanup.

## Documentation impact

- Keep this plan as the implementation source for the resumable mutation workstream.
- After a verified slice, update `MAP/behavior-map.md` with concise intent/must-preserve/proof semantics rather than duplicating the plan.
- Update the product-authoring distilled roadmap and vendor runtime verification runbook when the workflow is actually implemented.
- Add a new invariant only if implementation reveals a durable rule not already covered by user-visible atomicity, profile authority, validation affordance, or variant parity.

## Verification gate for this plan

P0 is complete and the user has approved implementation. Proceed one phase at a
time through the lifecycle and verification gate. P1 must retain the aggregate
submit behavior while extraction is reviewed. Browser verification must use
the in-app Browser. The local `/products/create` route was verified with the
store-backed persona on 2026-09-18. If a failed navigation leaves the Browser
on an error interstitial that blocks later navigation, use a fresh tab from the
same in-app Browser binding before diagnosing the server or changing ports.
