# Multi-tenant promotion-readiness remediation verification

## Approved release promotion verification (2026-09-27)

- Backend `release-next` merge `6a1112930005c339f6db21425abab15b2791c7b9`
  has parents `108104180a83595ad1fdc7888717fedf1038b3a0` (prior release)
  and `ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e` (story). Post-merge
  backend suite: 356 passed, 3 skipped / 1,979 assertions; configured PHPStan:
  no errors; merge diff check: pass.
- Vendor `release-next` merge `145883157e4de78ae1d55e1e78de64e829df612b`
  has parents `84a2ffccd8181cf5155acebcf36f518407f514dd` (prior release)
  and `bba23242f1807a9c99724758604e7834d136ecbd` (story). Post-merge
  `bun test`: 22 passed / 93 expectations; `bun run build`, `bun run lint`
  and merge diff check: pass.
- Both release destinations were pushed from their local branches. Each
  local, tracking and live remote ref matches its merge commit, each story is
  an ancestor of its release, and both worktrees are clean. GitHub's vendor
  push reported 22 dependency alerts on the repository default branch; their
  relevance to this release was not assessed in this merge verification.

The R1–R5 sections below preserve the pre-promotion checkpoints and proof.

## Problem statement

Verify remediation slices R1–R5, record their story merges, and retain the
separate Consumer and infra delivery evidence. R5 closes the later
proof-integrity audit on the backend story; neither story has been promoted to
`release-next`.

## Confirmed facts

- Backend story is `ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e` after R5;
  R4's historical story tip was `716a1adecab22b7c729704352093e8eddbd7726f`.
- Vendor story is `bba23242f1807a9c99724758604e7834d136ecbd` after R2.
- Vendor local, `origin/multi-tenant/main` tracking and live GitHub
  `refs/heads/multi-tenant/main` all resolve to `bba23242f1807a9c99724758604e7834d136ecbd`.
- Vendor worktree is clean on `multi-tenant/main`; R2 feature commit is an
  ancestor of the story merge. Backend local, tracking and live
  `multi-tenant/main` refs all resolve to
  `ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`. R3, R4 and R5 feature
  commits are ancestors of this local `--no-ff` story history; the backend
  worktree is clean. Backend
  `release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0`.

## Assumptions and root cause analysis

- Existing R1 and R2 policies/capability semantics are preserved; tests check
  their positive and negative role boundaries.
- An initial standalone `tsc` overlapped Next's `.next/types` regeneration and
  reported missing generated page types. After the production build completed,
  standalone TypeScript passed. This was check ordering, not a source defect.

## Affected modules

- R1 backend store provisioning request/controller and feature tests.
- R2 vendor capability policy, five operational pages, workspace switcher and
  capability tests.

## Verification steps and outcomes

### R1 — backend

- Focused `StoreCreationTransactionalOnboardingTest`: 5 passed, 28 assertions.
- Configured PHPStan analysis: 20/20 targets, no errors.
- Containerized Pint on the three changed PHP paths and `git diff --check`:
  passed.
- Feature commit `3053fd1cf7716936cf229914e70cd37184ba6484` is an ancestor of
  backend story merge `820b33e1b2fbcc35b8929c57ada0896392d02b6e`.

### R2 — vendor

- `bun test tests/workspace-capabilities.test.ts`: 4 passed, 60 assertions.
- `bunx tsc --noEmit`: passed.
- Touched-file `bunx eslint`: passed.
- Touched-file `bunx prettier --check`: passed.
- `bun run build`: passed, including Next's TypeScript phase and route
  generation.
- Post-merge focused Bun test and `git diff --check`: passed.
- Direct platform/tenant role-check scan: operational page checks are gone;
  role predicates remain only in centralized workspace/capability domain
  functions.
- Residue scan: no session-authored TODO/FIXME, placeholder, or stub was
  introduced; new capability members are consumed by the target routes and
  covered by the capability tests.
- `bunx tsc --noEmit --noUnusedLocals --noUnusedParameters --pretty false`
  reports existing TS6133/TS6192 diagnostics in untouched files; no diagnostic
  names an R2-touched file.
- Feature commit `cefcd06c404501e0639af946008a5d803f888c74` is an ancestor of
  vendor story merge `bba23242f1807a9c99724758604e7834d136ecbd`. Local,
  tracking and live remote story refs match; worktree is clean.

### R3 — backend negative contract proofs

- `BuyerTenantPayloadIsolationTest`: 1 passed / 83 assertions. Product detail,
  category browse, cart and order responses retain public product/store/order
  identities while excluding tenant membership, role/permission pivot and
  authorized-store projections and private fixture UUIDs.
- `AdminTicketControllerTest`: 2 passed / 27 assertions. Platform admin's
  existing positive path remains green; vendor, tenant-admin, sales-manager
  and operator receive 403 for raw-ticket index, show, comment and transition.
  Ticket status and comment count remain unchanged after the denied attempts.
- Post-merge combined run: 3 passed / 110 assertions. Containerized Pint
  `--test`, `git diff --check`, and the touched-path residue scan passed.
- R3 changed no API producer, schema, policy or runtime behavior, so no
  Consumer/mobile contract update or app smoke was required for this slice.
- Feature commit `37fdf1c64583f7f72764c0b9b5bb11dd1b472512` was locally
  merged with `--no-ff`, pushed via the story destination branch, and verified
  as an ancestor. Local, tracking and live story refs agree at
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`.

## Residual risks and remaining work

- The earlier source re-audit reopened R4 for selected-tenant store setup and
  missing Browser cases; those gaps were closed as recorded below. The later
  proof-integrity audit found a false-green role-pivot assertion. R5 now
  closes it with a nonempty pivot baseline and persisted snapshots after every
  denied request. The matrix below preserves historical R4 evidence; the R5
  correction and current gate result are recorded in the section that follows.
- Backend and vendor story-to-`release-next` merges remain separate approval
  gates. The verified current story/release SHAs are listed below.
- Slice F records the deployment boundary: external wildcard DNS and
  production certificate installation are operator deployment work; the
  application/infra host routing and local cross-tenant behavior are verified.
- Infra retains pre-existing untracked operator files `mysql/` and
  `nginx/sites/main-site.conf`. They were explicitly preserved and are not
  agent-created task residue; all tracked infra changes are committed and
  pushed.

## R5 effective proof and final gate — 2026-09-27

- The denial test reads `permission.column_names.model_morph_key` and the
  vendor's `getMorphClass()`, snapshots actual `team_uuid`/`role_uuid` pairs
  in stable order, and first proves two assignments across the expected
  tenants to the vendor role. It then asserts exact equality of that pivot
  snapshot and persisted tenant, tenant-domain, membership, store,
  store-category and onboarding snapshots after **each** missing, foreign,
  inactive and mismatched-host 403. Pending onboarding is read from storage.
  This closes the previous zero-to-zero false green; the old R4 assertion is
  historical evidence only.
- Focused store/provisioning suites: 13 passed / 73 assertions before and
  after the local merge. Full backend suite: 356 passed, 3 skipped / 1,979
  assertions. Configured PHPStan: no errors. Changed-path containerized Pint
  `--test` and `git diff --check`: pass.
- R5 changes one backend test file only. The story diff's existing R1–R4
  requirement matrix remains applicable; the reopened role-pivot row now has
  effective negative proof. Scoped residue audit found no new export, route,
  migration, API/UI change, TODO/FIXME, placeholder, obsolete pivot query or
  unused alias. The paired reports are complete. R4's solo and accepted-invite
  Browser proof remains applicable at unchanged product and vendor source.
- Backend feature `0a7fb0ccb2ac54ea164377faff6abfee57f7f5cf` was locally
  merged with `--no-ff` as story commit
  `ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`. Post-merge focused tests,
  ancestry and diff check pass. Local, tracking and live story refs match and
  the worktree is clean. Vendor story remains
  `bba23242f1807a9c99724758604e7834d136ecbd` and clean. Backend and vendor
  `release-next` remain `108104180a83595ad1fdc7888717fedf1038b3a0` and
  `84a2ffccd8181cf5155acebcf36f518407f514dd` respectively. Neither was
  promoted; each requires separate approval.

## R4 requirement-to-evidence matrix and residue audit

| Locked requirement | Code and explicit proof | Result |
|---|---|---|
| Canonical tenant/membership schema, required `stores.tenant_uuid`, UUID Spatie Teams, reserved platform scope, globally unique built-in roles | Fresh SQLite and PostgreSQL migration/seed; `PermissionTeamScopeTest`; `TenantProvisioningTest`; `TASK-multi-tenant-architecture-verification.md` | Pass; no backfill or compatibility schema |
| Exactly one authorized tenant context; membership and store assignment remain authority | `TenantContextTest`, `TenantMembershipManagementTest`, `TenantProvisioningTest`; `TASK-multi-tenant-slice-c-verification.md` | Pass; missing, inactive, ambiguous, foreign and cross-tenant assignments reject |
| Storeless vendor bootstrap is atomic/idempotent; invited vendor creates own store; no owner takeover; selected tenant governs multi-member setup | `StoreCreationTransactionalOnboardingTest`, `TenantProvisioningTest`; R4 direct API and in-app Browser evidence below; R5 proof below | Pass: selected active membership and tenant checked; four denials preserve actual role pivots and persisted domain state |
| Tenant-admin membership/invites and named-vendor onboarding; no platform role assignment or foreign store grant | `TenantMembershipManagementTest`, `StoreCreationTransactionalOnboardingTest` | Pass; invitation acceptance and role/store restrictions are explicit |
| Vendor, tenant-admin, sales-manager and operator see only authorized stores and retain the locked write boundaries | `ProductStoreOwnershipEnforcementTest`, `OrderStoreAuthorityTest`, `TenantMembershipManagementTest`; D1/D2 and Slice G | Pass; operator assignments and tenant store sets are checked; no tenant-staff product/fulfillment/refund grant |
| Categories, attributes, specifications and authoring dictionaries remain platform scoped; store category grants keep platform authority | `StoreCategoryAuthorityAlignmentTest`, `AdminStoreOnboardingBulkApplyTest`; architecture plan §12 | Pass; existing platform-curated category path preserved |
| One shared dashboard page, with backend-authorized platform/tenant/store surface and no scope leakage | `DashboardControllerTest`, vendor `dashboard-summary-schema.test.ts`, Slice D2 and Slice G Browser evidence | Pass; same page verified for tenant admin, dual-member operator/sales-manager, vendor and platform super-admin |
| Platform ticket review stays global; raw tickets are unavailable to vendor and tenant staff | `AdminTicketControllerTest`; remediation R3 | Pass; 403 on index/show/comment/transition and no comment/status mutation |
| Public buyer catalog/cart/order remains cross-tenant without staff/membership projection | `BuyerTenantPayloadIsolationTest`; remediation R3 | Pass; public product/store/order identity retained, private tenant and staff fields omitted |
| Tenant host and selected-tenant context agree; unknown/pending/forged/mismatched hosts fail closed | `TenantHostContextTest`, vendor `tenant-host.test.ts`, Slice F/G; both Compose configurations and Nginx image | Pass locally; public DNS and production certificate provisioning remain deployment configuration |
| Async imports restore and clear permission-team scope, including failure and tenant mismatch | `ProcessProductImportJobTest`, `ProductImportControllerTest`; queue-context closure verification | Pass; 3 job tests / 11 assertions and 33 controller tests / 181 assertions |
| Consumer/mobile remain buyer surfaces without tenant picker or tenant-staff payload leakage | Consumer `BuyerTenantPayloadIsolationTest`; Consumer 9 Bun tests / 16 expectations; mobile 128 suites / 178 tests and native smoke | Pass; no mobile story/release source delta |
| No new task residue or stale operational authority in full backend/vendor story diffs | Full diff checks from each repo root; no added TODO/FIXME/stub/placeholder markers, no backend legacy actor-scope helper, no direct role check in the R2 operational pages; no obsolete one-store session field in `SessionUserSchema` | Pass; store fields in store-create and admin user-detail schemas are live, separately consumed contracts. Report pairs are present for architecture, slices C–G, queued-context closure and this remediation |

### Full-slice verification and current delivery refs

- Backend full suite: 356 passed, 3 skipped, 1,978 assertions; PHPStan 20/20;
  changed-path Pint passed. Current story is
  `716a1adecab22b7c729704352093e8eddbd7726f`; `release-next` is
  `108104180a83595ad1fdc7888717fedf1038b3a0`.
- Vendor Bun tests: 22 tests / 93 expectations; typecheck, lint, format and
  production build passed. Authenticated in-app Browser coverage passed for
  tenant admin, dual-member switching, vendor, and platform super-admin. Story
  is `bba23242f1807a9c99724758604e7834d136ecbd`; `release-next` is
  `84a2ffccd8181cf5155acebcf36f518407f514dd`.
- Consumer image feature is merged and pushed at
  `3b063529efc8b312edab2bdb02f99bae8fc2db8e`; post-merge tests, typecheck,
  production build and ARM image build passed. Lint had 0 errors / 29 warnings.
- Infra feature is merged and pushed to `bazzarify-config` at
  `7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96`; both Compose configurations and
  the ARM Nginx build passed. No running service was restarted.
- Local, tracking and live refs match for backend and vendor story/release
  branches. R5 proof integrity is closed on the backend story;
  backend/vendor `release-next` promotion remains unapproved and neither
  release branch received the tenancy story in this task.
- Infra's tracked worktree is clean. The only untracked infra files are the
  preserved operator files listed above.

### Re-audit proof and handoff boundary — 2026-09-27

This section records the historical finding that reopened R4; its closure is
verified in the following section.

- `ResolveTenantOrPlatformContext` stores a validated tenant context for a
  selected request. `StoreController::store()` calls
  `TenantProvisioning::membershipForStoreSetup($lockedUser)` without passing
  it. The service's `memberships->count() > 1` branch throws 422 even for a
  selected active membership; `TenantProvisioningTest` expects the rejection.
  This conflicts with architecture §§1/5 and remediation R1 step 3. It denies
  a legitimate selected store setup; no cross-tenant grant was observed.
- R4 step 2 requires in-app Browser proof of solo self-service store creation
  and accepted invited-vendor store creation. Slice G's recorded Browser
  cases cover tenant-admin, dual-member switching, single-store vendor and
  platform super-admin dashboards. They do not exercise either new-store
  completion. Backend API tests are useful but do not replace that UI proof.
- This is a source-and-report audit at the unchanged backend/vendor story
  SHAs, not a fresh test run or UI execution. Previously recorded green suite,
  typecheck, build and runtime outcomes remain historical evidence. Promotion
  readiness was reassessed after the R4 closure and named Browser runs below.

### R4 closure — selected-tenant setup and Browser proof — 2026-09-27

- Backend `StoreController::store()` now passes the validated selected tenant
  context into `TenantProvisioning`. The service locks and rechecks the exact
  membership and tenant as active. True first-store bootstrap requires the
  middleware bootstrap scope and rechecks that the owner has no membership.
  Existing actor/route-target equality, one-store ownership, category grants,
  invitation acceptance, and denial behavior remain in place.
- Direct API tests pass: `TenantProvisioningTest` and
  `StoreCreationTransactionalOnboardingTest`, 13 tests / 72 assertions. They
  include a vendor with two active memberships choosing one tenant, missing,
  foreign, inactive and host-mismatched context no-mutation denials, existing
  store cross-tenant retry denial, solo bootstrap, invited vendor, category
  grants and rollback.
- Backend full suite: 356 passed, 3 skipped / 1,978 assertions. PHPStan:
  20/20 targets, no errors. Changed-path Pint and Octane reload passed.
- In-app Browser: the solo fixture created a private workspace and its one
  store, displayed the configured 12 categories, reached Store Created,
  retained that workspace/store on reload and reached onboarding `ready`. The
  accepted-invite fixture created its one store in its selected existing
  tenant, displayed 12 categories, reached Store Created, retained the tenant
  on reload and reached onboarding `ready`. No new console errors or warnings
  appeared during the final reloads.
- Both QA sessions were signed out and all temporary fixture data was removed.
  Final local DB counts for their user/store/tenant/membership/domain/
  onboarding/role/permission/category/assignment/token records are zero.
  During fixture recovery, cleanup had removed the solo QA account's platform
  VENDOR role, which correctly made bootstrap unavailable and emptied the
  selector. The role was restored only on the two isolated QA users before the
  successful Browser runs. A final audit also removed a prior soft-deleted
  solo attempt and four leftover QA auth tokens; no fixture residue remains.
- Backend feature commit `82ff9a63ccfe20920ab45ea35979e6a0de3502c3` was
  locally merged with `--no-ff` into story `multi-tenant/main` at
  `716a1adecab22b7c729704352093e8eddbd7726f` and pushed through that local
  destination branch. Local, tracking and live story refs match; the feature
  is an ancestor and the worktree is clean. Backend `release-next` remains
  `108104180a83595ad1fdc7888717fedf1038b3a0`.
- Vendor source was unchanged; local, tracking and live vendor story refs
  remain `bba23242f1807a9c99724758604e7834d136ecbd`, and vendor
  `release-next` remains `84a2ffccd8181cf5155acebcf36f518407f514dd`.
  Backend/vendor `release-next` promotion remains a separate approval gate.

### R4 — Consumer image promotion

- Consumer source branch `codex/consumer-image-build-fix` was verified at
  `4d3eb129055319f5ae234fd9b31dd95b8456df2c`; destination `release-next` was
  verified at `98af461a8b34901ccf4e4281b33519090da3a8a2` before the approved
  local `--no-ff` merge.
- Local merge commit `3b063529efc8b312edab2bdb02f99bae8fc2db8e` was pushed via
  the local `release-next` branch. After push, local, tracking and live
  `refs/heads/release-next` all resolved to that SHA; the feature commit is an
  ancestor and the worktree is clean.
- Post-merge `bun run test`: 9 tests passed / 16 expectations. `bunx tsc
  --noEmit` and `bun run build` passed. `bun run lint` exited 0 with 0 errors
  and 29 warnings in untouched Consumer files/config.
- `infra/build-image.sh consumer arm` built
  `techbizz/consumer:latest-arm` successfully from the merged checkout using
  Bun 1.4.2, frozen lockfile install, Next Webpack production build,
  TypeScript, static generation and standalone export. No running service was
  restarted.
- The first `docker compose ... build consumer` invocation reported
  `No services to build` because the production Compose service references a
  prebuilt image and has no `build:` target. The existing infra image helper
  was then used and completed successfully.
- Before infra merge, local `bazzarify-config` and its tracking ref were
  `b1c69638fa203d7ec1b676718e8c539740e74e6c`; feature and tracking refs are
  `ebff74445bfdda4619d41e1fb5bde2117a360d1d`. Both Compose files validate
  with the declared env files, `bash -n build-image.sh` and feature diff check
  pass. The only worktree untracked paths are the pre-existing operator
  artifacts `mysql/` and `nginx/sites/main-site.conf`; they were not changed,
  staged or deleted.

### R4 — infra tenant-host promotion

- Infra source `codex/multi-tenant-slice-f-infra` was verified at
  `ebff74445bfdda4619d41e1fb5bde2117a360d1d`; destination
  `bazzarify-config` was verified at `b1c69638fa203d7ec1b676718e8c539740e74e6c`
  before the separate user-approved local `--no-ff` merge.
- Local merge commit `7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96` was pushed via
  local `bazzarify-config`. After push, local, tracking and live refs all
  resolve to that SHA; source is an ancestor. The tracked worktree is clean;
  only the pre-existing untracked operator files `mysql/` and
  `nginx/sites/main-site.conf` remain, untouched.
- Both Compose configurations validated with the declared env files;
  `bash -n build-image.sh` and merge diff check passed. The existing
  `build-image.sh nginx arm` helper built `techbizz/nginx:latest-arm`
  successfully. No running service was restarted.
