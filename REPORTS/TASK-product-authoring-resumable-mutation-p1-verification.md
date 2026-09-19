# Product authoring resumable mutation P1 — verification checkpoint

Date: 2026-09-19
Status: implementation and Verification Gate complete; Browser create/edit
verification passed with a disposable local fixture, which was archived after
verification.

## Problem statement

P1 extracts the existing product create/edit UI into shared presentation
components while preserving the single aggregate mutation request. P0's frozen
draft, private edit revision, media staging, conflict, and finalizer contract
remains the authority for later phases; this P1 slice adds none of that draft
behavior.

## Confirmed facts

- The approved plan is
  `REPORTS/TASK-product-authoring-resumable-mutation-flow-plan.md`. Its P1
  boundary is a behavior-preserving vendor UI extraction before persistence.
- The vendor branch is
  `codex/product-authoring-resumable-mutation-p1` at `abd1a48`, equal to the
  fetched `origin/product-authoring-pluggable-families` story ref. The worktree
  was clean before implementation; the P1 changes are committed on
  `496e650`.
- The backend branch is `codex/td-pa-004-phpstan-cleanup` at `f0ea052`, equal to
  its fetched `origin/codex/td-pa-004-phpstan-cleanup` ref. Its worktree is
  clean; P1 made no backend changes.
- Both `Create.tsx` and `Edit.tsx` previously contained duplicated form
  composition. Both already used the same typed
  `ProductAuthoringController` hook contract and one aggregate submit handler.
- After signing out and using the local ready-vendor login through the Browser,
  the refreshed session exposed both assigned verification categories and
  `/products/create` rendered normally.
- A disposable draft fixture named `P1 UI Verification Fixture 20260919` was
  created under `Verification Root > Verification Electronics` with SKU
  `P1UIVERIFY20260919`, then opened through its edit route. It was archived
  through the product status menu after verification; no source or backend
  fixture seeder was used.

## Assumptions

- P1 is limited to the vendor UI; the backend, consumer, mobile, and import
  contracts stay untouched.
- Existing hook groupings and the finite authoring renderer registry are the
  state and trusted-renderer boundaries for this extraction. New draft state,
  autosave, review, and commit behavior belong to later approved phases.

## Root cause analysis

Create and edit had parallel page-level markup with mode-specific differences
for SKU editability, category locking, staged image-removal explanations,
option-mode restrictions, and a few section labels. The controller itself was
already shared, but its typed state groups were unpacked by both pages. Field
visibility also had a meaningful loading-state difference: create showed
baseline fields before the category schema loaded, while edit hid them.

## Affected modules

- `bazzarify-vendor`: create/edit adapters, shared authoring form sections, and
  an explicit create/update field-visibility helper with a focused regression
  check.
- `backend`: reconciled only; no files changed.
- `brain`: verification report and active-context checkpoint updated after the
  Browser Verification Gate.

## Solution strategy

- Route both page adapters through `ProductAuthoringForm`, passing the existing
  controller and an explicit `create` or `update` mode.
- Keep the same section order and aggregate `submissionState.handleSubmit`.
  Preserve the mode-specific copy, disabled SKU, category lock, image-removal
  staging, and option-mode messaging.
- Make schema-loading visibility explicit in `isAuthoringFieldVisible` and
  test the create/update difference.
- Continue using the existing fixed renderer registry and `ProductDetail`;
  backend schema values cannot provide executable component names.
- Structural review: ownership remains in `bazzarify-vendor`; form rendering
  stays separate from backend persistence. No API, import, buyer, or runtime
  contract changed. Existing runbooks remain valid.

## Side effects

- The Browser created one disposable local draft and attached the existing
  `public/scooter.png` asset; the draft was archived after verification. No
  API contract, database schema, or session credential was changed.
- The vendor dev server is running on port 3001 for the current verification
  checkpoint. The local Compose backend services were already running and
  were not changed.
- The active product list shows the fixture as `ARCHIVED`. The archived product
  view emitted an existing `ProductInspectionView` imageUrls `undefined.map`
  runtime error while reloading the archived record; this is outside the P1
  extraction and is retained as a follow-up boundary.

## Verification steps

- TDD red/green: the new field-visibility assertion failed before the helper
  existed and passed after implementation.
- `bun tests/productAuthoringFieldVisibility.test.ts` — passed.
- `bun tests/productAuthoringSchema.test.ts` — passed.
- `bun tests/productOptionlessSku.test.ts` — passed.
- `bun run lint` — passed.
- `bun run format:check` — passed after formatting the changed files.
- `bun run build` — passed, including TypeScript and Next route compilation.
- `git diff --check` — passed.
- In-app Browser: after a UI logout/login refresh, create rendered with the
  assigned category picker. The fixture saved successfully after attaching
  `public/scooter.png`; the product list exposed its UUID and Edit action.
  Edit reloaded the persisted name, SKU, description, highlights, box items,
  category, image, and no-options internal SKU. The edit-only SKU disabled
  state, category reassignment lock, staged image-removal copy, and option-mode
  lock all rendered. Browser console logs were empty during create/edit.
- Cleanup: the fixture was archived through the existing Status menu and the
  product list confirmed `ARCHIVED`. Reloading its archived view exposed the
  pre-existing `ProductInspectionView` `imageUrls` undefined-map error; no P1
  file was implicated.

## Verification Gate

Touched vendor files:

- `Create.tsx` and `Edit.tsx` now provide mode-specific hooks and payloads to
  the shared form.
- `ProductAuthoringForm.tsx` owns the shared presentation sections and keeps
  create/update differences explicit.
- `productAuthoringRenderer.ts` defines the mode-aware loading fallback used
  by both pages.
- `tests/productAuthoringFieldVisibility.test.ts` protects the pre-schema
  create/update visibility difference.

Static checks, production build, and authenticated create/edit Browser
verification pass. The remaining scope boundary is the unrelated archived
product inspection runtime error described above. P1 code and this report are
ready for review; no release-next merge or backend change is included.
