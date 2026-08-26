# Vendor onboarding and product-authoring branch reconciliation

## Problem statement

The vendor repository contains a completed vendor-onboarding implementation
branch alongside the active product-authoring story and P5 phase branches. The
onboarding branch must remain recoverable and synchronized without allowing its
unrelated changes to bypass the product-authoring phase gates.

## Confirmed facts

### Source branch and synchronization

- Source repository: `/Users/apache/techbizz/bazzarify-vendor`
- Source branch: `codex/vendor-onboarding-state-machine`
- Source HEAD: `e9dc9e5b83a7be1d9d9fc1a710f1e6ba2b13602e`
- Remote branch: `origin/codex/vendor-onboarding-state-machine`
- Remote HEAD: `e9dc9e5b83a7be1d9d9fc1a710f1e6ba2b13602e`
- Upstream relationship: `0` commits ahead and `0` commits behind
- The vendor worktree was clean during inspection. No source push was
  necessary because there were no unpushed commits.
- The source branch remains present locally and remotely. It must not be
  deleted until the semantic reconciliation described below is verified.

### Active product-authoring branches

- Vendor story branch: `product-authoring-pluggable-families` at
  `7dfba44`.
- Vendor P5 phase branch:
  `product-authoring-pluggable-families-p5-vendor-dynamic-authoring-renderer`
  at `b3f4602`.
- Backend story branch:
  `product-authoring-pluggable-families/main` at `c8eb7f5`.
- P5 is still a phase branch. It has not been merged into the vendor story
  branch or `release-next`; those are separate approval boundaries.

### Vendor self-onboarding already covered by story/P5

The active vendor story/P5 tree already contains these behaviors:

- `/onboarding` route with a server-fetched, typed onboarding surface;
- progress percentage, completed/total steps, and estimated remaining steps;
- canonical onboarding status steps and current/locked/complete state;
- backend-provided next-action title, description, and action link;
- task list with stable task keys and repair actions;
- recent activity list with stable event keys and timestamps;
- dashboard readiness redirect: a forbidden dashboard summary redirects to
  `/onboarding`, and a ready vendor entering the onboarding surface is
  redirected back to the backend-provided dashboard target.

Evidence in the active P5 tree:

- `src/app/(auth)/onboarding/page.tsx`
- `src/modules/vendor/domain/actions/getVendorOnboardingSurface.ts`
- `src/modules/vendor/domain/schemas/onboarding-surface.ts`
- `src/modules/dashboard/components/server/DashboardContainer.tsx`

These behaviors must be preserved as the existing self-onboarding authority;
the admin slice must consume compatible projections rather than create a second
onboarding state machine or readiness resolver.

### Behavior unique to the old onboarding branch

The old branch adds the focused admin visibility slice that is not present in
the current vendor story/P5 branch:

- admin vendor-list onboarding state in
  `src/modules/admin/users/components/client/UsersServerTable.tsx`;
- admin vendor-list next action in the same table definition;
- admin vendor-detail `Onboarding` tab in
  `src/modules/admin/users/components/server/UserDetailView.tsx`;
- admin vendor-detail onboarding state and product-authoring readiness in the
  same detail view;
- the corresponding admin index/detail payload schema fields and compatibility
  reads required by those views.

### Unrelated old-branch changes

The old branch is not a clean admin-only phase branch. It also contains changes
that must not be blindly merged into P5, the story branch, or `release-next`:

- dependency and lockfile updates from `b834418` (`package.json`, `bun.lock`);
- slider response/schema/form changes from `e9dc9e5`;
- vendor list/table, detail-layout, pagination, and shared table/container
  changes from `5d7c714` and `e9dc9e5`;
- product/category page and product-editor-adjacent changes;
- unrelated styling, TypeScript configuration, and shared component changes.

The old branch contains seven commits after the release baseline, so future
integration must select behavior and files deliberately rather than merge or
cherry-pick the branch wholesale.

## Root cause analysis

The onboarding branch was developed before the product-authoring story/P5 flow
became the active continuation. Its self-onboarding work overlaps the current
vendor lifecycle surface, while its admin list/detail visibility work remains a
separate consumer of the canonical onboarding projection. Treating the branch
as one mergeable unit would reintroduce unrelated UI, dependency, schema, and
tooling changes into a gated product-authoring phase.

## Affected modules

- Vendor onboarding route, surface action, and onboarding schema.
- Vendor dashboard readiness guard and lifecycle navigation.
- Admin user list and user detail UI.
- Admin index/detail API response schemas.
- Product-authoring P5 renderer and its story-branch merge boundary.

## Solution strategy

The integration sequence is:

1. Continue product-authoring P5 on
   `product-authoring-pluggable-families-p5-vendor-dynamic-authoring-renderer`.
2. Complete and present the P5 Verification Gate.
3. Merge P5 into the vendor story branch only after explicit approval.
4. Create a focused admin-onboarding-visibility branch from the updated story
   branch.
5. Port only the missing admin list/detail behavior from
   `codex/vendor-onboarding-state-machine`.
6. Preserve the current story/P5 architecture, backend-owned schemas,
   category/profile authority, stable table-key patterns, and product-authoring
   renderer.
7. Keep the old source branch available until semantic reconciliation and
   verification are complete.
8. Do not merge or cherry-pick the entire old branch into P5 or `release-next`.

## Verification requirements

Before the focused admin branch is considered reconciled, verify:

- vendor `/onboarding` page for incomplete and ready personas;
- admin vendor list state and next-action rendering;
- admin vendor detail onboarding tab, state, and readiness;
- backend producer and vendor Zod schema alignment for index/detail payloads;
- browser console is clean;
- all mapped React children and table columns have stable unique keys;
- vendor typecheck, lint, tests, and production build;
- focused browser smoke coverage for the existing self-onboarding behavior and
  the new admin visibility behavior;
- no story/P5 or `release-next` merge occurs without its explicit approval
  boundary.

## Side effects and safeguards

- No vendor source code was changed by this reconciliation checkpoint.
- No vendor source push was needed; the source branch is already synchronized.
- No branch was merged, cherry-picked, deleted, force-pushed, or rewritten.
- The old source branch must not be deleted until the admin behavior has been
  ported, the semantic comparison is complete, and the verification gate has
  passed with explicit approval.

## Verification steps completed

- Read the Brain kernel, architecture/vendor route maps, product-authoring
  roadmap, implementation plan, and P5 continuation checkpoint.
- Confirmed the vendor source branch exists and tracks
  `origin/codex/vendor-onboarding-state-machine`.
- Confirmed source HEAD and remote HEAD are both `e9dc9e5`.
- Confirmed the source branch is `0/0` ahead/behind and has no unpushed
  commits.
- Compared the old branch's touched paths and commits against the release
  baseline and active story/P5 refs.
- Confirmed the active P5 tree contains the self-onboarding route, surface
  contract, task/activity rendering, and dashboard readiness redirect.
- Confirmed the old branch's admin list/detail onboarding behavior and its
  unrelated dependency, slider/table, product-page, styling, and tooling
  changes.
- Session residue audit passed: no application symbols, aliases, routes, or
  TODO/FIXME placeholders were introduced; this standalone reconciliation
  report is intentionally paired to the roadmap checkpoint rather than being
  an implementation/verification code report.

## References

- Roadmap: `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`
- Product-authoring plan: `REPORTS/TASK-product-authoring-pluggable-families-plan.md`
- P5 checkpoint: `REPORTS/TASK-product-authoring-p5-phase-checkpoint.md`

## Focused admin visibility implementation addendum (2026-08-26)

The focused branch was created from vendor story commit `e9096f8`:
`codex/vendor-admin-onboarding-visibility`. Only the missing admin onboarding
consumer behavior was implemented; the legacy branch was not merged or
cherry-picked wholesale.

Implemented:

- Admin vendor list now renders canonical onboarding state and next action with
  unique structural column keys.
- Admin index and detail Zod payload schemas now accept the backend's nullable
  onboarding projection, including the no-store compatibility shape.
- Admin vendor detail now has Overview, Onboarding, Store, and Access tabs.
- Onboarding state, next action, onboarding UUID, and product-authoring
  readiness are displayed from the backend-owned projection.
- Store readiness falls back to `store.onboarding.product_authoring_ready`,
  matching the current backend serializer instead of treating the optional
  legacy store field as authoritative.

Changed vendor files:

- `src/modules/admin/users/components/client/UsersServerTable.tsx`
- `src/modules/admin/users/components/server/UserDetailView.tsx`
- `src/modules/auth/domain/schemas/payloads/AdminUserIndexPayloadSchema.ts`
- `src/modules/auth/domain/schemas/payloads/AdminUserDetailPayloadSchema.ts`

Verification: TypeScript, ESLint, formatting, production build with
`NODE_ENV=production`, `git diff --check`, API producer/schema alignment, and
the changed-surface React/table key audit passed. The vendor test command exited
successfully but discovered zero executable test cases. At the implementation
checkpoint, browser smoke was blocked by the missing local Playwright Chromium
executable. The legacy source branch remained preserved until browser
verification was restored and semantic reconciliation passed.

## Focused branch merge and runtime reconciliation addendum (2026-08-26)

- The approved focused branch `codex/vendor-admin-onboarding-visibility` at
  `3105157` was merged into the vendor story branch by merge commit `6e4dd18`
  and pushed to `origin/product-authoring-pluggable-families`.
- Browser verification was restored through the running local vendor app after
  applying the two pending authoring migrations and rerunning the approved
  `VendorVerificationPersonaSeeder`.
- Admin `/vendors` rendered onboarding state and next action for the no-store
  vendor. Admin vendor detail rendered the Overview, Onboarding, Store, and
  Access tabs; the Onboarding tab showed `store setup pending`, `create store`,
  and Product Authoring `Blocked`.
- The seeded no-store persona successfully logged in, `/onboarding` rendered
  identity verification as the next action, and `/products/create` rendered
  the `Store Required` guard. No browser console errors or duplicate React-key
  warnings were recorded.
- The legacy onboarding source branch remains preserved. Vendor and backend
  `release-next` branches remain untouched.

## Legacy branch closure addendum (2026-08-26)

Semantic reconciliation is complete. The legacy source branch
`codex/vendor-onboarding-state-machine` at `e9dc9e5` was not merged wholesale:
the story/P5 branch already contained self-onboarding, and the focused admin
visibility behavior was already integrated by `3105157` in story merge
`6e4dd18`. The remaining legacy delta was unrelated or superseded by the
current architecture.

After verifying that no relevant behavior remained unique to the source branch,
the branch was deleted from both the vendor repository and its remote. Vendor
and backend `release-next` branches remain untouched.
