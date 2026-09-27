# Multi-tenant promotion-readiness remediation plan

Status: R1–R5 verified and delivered to the story branches. Backend/vendor `release-next` promotion remains unapproved and not performed. Subsidiary closure plan for
`TASK-multi-tenant-architecture-plan.md`. It does not replace or fork the
accepted architecture. Promotion of the backend/vendor tenancy story to
`release-next` remains blocked until this plan is implemented, verified,
merged into the existing `multi-tenant/main` story branches through local
destination-branch merges, and separately approved. The independent Consumer
image-build support commit has since been approved and promoted to Consumer
`release-next` as recorded below.

## Problem statement

The pre-promotion audit found that the main tenancy architecture is present,
but the implementation does not yet satisfy every locked plan condition. One
backend route confuses the authenticated actor with a route-bound target user,
several vendor pages still derive UI authority from literal role names, and two
required negative contract proofs were never added. Infra and Consumer build
delivery were also isolated from their destination branches.

## Confirmed facts

- Backend story `multi-tenant/main` is clean at
  `716a1adecab22b7c729704352093e8eddbd7726f`; backend `release-next` remains
  `108104180a83595ad1fdc7888717fedf1038b3a0`.
- Vendor story `multi-tenant/main` is clean at
  `bba23242f1807a9c99724758604e7834d136ecbd`; vendor `release-next` remains
  `84a2ffccd8181cf5155acebcf36f518407f514dd`.
- The store API is registered under `api/v1/vendor/{user}`. Its tenancy
  middleware validates the authenticated user, but `StoreController::store()`
  provisions the independently route-bound user. `StoreCreateRequest` always
  authorizes and computes uniqueness exemptions from the authenticated user.
  Existing tests pass the same UUID as caller and target and contain no
  cross-user denial.
- Vendor `workspace-capabilities.ts` is the intended centralized presentation
  guard, but orders, product imports and store-onboarding settings retain
  direct `admin`/`super-admin` checks.
- Consumer regression tests were updated for required `stores.tenant_uuid`,
  but none asserts that public buyer payloads omit tenant membership, staff
  role or authorized-store projections.
- `AdminTicketPolicy` still permits only platform admin/super-admin, but the
  controller suite tests only the successful admin path. It does not prove
  tenant staff and vendors cannot index, show, comment on or transition raw
  tickets.
- Infra host feature `ebff74445bfdda4619d41e1fb5bde2117a360d1d` is locally
  merged and pushed to `bazzarify-config` at
  `7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96`. Consumer image commit
  `4d3eb129055319f5ae234fd9b31dd95b8456df2c` is locally merged and pushed to
  Consumer `release-next` at `3b063529efc8b312edab2bdb02f99bae8fc2db8e`.

## Promotion re-audit facts — 2026-09-27

- Backend `multi-tenant/main` at `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`
  and vendor `multi-tenant/main` at `bba23242f1807a9c99724758604e7834d136ecbd`
  still match local, tracking and live refs; their `release-next` refs remain
  `108104180a83595ad1fdc7888717fedf1038b3a0` and
  `84a2ffccd8181cf5155acebcf36f518407f514dd` respectively. Treat these as
  checkpoints to refetch, not fixed implementation bases.
- `ResolveTenantOrPlatformContext` sets a validated `TenantContext` on selected
  tenant requests. `StoreController::store()` instead calls
  `TenantProvisioning::membershipForStoreSetup($lockedUser)` without that
  context. The service rejects `memberships->count() > 1` even when the request
  has selected an authorized tenant. `TenantProvisioningTest` expects this
  rejection; it is contrary to the accepted multi-membership and R1
  selected-tenant contracts. The failure blocks a vendor with two accepted
  memberships and no owned store from setting up the one store in the selected
  tenant. It is a functional denial, not evidence of cross-tenant access.
- R4 explicitly calls for authenticated in-app Browser completion of solo
  first-store setup and accepted invited-vendor setup. The recorded Slice G
  Browser cases cover workspace/dashboard roles, but neither creation path.
  The earlier R4 matrix's blanket pass and promotion-ready wording are
  superseded until these two proofs and the backend correction pass.

## Execution checkpoint

- R1 is implemented on backend. Feature commit
  `3053fd1cf7716936cf229914e70cd37184ba6484` was originally merged at
  `820b33e1b2fbcc35b8929c57ada0896392d02b6e` and remains an ancestor of the
  current local, tracking and live story tip
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`. Caller/target equality is
  enforced while retaining the existing route shape; focused authorization
  tests, PHPStan and Pint passed.
- R2 is implemented on vendor. Feature commit
  `cefcd06c404501e0639af946008a5d803f888c74` is an ancestor of local,
  tracking and live `multi-tenant/main` merge
  `bba23242f1807a9c99724758604e7834d136ecbd`. Operational page authority now
  comes from the existing workspace capability domain; focused Bun tests,
  TypeScript, lint, Prettier and production build passed.
- R3 is implemented on backend. Feature commit
  `37fdf1c64583f7f72764c0b9b5bb11dd1b472512` is an ancestor of the local,
  tracking and live backend `multi-tenant/main` merge
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`. Buyer product/category/cart/order
  payload omission and raw-ticket denial/no-mutation proofs pass; focused
  suites total 3 tests / 110 assertions. No public response, schema or
  authorization implementation changed.
- Backend/vendor `release-next` refs were not changed. During R4, the
  independent Consumer image feature was separately promoted to Consumer
  `release-next` at `3b063529efc8b312edab2bdb02f99bae8fc2db8e`. The infra
  feature is delivered to `bazzarify-config`. R4 selected-tenant store setup
  and Browser evidence are closed by the checkpoint below; neither backend nor
  vendor `release-next` has received the tenancy story.
- Paired execution evidence is in
  `TASK-multi-tenant-promotion-readiness-remediation-implementation.md` and
  `TASK-multi-tenant-promotion-readiness-remediation-verification.md`.

### R4 closure checkpoint — 2026-09-27

- Backend feature commit `82ff9a63ccfe20920ab45ea35979e6a0de3502c3` was
  locally merged with `--no-ff` into backend `multi-tenant/main` at
  `716a1adecab22b7c729704352093e8eddbd7726f` and pushed from that destination
  branch. Local, tracking and live refs match; the feature is an ancestor and
  the backend worktree is clean. Backend `release-next` remains
  `108104180a83595ad1fdc7888717fedf1038b3a0`.
- Store setup uses the validated selected `TenantContext`, locks and rechecks
  that exact active membership and tenant, and still requires first-store
  middleware scope plus zero memberships for solo bootstrap. Existing owner,
  category, invitation, one-store, and denial behavior remains covered.
- Direct tenancy/store API tests pass: 13 tests / 72 assertions. The complete
  backend suite passes: 356 tests / 1,978 assertions, 3 skipped. PHPStan,
  changed-path Pint and Octane reload pass.
- In-app Browser solo and accepted-invite setup each reached Store Created,
  retained the expected selected workspace on reload, assigned the configured
  12 categories, and advanced onboarding to `ready`. No new console errors or
  warnings appeared on the final reloads. The QA fixtures were removed; the
  residue audit confirmed zero users, stores, tenants, memberships, domains,
  onboarding rows, permission pivots, category links, assignments, or tokens.
- Vendor source required no change. Vendor `multi-tenant/main` remains
  `bba23242f1807a9c99724758604e7834d136ecbd`, and vendor `release-next`
  remains `84a2ffccd8181cf5155acebcf36f518407f514dd`.
- Backend/vendor story-to-`release-next` promotion remains a separate user
  approval gate; this R4 closure made neither promotion.

## Root cause analysis

Slice verification emphasized implemented happy paths, broad full-suite
regression and runtime behavior. Closeout did not maintain a requirement to
evidence matrix mapping every locked plan statement to its owning code and at
least one positive or negative proof. That allowed four gaps:

1. a pre-existing route parameter was treated as an identity rather than an
   untrusted target;
2. centralized capabilities were introduced without a final exhaustive scan
   and conversion of all listed pages;
3. broad buyer and ticket regressions were counted as substitutes for the
   explicit negative assertions in the plan;
4. runtime-success feature commits were recorded without resolving their
   destination-branch delivery state.

## Assumptions and locked decisions

- Store setup remains self-service for the authenticated vendor. The existing
  route may retain `{user}` temporarily for URL compatibility inside the story,
  but the backend must require route user equals authenticated user. Prefer
  removing the redundant target parameter and updating the sole vendor caller
  if route inspection proves there are no other consumers. Do not create a
  general tenant-admin impersonation path.
- Named-vendor onboarding remains invitation-first. An invited vendor creates
  its own store in the selected tenant after accepting membership. Tenant-admin
  does not submit another user's store form through this endpoint.
- Backend policies remain authority. Vendor capabilities control route and UI
  affordances and must mirror, not replace, backend authorization.
- Buyer responses remain cross-tenant marketplace responses and expose store
  identity needed by products/orders, never tenant staff or membership data.
- Raw tickets remain platform admin/super-admin only.
- No compatibility alias, dual route authority or legacy role-check fallback
  may remain after the affected local callers are converted.

## Ordered implementation slices

### Slice R1 — close store-provisioning authority

Owning repository: backend. Create a new feature branch from the verified
backend `multi-tenant/main` story tip.

1. Trace every caller of the store-create route and choose one canonical
   identity contract:
   - preferred: remove `{user}` from store creation and derive the target from
     `StoreCreateRequest::user()`; or
   - if the route parameter must remain within this story, authorize exact
     caller/target equality before validation or mutation.
2. Make request uniqueness checks and controller locking use the same canonical
   authenticated user.
3. Bind selected-tenant store setup to the resolved request context. A vendor
   with an accepted membership may create its one owned store only in that
   selected tenant; first-store bootstrap may create one private tenant only
   for the authenticated storeless vendor.
4. Preserve invitation-first named-vendor onboarding, one-store vendor
   ownership, platform-curated onboarding category defaults and idempotent
   retries.
5. Remove the full request-header debug log from store creation so bearer and
   session headers cannot enter application logs.
6. Add API tests for self bootstrap, accepted invited-vendor setup, retry,
   missing category configuration, caller/target mismatch, foreign selected
   tenant, inactive invitation/membership and an actor attempting to provision
   a consumer or another vendor.

Gate: every cross-user attempt fails before tenant, membership, role, store,
category or onboarding mutation; transaction rollback is asserted.

### Slice R2 — finish vendor capability conversion

Owning repository: vendor. Create a new feature branch from the verified
vendor `multi-tenant/main` story tip after R1's contract is fixed.

1. Extend the existing `WorkspaceCapabilities` contract with precise
   capabilities for whole-order management, cross-store import management and
   platform store-onboarding settings.
2. Convert the remaining literal checks in orders list/detail, product imports
   list/new, store-onboarding settings and any additional exhaustive scan hit.
3. Reuse `requireWorkspaceCapability`/`getWorkspaceCapabilities`; do not add a
   second role helper or page-specific role arrays.
4. Update the store-create action if R1 removes the redundant route user.
5. Expand the existing Bun capability tests across platform super-admin,
   platform admin, vendor, tenant-admin, sales-manager, operator and unselected
   workspace cases. Add page/action coverage where a capability changes data
   fetching or mutation affordances.

Gate: outside the centralized capability and workspace-domain definitions,
the listed operational pages contain no direct role-name authorization logic;
backend denial remains effective for direct requests.

### Slice R3 — add the missing negative contract proofs

Owning repository: backend, with Consumer/mobile verification only if a public
response contract changes.

1. Add buyer API tests that seed tenants, memberships and staff roles, then
   prove public product/category/cart/order responses still resolve products
   and orders by store while omitting tenant memberships, staff roles,
   permission pivots and authorized-store projections.
2. Add raw ticket API denial tests for vendor, tenant-admin, sales-manager and
   operator across index, show, comment and transition. Assert no comment or
   status mutation occurs.
3. Retain positive platform-admin/super-admin ticket tests and vendor draft
   review-state projection tests.
4. If tests reveal leakage, correct serialization/query boundaries in the
   owning backend controller/resource rather than filtering it only in the
   Consumer or vendor client.

Gate: explicit positive and negative assertions satisfy sections 5, 7 and 8
of the accepted architecture plan.

### Slice R4 — delivery and final promotion-readiness audit

Owning repositories: backend, vendor, Consumer, infra and Brain.

1. Run the complete backend suite, focused R1/R3 suites, PHPStan and
   containerized Pint through the infra-declared FrankenPHP service.
2. Run vendor Bun tests, typecheck, lint, format/diff checks, production build
   and authenticated in-app Browser checks for self store setup, invited vendor
   setup, capability navigation, platform dashboard and tenant switching.
3. Run Consumer declared Bun tests/typecheck/lint/build and mobile declared Bun
   regression/native smoke because buyer contracts are an explicit gate.
4. From each repository root, scan the complete story diff for dead exports,
   stale one-store projections, direct operational role checks, legacy route
   aliases, TODO/FIXME residue and unpaired reports.
5. Produce a requirement-to-evidence table covering every locked capability
   and negative boundary in the parent plan. A green broad suite cannot replace
   a missing named assertion.
6. Reconcile delivery branches separately:
   - feature-to-backend/vendor `multi-tenant/main` requires explicit approval,
     local `--no-ff` destination merge, verification and destination push;
   - infra feature-to-`bazzarify-config` was separately approved, locally
     merged and pushed; local, tracking and live refs agree;
   - Consumer image-fix delivery was approved, locally merged and pushed to
     Consumer `release-next`; the destination and source ancestry were
     reconciled;
   - story-to-backend/vendor `release-next` remains a later, separate explicit
     approval after every local/tracking/live ref and ancestry check passes.

Gate: no open defect or unproved locked requirement; all owning worktrees clean;
feature commits are ancestors of their locally merged destinations; local,
tracking and live refs agree. Preserve the already documented pre-existing
infra operator artifacts; they are not session residue and must not be staged
or removed. The requirement-to-evidence matrix and residue scan are now
recorded in the paired verification report. Present separate backend and
vendor `release-next` promotion gates; do not merge either without its own
explicit approval. The re-audit below reopens this gate; the prior matrix is
evidence of completed checks, not a current pass for the whole requirement.

### R4 closure — selected-tenant store setup and missing Browser proof

Owning code: backend, with vendor contract/UI verification and Brain evidence.
Luna can execute this bounded closure from the accepted architecture and this
existing plan; do not create a second tenancy plan or redesign role powers.

1. From the backend and vendor Git roots, fetch and reconcile the story and
   `release-next` refs, inspect worktrees and verify the code anchors above.
   Start a backend feature branch from the verified backend `multi-tenant/main`
   tip. Keep vendor on its story branch for verification unless an actual
   transport/UI defect requires a paired vendor feature branch. Neither
   application `release-next` changes during this closure.
2. Keep the existing store-create route and authenticated actor/route-target
   equality. `ResolveTenantOrPlatformContext` already places
   `TenantContextResolver::REQUEST_ATTRIBUTE` on selected-tenant requests and
   marks true solo bootstrap with `REQUEST_ATTRIBUTE = first-store-bootstrap`.
   Have `StoreController::store()` pass the resolved scope/context into
   `TenantProvisioning::membershipForStoreSetup()`. For a tenant request,
   require context actor equals the locked owner, re-read the specifically
   selected membership under the store transaction, and require it and its
   tenant still active. Never choose the first membership or reject solely
   because a second membership exists. For solo bootstrap, require the
   middleware's first-store scope and no existing membership; preserve one
   atomic private tenant/membership/store/category/onboarding outcome.
   Continue to deny any attempt to create a second owned store, change an
   existing store's tenant, or use tenant-admin/consumer impersonation.
3. Correct the service test that currently treats two memberships as an
   unconditional denial. Add direct store-create API proof that a vendor with
   two active memberships and no owned store can choose one tenant and create
   only there. Prove missing, foreign, inactive and mismatched host/selected
   contexts fail before mutation; prove existing-store cross-tenant retry,
   other-user route target, tenant-staff and consumer denials. Preserve
   invited-vendor acceptance, solo bootstrap, configured category grants,
   idempotent retry and missing-category transaction rollback tests. Assert
   tenant, membership, role, store, category and onboarding counts/status on
   denied paths rather than checking only the HTTP code.
4. Inspect the existing vendor `actionSetBusinessAndEmail()` and
   `authAxiosInstance()` transport. It already forwards the selected UUID on
   neutral hosts and the request host for tenant-host resolution. Change the
   vendor only if the new direct API and Browser proofs expose a real mismatch;
   if changed, update its Bun tests and backend/vendor contract together.
5. Use the in-app Browser with isolated, clearly named local QA users to
   complete solo first-store setup and accepted invited-vendor setup through
   the actual UI. Verify selected workspace, created store, onboarding/category
   state, navigation and console, then confirm resume/reload where relevant.
   Reuse the declared vendor Bun runtime and existing services. Do not run a
   seeder that resets another persona's stores without the required approval;
   keep fixture creation and cleanup explicit in the verification report.
6. Run focused backend store/tenancy tests, the full backend suite, PHPStan and
   changed-path Pint through the infra-declared FrankenPHP service. Run vendor
   Bun tests, typecheck, lint, format and build if its source changes; still
   perform the named Browser checks if it does not. Reuse the existing
   Consumer/mobile proof at unchanged refs unless a public buyer contract
   changes. Recheck diff, dead exports, migration/alias/role-check residue and
   paired reports from each affected repository root.
7. Update this plan's execution checkpoint, the paired implementation and
   verification reports, and `MEMORY/ACTIVE_CONTEXT.md` with actual results.
   Correct the R4 matrix's store-setup result and readiness verdict. Commit
   the verified feature and merge it locally into backend `multi-tenant/main`
   under the standing story authorization and the Brain Verification Gate;
   push that destination and reconcile local/tracking/live refs. If vendor
   changes, deliver its feature through its own local story merge and checks.
   Present separate backend and vendor story-to-`release-next` gates only after
   both the code path and named Browser paths pass. Each release merge needs
   its own explicit approval and local destination-branch merge.

Closure gate: a selected active tenant determines a multi-member vendor's one
store without widening ownership; denied paths leave no tenant/store/category
or onboarding mutation; both named Browser flows complete; all required
checks and the corrected requirement matrix pass. Until then, no backend or
vendor `release-next` promotion.

### R5 proof-integrity closure — Luna handoff (2026-09-27)

This is a test/evidence correction on top of the completed R4 behavior, not a
new tenancy design. The pre-promotion Sol audit found that
`Modules/Vendor/tests/Feature/StoreCreationTransactionalOnboardingTest.php`'s
missing/foreign/inactive/host-mismatch denial test queries `model_has_roles`
with `model_id` and `User::class`. The canonical permission migration uses
`model_uuid` (`config('permission.column_names.model_morph_key')`), and
`AuthManagementServiceProvider` maps the user morph identity to `users`.
SQLite treats Laravel's quoted unknown `model_id` as a string, so both pivot
counts were zero while the test passed. A temporary correction of the column
plus a nonzero baseline assertion failed at 0 versus 2, exposing the second
morph-type error. That temporary edit and its empty feature branch were
removed; the backend story remains clean at `716a1adecab22b7c729704352093e8eddbd7726f`.

Luna's ordered work:

1. Fetch/reconcile backend and vendor story/release refs from their own roots;
   use the current backend `multi-tenant/main` tip as the base for a new backend
   feature branch. Keep vendor source unchanged unless a verified defect
   requires it. Do not touch either `release-next`.
2. In the named denial test, select the permission morph key from configuration
   and the user morph type from `$vendor->getMorphClass()`. Snapshot the actual
   vendor role pivots, including `team_uuid` and `role_uuid`, in stable order;
   assert the baseline contains the two assigned tenant roles. After **each**
   missing, foreign, inactive and mismatched-host request, assert the exact
   pivot snapshot and tenant/membership/store/category/onboarding state remain
   unchanged. This prevents an empty or zero-to-zero comparison from passing.
   Avoid a schema-only or hardcoded-type assertion that misses Spatie's
   polymorphic mapping.
3. Rerun the focused store/provisioning API suites through the existing infra
   FrankenPHP service. Run the complete backend suite, configured PHPStan,
   changed-path Pint, `git diff --check` and a scoped residue audit. No runtime
   reload or Browser fixture is required for a test-only change; reuse the R4
   Browser evidence at unchanged product/UI refs. If a stronger assertion
   reveals actual mutation, fix it on this feature branch and repeat the
   behavior verification, including Browser if product code changes.
4. Correct the current-status text in the parent architecture plan, this
   plan, the existing paired remediation reports and `MEMORY/ACTIVE_CONTEXT.md`.
   Preserve the earlier R4 verification as historical evidence but do not
   claim its pivot no-mutation proof was valid. Update the matrix row with the
   exact repaired assertions and outcomes. Re-audit the complete story diff
   and verify all locked requirements have named, effective proof before
   declaring promotion ready.
5. Present the Brain Verification Gate. After the required sign-off, commit
   and push the backend feature, merge it **locally** with `--no-ff` into the
   existing backend `multi-tenant/main`, run post-merge checks, push the story
   destination, and reconcile local/tracking/live refs and ancestry. Commit
   and push the corrected Brain evidence under its gate. Stop before backend
   or vendor `release-next`; each promotion requires separate approval.

R5 gate: the baseline pivot snapshot is nonempty, every denied request leaves
it unchanged, focused/full checks pass, Brain evidence is internally current,
both application story worktrees are clean, and live story refs match. The
vendor story can retain its previous green checks because its source is
unchanged. A passing suite alone does not close this gate.

R5 closure: backend feature `0a7fb0ccb2ac54ea164377faff6abfee57f7f5cf`
was locally merged with `--no-ff` and pushed as backend story
`ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`. The effective pivot and
persisted-state proof, checks and residue audit are in the paired reports.
Both application stories are clean; local, tracking and live story refs agree.
No product code or vendor source changed, so the R4 Browser proof remains
applicable. Neither `release-next` promotion was performed.

## Affected modules and files

- Backend: `Modules/Vendor/routes/v1/store.php`, Vendor route provider,
  `StoreController.php`, `StoreCreateRequest.php`, `TenantProvisioning.php`,
  tenant context accessors and store/onboarding feature tests.
- Backend contracts: Consumer buyer controllers/resources and tests;
  AdminWorkflow policy/controller tests and any serializer exposed by a failing
  leakage assertion.
- Vendor: `workspace-capabilities.ts`, its Bun tests, orders pages, import
  pages, store-onboarding settings and `store-actions.ts` if the route changes.
- Infra/Consumer: existing isolated image/host feature diffs only; do not mix
  unrelated code into R1–R3.
- Brain: this plan, paired implementation/verification reports, active context
  and parent-plan execution checkpoint after verified completion.

## Side effects and safeguards

- Removing `{user}` changes an internal vendor API path. Producer and sole
  known vendor caller must change atomically; search all sibling consumers
  before deletion.
- Existing users with multiple memberships must use the resolved selected
  tenant; do not fall back to the first membership.
- Capability refactoring must not grant new backend actions. It only removes
  presentation-level role duplication.
- Negative payload tests should assert forbidden field families and public
  schema, not implementation-specific ordering.
- Infra local ignored `mysql/` and `nginx/sites/main-site.conf` remain operator
  artifacts and must not be staged, deleted or used as delivery inputs.

## Verification and documentation impact

- Verification is chunked because R1 is a security boundary, R2 is a vendor
  contract/UI refactor, R3 is contract proof, and R4 is cross-repository
  delivery. Each slice follows its own Verification Gate.
- Update `MAP/behavior-map.md` only if the canonical store-create route changes;
  the durable invariant remains actor-authorized self provisioning.
- Update backend/vendor route maps if concrete route/file anchors change.
- Record the audit miss as a Brain mistake only after implementation confirms
  the corrective rule: pre-promotion audits require an explicit
  requirement-to-code-and-negative-proof matrix.
- Do not mark the parent multi-tenant task promotion-ready until R1–R5 are
  complete and the final audit finds no open item.

## Worker handoff

The R5 worker handoff above is completed. R1–R4 delivery checks remain
historical inputs; neither backend nor vendor `release-next` promotion is
authorized by this closure. Each requires its own approval and local merge.
