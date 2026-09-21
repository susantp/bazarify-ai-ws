# Product authoring resumable mutation flow — consolidated plan

## Mode and scope

- Mode: `IMPLEMENTATION_IN_PROGRESS` — P0 is frozen, the earlier P1 aggregate
  extraction is verified as groundwork, P2/P3 draft persistence and workflow
  progression are complete, the vendor P4 shell/resume slice is verified, and
  the P5 administrator ticket boundary is implemented and pushed.
- Route: `architecture-change`, with `vendor-ui` and `backend-api` ownership.
- Repositories in scope for implementation: `backend` and `bazzarify-vendor`.
- `brain` owns this plan and the later behavior-map/reconciliation updates.
- `bazzarify-consumer`, `bazzarify-app`, and `bazzarify-docker` are verification or contract-audit participants only unless evidence requires a change.
- The earlier vendor P1 extraction is committed and verified. It preserves the
  aggregate mutation while the durable draft workflow is built; it is not the
  target user experience and will be refactored into the step shell below.

## Problem statement

Product create and edit currently behave as long, aggregate forms. The vendor
components contain duplicated presentation and orchestration, while
`useProductAuthoring` carries product fields, category bootstrap,
specifications, variants, image staging, validation, and final submission in
one large controller. The backend accepts one complete product mutation for
create or update, but has no durable authoring session that records which
category-driven steps are complete.

The intended product is a backend-owned, explicitly saved, resumable mutation
workflow. The user completes a small setup step, saves basic information and a
category, then moves through category attributes/specifications,
category options/variants, media, and review. The UI shows completed, current,
and locked steps and reopens an unfinished draft at its last saved step. The
workflow must support create and edit, product-family-specific steps, private
edit revisions, backend validation, and a final atomic application of the
mutation. Bulk import remains a separate upload/validation/queue workflow, but
its final product persistence should converge on the same authoritative
mutation rules where practical.

## Confirmed facts

### Current vendor boundary

- `Create.tsx` is 424 lines and `Edit.tsx` is 482 lines. They render nearly the same long card sequence with mode-specific differences.
- `useProductAuthoring.ts` is 986 lines and coordinates category selection, authoring schema, product fields, specifications, variants, media, validation, and one final multipart request.
- Create and update currently submit all product, variant, specification, image, and removal data through one request.
- Existing edit image and variant removals are staged in client state until final submission.
- The current authoring schema is backend-produced and versioned as `product-authoring.v1`; it already exposes stable field keys, capabilities, requiredness, validation hints, and unavailable fields.
- The category authoring context already supplies the profile, schema,
  specifications, attributes, and category relationships needed to build the
  category-driven steps. Category attributes/specifications and options must
  precede media because their availability and validation come from the
  selected category.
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
9. Completing the vendor review step submits the draft to an administrator
   review queue. It never publishes a product automatically. Administrator
   review records comments and can request changes or approve the draft;
   approval leaves the resulting catalog product non-public (`PENDING`) until
   a separate authorized publish action.
10. Administrator review is represented by a reusable ticket boundary rather
    than a product-draft-specific review table or controller transition. A
    ticket references its subject entity, type, status, urgency, requester,
    assignee, searchable summary/metadata, and comment/activity records.
    Product review is the first ticket type; future admin work types reuse the
    same queue and filtering contract.

Retention duration, the maximum number of concurrent drafts, and the exact
storage/reaper mechanics are operational policies to settle during P2/P3 after
checking existing configuration and runtime conventions. They do not change
the user-visible step contract.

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

### Reconciled workflow order

The backend workflow exposes this ordered sequence for the initial retail
authoring profile:

1. `setup` — basic identity and category selection;
2. `category_details` — category attributes and specifications;
3. `options` — category-supported option mode, variants, and inventory;
4. `media` — product and variant images;
5. `review` — complete validation and commit readiness.

The backend may mark a step unavailable for a profile, but it must preserve the
dependency order. The vendor renders the returned step state as complete,
current, available, invalid, or locked with a reason.

### Step action semantics

Each step ends with a consistent action footer:

- `Save draft` persists the current step and keeps the user on that step;
- `Save and continue` persists the current step and advances only when the
  step has no blocking errors;
- `Back` returns to a completed or previously saved step without discarding
  values;
- a secondary `Save and exit` action is available when the user wants to leave
  the flow after saving.

The footer also shows `Step N of M`, the number of completed steps, and the
number of remaining steps. This progress summary is returned by the backend
workflow and is based on step status, so it remains accurate after a resume or
when a profile makes a step unavailable.

Completed steps remain visible while later steps are being edited. The shell
shows a compact read-only summary for the last completed step (for example,
the saved product name, SKU, and category while editing category details) with
an `Edit setup` action that returns to that step without discarding later
payloads. The summary is derived from the persisted step payload, not a second
client-only copy.

The first setup save creates the private draft. Later saves update the same
draft and optimistic version. A partial save may retain incomplete values and
return visible section errors; `Save and continue` must not advance past those
blocking errors. While a save is pending, the footer disables duplicate
submissions and shows the last successful save time or a recoverable conflict.

### Draft aggregate

Introduce a `ProductDraft` root under `Modules/ProductManagement` with:

- UUID, owner/store, mode, optional target product UUID;
- captured authoring-profile UUID/version and workflow schema version;
- lifecycle status (`in_progress`, `ready_for_review`, `committing`, `committed`, `abandoned`, `expired`, `conflicted`);
- current step and optimistic version number;
- draft payload for typed section values;
- timestamps, last-saved time, expiry time, and audit actor.

Persist per-step state in a `product_draft_steps` child table keyed by
`(draft_uuid, step_key)`. Each row stores the step position, status, typed
section payload, validation errors, saved/completed timestamps, and the draft
version observed at save time. This makes progress and resume explicit without
creating a second product persistence model. The root draft keeps identity,
profile capture, lifecycle, current step, and the authoritative optimistic
version.

Use draft-owned media staging records for uploaded files and their cleanup state.
Keep the initial scalar/variant step payload intentionally bounded and typed;
introduce further normalized child tables only when query, concurrency, or
media identity requires them. The finalizer, not the draft JSON, remains the
domain persistence authority.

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
    SetupStep.tsx
    CategoryDetailsStep.tsx
    OptionsStep.tsx
    MediaStep.tsx
    ReviewStep.tsx
  hooks/
    useProductDraft.ts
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
  Models/ProductDraftStep.php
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
- save one step explicitly with an optimistic version;
- request full review/validation;
- commit a reviewed draft;
- abandon/cancel a draft;
- resume/list the current user's drafts.

Every governed response uses the existing envelope and every mutation is
retry-safe. A stale version returns a recoverable conflict with the draft
identity and current server version. Authorization is checked on every read and
mutation, not only at draft creation. A draft read returns the current step,
all step statuses, lock reasons, saved section values, progress metadata, and
the available actions so the UI does not infer workflow authority locally.

## Chunked implementation plan

### P0 — Contract and invariant freeze — complete

The approved defaults above freeze the draft/revision model, status
separation, profile capture, media staging policy, conflict behavior, and
finalizer authority. No code was needed for this phase.

### P1 — Shared field ownership and extraction — complete

The earlier behavior-preserving vendor slice moved Create and Edit through a
shared `ProductAuthoringForm`, made schema-loading visibility explicit, and
verified create/edit equivalence with the in-app Browser. Its aggregate submit
and controller remain intact as the migration baseline. This work is recorded
in `REPORTS/TASK-product-authoring-resumable-mutation-p1-verification.md`.

P1 is groundwork, not the final step UX. The next vendor slice must replace
the aggregate composition with the reconciled step shell without duplicating
field ownership or changing the existing finalizer contract.

### P2 — Backend draft persistence — complete

Add `ProductDraft` and `ProductDraftStep`, profile/schema capture,
authorization policy, explicit section save/versioning, active-draft listing
and resume, and retry-safe cleanup. Do not alter live product create/update
behavior. The first persisted setup save captures the selected category and its
authoring profile so later steps can load the exact contract used by the draft.

The backend persistence slice and vendor transport/shell foundation are
implemented on `codex/product-authoring-resumable-mutation-p2`. The persisted
draft, workflow rows, envelope schemas, server actions, stepper, footer
progress counts, completed-setup summary, and Create/Edit resume integration
are verified and remain compatible with the aggregate mutation path.

### P3 — Backend workflow contract

Build the ordered setup → category details → options → media → review metadata
from the authorized profile/capability registry. Add step completion, lock
reasons, section validation, review, and full-aggregate validation without
exposing executable UI decisions.

Use the persisted status enums and workflow service guards for these rules. Do
not introduce a separate state-machine framework or duplicate lifecycle model.

The first progression slice is implemented on backend commit `0483613`:
explicit Save versus Save-and-continue, setup validation, next-step unlock,
locked-step rejection, and optimistic version preservation. Profile-derived
capability availability, review/full-aggregate validation, and finalizer
integration remain in the rest of P3/P5.

### P4 — Vendor step shell and resume

Connect the modular shell and step components to the draft APIs. Add explicit
Save and Save-and-continue state, retry, navigation warning, progress/locked
step visibility, resume cards, and review. Keep validation visible at the
action point. Do not introduce autosave until explicit-save behavior is proven.

P4 shell integration is verified on vendor commit `4e5f774`. Create and Edit
now render the modular draft shell, the footer reports step/completion counts,
completed setup shows a saved product/category summary, and active draft lookup
reopens the persisted current step on a fresh route load. The aggregate form
remains available through its `all` rendering path during migration. The
verified slice does not yet stage media, perform review/full-aggregate
validation, commit a draft, or hydrate every later section payload into the
legacy controller; those remain P5 scope.

### P5 — Private edit revisions and atomic commit

Create edit drafts from a product snapshot, detect stale target changes, stage
media, and commit through the shared finalizer. Completing vendor review
submits the draft to the administrator review queue with no publication.
Administrators can open the submitted draft, add review comments, request
changes, or approve it. Approval commits the product as non-public `PENDING`;
publication is a separate action. The live product remains unchanged until
the reviewed commit succeeds.

The administrator review boundary is now implemented as a reusable ticket
module and pushed. Backend commit `6b79e6e` adds the `AdminWorkflow` module,
ticket/comment persistence, product-review creation and projection, filtered
search/list/detail/update/comment endpoints, and a guarded reversible rename
of `product_draft_reviews` to `DEPRECATED_product_draft_reviews` after the
runtime-reference audit. Vendor commit `b107a91` adds the admin queue, detail
screen, envelope/Zod parity, and admin navigation link. No standalone
state-machine framework was introduced. Full Pint (661 files), full PHPStan,
focused backend tests (7 / 51 assertions), vendor type-check/lint/format/build,
and in-app Browser queue/detail verification passed. The temporary Browser
fixture was removed; the live database contains only the deprecated table name.

P5 media staging is now implemented and verified. Backend commit `bfbc890`
and vendor contract commit `21f30e8` are recorded in the active Brain
checkpoint; the vendor UI adapter is pushed as `821723e` on
`codex/product-authoring-resumable-mutation-p2`. Uploads are
owned by the draft under `drafts/{draft_uuid}/media`, tracked by
`product_draft_media`, exposed through optimistic upload/delete endpoints, and
removed on explicit delete or abandon without creating live image rows. The
vendor schema, route map, server actions, `useProductDraft` controller, and
`ImageUploader` draft adapter now consume the staged-media contract. The
vendor media step displays staged metadata and resumes it after a fresh route
load; the legacy aggregate renderer remains unchanged outside draft mode.

The backend review/finalizer boundary and vendor approval-flow integration are
implemented and verified. Ticket approval commits a create draft or private
edit revision through the existing strategy boundary, leaves the product at
non-public `PENDING`, and cleans draft-owned staged media after success. A
stale edit target is rejected with an explicit conflict while the ticket and
draft remain unchanged. The separate authorized publication action is now
implemented and verified in backend commits `3878bec` and `a3174d1`: only an
administrator can transition `PENDING` to `ACTIVE`, and the generic status
route cannot bypass that boundary. Direct edit finalization/resume coverage
and the admin publication UI are now implemented and verified in backend
commits `d2303af`/`22f5f28` and vendor commit `bed070a`; approval and review remain
non-public and decoupled from publication. The staged media boundary
must remain recoverable until finalizer success or explicit abandon/expiry
cleanup.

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
- Explicit saves must be idempotent and must not create duplicate variants,
  files, or drafts on retry. Any later autosave remains a separate decision.
- Splitting components without first defining state ownership could create divergent create/edit behavior; P1 must prove equivalence before persistence work.
- Backend worker reload and module-first placement remain required for backend slices.

## Verification strategy

### Static and contract verification

- Vendor type-check, lint, production build, stable React keys, and API envelope/Zod parity.
- Backend focused draft state, authorization, version conflict, profile capture, finalizer, media cleanup, and transaction tests; containerized Pint and PHPStan for changed scope.
- Cross-repository producer/consumer audit; confirm consumer/mobile have no accidental dependency on vendor authoring workflow.

### In-app browser verification

Using the in-app browser and seeded vendor personas:

1. start a create draft with setup values and a category;
2. verify the category-details step exposes only the returned attributes/specifications;
3. verify category options/variants appear before media;
4. save, leave, reload, and resume the exact current step and values;
5. verify completed, current, and locked progress states;
6. abandon and recover drafts;
7. create an incomplete draft and confirm review blocks with field-level errors;
8. edit an existing product, save a private revision, and confirm the live product is unchanged;
9. commit the revision and confirm the aggregate update is visible only after success;
10. exercise stale revision conflict and retry;
11. run existing direct create/edit and import regression paths;
12. verify no browser console errors and no orphan staged media after cleanup.

## Documentation impact

- Keep this plan as the implementation source for the resumable mutation workstream.
- After a verified slice, update `MAP/behavior-map.md` with concise intent/must-preserve/proof semantics rather than duplicating the plan.
- Update the product-authoring distilled roadmap and vendor runtime verification runbook when the workflow is actually implemented.
- Add a new invariant only if implementation reveals a durable rule not already covered by user-visible atomicity, profile authority, validation affordance, or variant parity.

## Verification gate for this plan

P0 is complete, P1 through P4, the reusable administrator ticket boundary,
P5 media staging, its vendor UI adapter, the backend review/finalizer approval
boundary, vendor review-state routing, the separate backend publication action,
direct edit finalization/resume coverage, and the admin publication UI are
verified and pushed. Approved products remain non-public until the dedicated
administrator publication action is called, and the generic status route
cannot bypass it.
Draft-owned upload/delete/abandon has no live image side effects, approved
creates/edits remain non-public at `PENDING`, and stale edits fail without
mutating the ticket. The exact fresh-tab edit reload is now verified: a fresh
tab reopened the edit URL after hydration, showed Step 2 current with the
saved setup summary and `Step 2 of 5 · 1 completed · 4 remaining`, displayed
`Draft resumed`, and reported zero console errors. There is no residual
Browser boundary for this slice. Proceed one phase at a time through the
lifecycle and Verification Gate. The in-app
Browser remains mandatory for UI verification. If a failed navigation leaves
the Browser on an error interstitial that blocks later navigation, use a fresh
tab from the same in-app Browser binding before diagnosing the server or
changing ports.
