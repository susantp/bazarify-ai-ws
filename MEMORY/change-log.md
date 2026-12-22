# Memory Change Log

## 2026-10-05 — Promote mobile development endpoint resolution

- The approved endpoint resolver was verified on Android and iOS, committed on
  `codex/mobile-dev-endpoint-resolution`, merged locally to
  `mobile-dev-endpoints/main` at `2733aad4e82e98d69c48f816445f332ecb9fc6f7`,
  then approved and merged locally to mobile `release-next` at
  `af7a97215777711080ff85a7485a61fffdeaabc6`. Both destination branches were
  pushed and their local, tracking, and live refs reconciled. The paired task
  reports hold the code and runtime evidence.
- `RUNBOOKS/local-sibling-runtime.md` now describes Expo LAN-host discovery,
  Android nip.io/iOS raw-IP selection, the explicit development-origin
  override, and restart/reload behavior instead of manual `.env` switching.

## 2026-09-27 — Promote multi-tenant stories to release-next

- The approved backend and vendor story branches were merged locally with
  `--no-ff` into their respective `release-next` branches, post-merge verified,
  pushed and reconciled against live remote refs. Backend release is
  `6a1112930005c339f6db21425abab15b2791c7b9`; vendor release is
  `145883157e4de78ae1d55e1e78de64e829df612b`. The paired remediation
  reports record exact parentage, checks and the vendor GitHub dependency-alert
  notice.

## 2026-09-27 — Close multi-tenant R5 proof integrity

- Repaired the store-creation denial test's false-green Spatie pivot query and
  completed R5 on backend `multi-tenant/main` at
  `ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`. Brain's existing plan,
  implementation and verification reports now separate historical R4 proof
  from the effective R5 assertions. M-28 records the audit mistake. Backend
  and vendor `release-next` still require separate approvals.

## 2026-09-27 — Close queued product-import tenant context gap

- Final audit of the multi-tenant plan found that the sole tenant-sensitive
  queued job did not carry tenant context even though queue lifecycle hooks
  reset workers to platform scope. The import dispatch now records the target
  store's tenant UUID; the job checks it against the stored import, executes
  under that Spatie team and resets in `finally`.
- The active plan and behavior map now point to paired implementation and
  verification reports. Bun-only guidance remains in `CORE/DIRECTIVES.md` and
  M-27; a user reaffirmation required no new rule or Node compatibility path.

## 2026-09-26 — Enforce native Bun test APIs in multi-tenant work

- Corrected M-27 and the active task checkpoint: JavaScript and TypeScript
  testing uses Bun's `bun:test`; Node-compatible test APIs are not acceptable
  replacements even when Bun can execute them.
- Slice E verification uses Bun-native tests and records the remaining
  multi-store/tenant-admin Browser fixture boundary in its paired report.

## 2026-09-27 — Close the authenticated multi-tenant Browser gate

- Added an explicit local-only tenant workspace fixture and exercised the
  tenant-admin, dual-member, vendor, and platform super-admin Browser flows.
- The dual-member flow exposed a stale same-route workspace switch and a
  stale uncontrolled selector; the vendor feature now refreshes its current
  Router tree after the server action and keys the selector to selected tenant.
- Reaffirmed the Bun-only command, API, script, and test rule in the active
  plan and verification record. Node or compatibility substitutes are not a
  fallback when a Bun convenience is absent; keep the limitation on Bun.

## 2026-09-26 — Correct current Compose and backend test guidance

- Reconciled runtime commands with the current infra Compose files: load both
  root `.env` and `env/.infra/.env`, use the declared FrankenPHP service, and
  remove the nonexistent helper and obsolete service list from current docs.
- Updated backend, Octane, and vendor runtime runbooks. Pint examples now pass
  changed PHP paths because the FrankenPHP image does not include Git.
- Added M-26 to prevent repeating the incomplete-env and stale-service failure.

## 2026-09-26 — Complete multi-tenant Slice C

- Backend tenant context, membership/store validation and vendor workspace
  transport were implemented and merged into the backend/vendor
  `multi-tenant/main` story branches. Both local, tracking and live refs were
  reconciled; `release-next` remains untouched.
- Added paired Slice C implementation and verification reports. Updated the
  multi-tenant plan and active checkpoint; Slice D1 is next.
- Recorded the tenant request-context invariant and Auth behavior-map anchor.

## 2026-09-25 — Made Brain authoritative for tenant architecture planning

- Corrected `CORE/DIRECTIVES.md` to keep engineering plans and verification in
  Brain `REPORTS/`; the user handles any Google Drive copy manually.
- Added `REPORTS/TASK-multi-tenant-architecture-plan.md`, grounded in backend,
  vendor, consumer, mobile, and infra code. It defines tenant/store/role
  boundaries, UUID Spatie Teams migration, authorization conversion, ordered
  worker slices, and verification gates. No application code changed.
- Updated `MEMORY/ACTIVE_CONTEXT.md` to point to the original plan.

## 2026-09-25 — Require local merges and ref reconciliation for branch promotion

- Added `RUNBOOKS/git-branch-promotion.md` with explicit feature-to-story and
  story-to-release local merge commands, separate approval gates, destination
  pushes, and local/tracking/live SHA checks.
- Updated `CORE/DIRECTIVES.md` to require the runbook and prohibit direct
  source-ref pushes to destination branches. Added M-25 after a Mobile
  promotion was pushed remotely without local merges and then reported
  inaccurately.
- Reconciled `MEMORY/ACTIVE_CONTEXT.md`: the Mobile feature, story, and
  `release-next` refs are now aligned at `eebb0a7`; the older Slice 121
  checkpoint is explicitly historical. The user approved Brain commit/push
  after the Verification Gate.

## 2026-09-25 — Made mobile runtime recovery guidance actionable

- Updated the canonical mobile runtime runbook for macOS 27 Device Hub,
  reusing the existing Metro process and pressing `r` for JavaScript reloads,
  and asking for one precise user action when a lock screen or OS prompt blocks
  native visual verification.
- Replaced the runbook's fixed host IP examples with dynamic placeholders and
  instructions to validate the active local `.env` against the current host.
- Recorded the native rebuild boundary, the verified Android JDK 17 requirement
  for the native build, and the current Bun-based lint baseline. Corrected the
  existing native helper comments to use Bun and Device Hub.
- Updated mobile stack authority to Expo SDK 57 / React Native 0.86.x and
  distilled the web/native compatibility lessons from design-system Slice 1.
- Added M-23 and M-24 to prevent repeated Device Hub/Metro recovery loops and
  propagation of the superseded ESLint 9/AJV failure. Evidence remains in the
  Slice 1, SDK 57/Xcode 27, native runtime, and Expo Doctor reports.

## 2026-09-21 — Recovered completed work onto sibling release-next refs

- Promoted and pushed the documented completed branches into the application
  release-next topology: backend `b172be5`, vendor `62a920e`, consumer
  `d251e5e`, and mobile `d48a513`. The merges cover the security remediations
  plus the recorded P7, P8, TD-PA-004, and TD-PA-005 work that was not already
  reachable.
- Infra remains outside that application topology. Its `release-next` was
  pushed at `bd675b2` only as separately authorized. The queue-worker
  healthcheck commit `b1c6963` remains on `bazzarify-config` because that branch
  targets a dev Compose file absent from release-next; importing its unrelated
  history would change the infra topology. The unclassified frontend-service
  experiment remains excluded.
- Post-recovery ancestry checks passed for every documented source ref, and
  vendor, consumer, and mobile TypeScript checks passed on their recovered
  release-next refs. The Brain reconciliation records this boundary in
  `MEMORY/ACTIVE_CONTEXT.md`.

## 2026-09-21 — Merged and pushed the verified P5 story branches

- The verified resumable create/edit and publication phase was merged into the
  backend story branch as `2a85bcf` and the vendor story branch as `9df96cb`.
- At the story-branch checkpoint, backend `release-next` was `df7fa7f` and
  vendor `release-next` was `ba17fba`; Brain reconciliation was pushed before
  the approved promotion below.
- Post-merge validation is green: ProductManagement passed 164 tests / 731
  assertions, Pint passed 667 files, PHPStan reported no errors, and vendor
  TypeScript, ESLint, Prettier, and production build passed before the approved
  promotion below.

## 2026-09-21 — Promoted the verified story branches to release-next

- With explicit approval, backend `release-next` was merged and pushed at
  `c532c40`; vendor `release-next` was merged and pushed at `811550d`.
- Post-promotion checks passed: backend ProductManagement 164 tests / 731
  assertions and vendor production build. Compose services were stopped after
  the smoke gate.

## 2026-09-20 — Wired and verified draft media in the vendor authoring UI

- Connected the existing `useProductDraft` upload/delete callbacks to the
  media step through an optional `ImageUploader` adapter. Draft mode now shows
  staged filename, size, status, and removal controls; the legacy aggregate
  create/edit path remains unchanged.
- TypeScript, touched-file ESLint, Prettier, production build, diff checks,
  and the strict residue audit passed. In-app Browser verification recovered
  the local runtime, staged `scooter.png`, and confirmed a fresh-tab resume at
  the exact media step with no console errors. The temporary draft was
  abandoned and storage/database cleanup returned zero media rows and no
  files.
- No backend or database source changed. The next bounded slice is complete
  review/finalizer integration, private edit revision commit, and separate
  publication; approval remains non-public until publication exists.

## 2026-09-19 — Scope Codex context hooks to the Brain project and verify Desktop startup

- The Bazarify Codex registration is now project-local at
  `brain/.codex/hooks.json`; the earlier user-wide Bazarify registration and
  deployed user hook copy were removed. The unrelated Codex user settings were
  preserved. Codex stored trust hashes for the two project hook definitions in
  user config; these hashes authorize the exact project hooks and are not a
  user-wide hook registration.
- CLI hook review showed the project `SessionStart` and `SubagentStart`
  definitions active after trust. A fresh Codex Desktop task opened on the
  Brain project returned the exact SessionStart marker:
  “Bazarify workspace detected. Current repository role: brain.” Desktop
  SessionStart delivery is verified; Desktop SubagentStart delivery remains
  unverified.
- Scope is the Brain repository project only. The code siblings are separate
  Git roots and do not inherit this `.codex/` configuration when opened as
  independent projects. See `RUNBOOKS/agent-context-hooks.md` for the current
  setup and sibling-scope boundary.
- The original 2026-09-18 hook entry below records the initial user-wide
  rollout; this follow-up supersedes its Codex scope and Desktop-verification
  statements. The project config was committed and pushed as `b9ec553`.

## 2026-09-19 — Escalate GitHub network operations upfront in the managed shell

- Clarified that the default managed shell has no network access. Request
  `require_escalated` before GitHub network commands instead of probing the
  sandbox first and treating its DNS/socket error as a host-side outage.
- Added M-20 to `MEMORY/DO_NOT_REPEAT.md` with the recovery boundary: if
  escalation is rejected, report it and do not route around the rejection.

## 2026-09-18 — Closed product-authoring verification cleanup gates

- ProductManagement PHPStan is now at zero findings with the existing
  configuration and baseline unchanged; all 151 ProductManagement tests (629
  assertions) pass. The eight PHPStan-cleanup commits and Compose-path
  documentation correction are published on backend branch
  `codex/td-pa-004-phpstan-cleanup` at `f0ea052`.
- Restored the matching Playwright 1.59.1 Chromium/headless-shell revision 1217.
  The ready-vendor persona browser check passed at `/products/create` with
  `PLAYWRIGHT_EXECUTABLE_PATH` unset. The vendor helper also accepts that
  variable as an optional recovery override. Helper commit `85e48b1` is
  published on `codex/td-pa-005-playwright-runtime-health`.
- The in-app Browser initially showed `ERR_CONNECTION_REFUSED`; the tab had
  become an error interstitial that blocked subsequent navigation. A fresh tab
  connected to canonical port 3001 and rendered authenticated
  `/products/create` for the store-backed persona. No product was saved, and
  the package-script server was stopped afterward.
- Reconciled active Brain and backend Compose/runbook paths to the sibling roots
  in `CORE/SOURCE_OF_TRUTH.md`, removing stale `bazzarify-docker/src/backend`
  and Compose-relative paths. Details are in
  `REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md`.
- Froze the approved P0 contract baseline for resumable create/edit: private
  create drafts and edit revisions, profile capture, optimistic conflicts,
  draft-owned media, server-owned workflow, and shared finalization. P1 is now
  the next implementation phase on prepared vendor branch
  `codex/product-authoring-resumable-mutation-p1` at story base `abd1a48`;
  retention/cardinality/storage mechanics are deferred to the backend contract
  phase.

## 2026-09-18 — Added user-wide Bazarify agent context hooks

- Added a brain-owned runbook and shared read-only Python hook handler for Codex, Cursor, and Claude Code. Codex uses a user-level registration so context recovery works across Bazarify worktrees; the handler remains silent outside Bazarify repositories.
- Codex SessionStart recovery and scoped SubagentStart grounding are installed under `~/.codex`; Cursor and Claude Code setup remains documented for their native hook systems.
- Seven handler tests passed. Direct live Codex Desktop event delivery was not exercised; reload/restart the app if the new user hooks are not discovered. Task evidence: `REPORTS/TASK-agent-context-hooks-{analysis,plan,implementation,verification}.md`.

## 2026-09-18 — Corrected the local queue-worker healthcheck

- The dev Compose queue worker runs `php artisan queue:work redis`, so the
  shared FrankenPHP image's inherited HTTP probe at `localhost:2019/metrics`
  was invalid and reported connection refused even after a successful import.
- Explicitly disabled the inherited check in dev Compose, matching the
  production queue-worker setting. Compose configuration and a worker-only
  runtime check passed; the temporary verification worker was stopped after
  the check. No import job was dispatched.
- Infra commit `b1c6963` contains the fix. The P8.5 verification report records
  the evidence and the remaining lack of a worker-specific stall signal.

## 2026-09-18 — Persisted adaptive calibration protocol

- `calibrate` refreshes routed upstream evidence before reasoning about current
  state.
- Connected ChatGPT/GitHub calibration queries the connected upstream directly;
  local Codex calibration fetches and reconciles the relevant local clones
  first.
- Resolve authority from task context, ownership, branch purpose, merge state,
  contracts/tests/runtime evidence, and intentional in-progress state; recency
  alone is not authority.
- M-19 guards against both stale-evidence reasoning and treating the newest
  commit, default branch, or report as automatic authority.
- The original protocol implementation is commit `0c840f7`
  (`docs(brain): persist adaptive calibration protocol`). See
  `REPORTS/TASK-calibration-protocol-persistence-implementation.md`.

## 2026-09-16 — Closed P7 client verification debt

- Corrected the mobile P7 baseline: installed the existing React Native test
  dependency, aligned stale product/attribute types, repaired the stale header
  test with an Expo Router mock, and fixed formatting-only defects.
- Migrated the consumer BFF from the removed Next 16 `next lint` command and
  legacy `FlatCompat` bridge to the installed flat-config exports.
- Mobile commit `660f335` and consumer commit `37c949e` are pushed on their P7
  branches. Mobile typecheck, lint, format, unit tests, and iOS bundling pass;
  consumer lint, six proxy contract tests, and production build pass.
- Backend remains green at 279 passed / 3 skipped / 1,456 assertions with
  PHPStan and containerized Pint passing. Android and iOS package-script
  bundling pass. Wholesale purchasing remains disabled.

## 2026-08-29 — Persisted P7 verification-debt checkpoint

- Recorded the post-fix backend full-suite result: 272 passed, 3 skipped, and
  3 unrelated baseline failures involving the streamed import response
  architecture rule, forbidden `tempnam`, and an order inventory-reservation
  total mismatch.
- Recorded the remaining mobile lint, format, TypeScript, and Jest findings
  separately from the completed NativeWind 4.2.6 / CSS interop 0.2.6 update.
- Confirmed fresh native bundles no longer emit the SafeAreaView deprecation
  warning. Future work resumes from
  `REPORTS/TASK-p7-verification-debt-checkpoint-2026-08-29.md` as a dedicated
  cleanup slice, not as a P7 behavior change. Uploaded and verified the same
  report in the Drive `ecommerce/product-authoring-pluggable-families/verification`
  folder: [P7 verification-debt checkpoint](https://drive.google.com/file/d/11AE2kDI0csM6JCJT33yv2Y5ebQf0bIhO/view?usp=drivesdk).

## 2026-08-29 — Persisted iOS runtime and Redis cache recovery

- Resolved the missing iOS Simulator runtime by installing iOS 26.5 and
  booting a dedicated native verification simulator.
- Documented the Redis/Octane failure mode where `cache.serializable_classes`
  is `false` but Eloquent objects are cached, producing incomplete objects on
  later workers. The safe pattern is array/scalar cache representations; do
  not weaken the deserialization boundary globally.
- Backend commit `ce3e687` pushed the array-based paginated cache fix and its
  repeated-request regression coverage. Evidence is in
  `REPORTS/TASK-native-ios-runtime-cache-fix-2026-08-29.md`.

## 2026-08-29 — Persisted local sibling runtime authority

- Added `RUNBOOKS/local-sibling-runtime.md` as the canonical startup and
  endpoint-selection runbook for vendor, consumer BFF, and native mobile work.
- Recorded the required package-script commands: vendor `3001`, consumer BFF
  `3000`, and native Metro `8082`; agents must not invent alternate `next` or
  Expo startup commands.
- Documented the native app's Android, iOS, and live URL blocks without copying
  any secret from the ignored `.env`, and preserved the `mobile → consumer →
  api` ownership boundary.
- Added route-map pointers and corrected the active P7 checkpoint to reflect
  the current local runtime and Android/iOS verification status.

## 2026-08-27 — Completed P6 wholesale browser verification

- Started the vendor development server and verified the real
  profile-driven authoring flow in the in-app browser using the seeded
  ready-vendor persona.
- The temporary wholesale category/profile exposed the MOQ field, product
  creation succeeded with the repository placeholder image, edit hydration
  returned MOQ 12, and changing it to 18 persisted across a fresh edit load.
- Browser verification caught two integration defects: the applied wholesale
  table needed an additive `deleted_at` migration, and the vendor update
  payload omitted `minimum_order_quantity`. Both were fixed and the migration
  was applied as batch 19.
- Browser console had no warning/error entries; vendor TypeScript and lint
  passed, and backend Pint passed for 581 files.
- Exact temporary products and category/profile/attribute fixtures were
  removed. Local DB returned to zero active wholesale profiles.

## 2026-08-26 — Merged focused admin onboarding visibility

- Merged verified vendor branch `codex/vendor-admin-onboarding-visibility` at
  `3105157` into the vendor story with merge commit `6e4dd18`.
- Pushed `origin/product-authoring-pluggable-families`; vendor `release-next`
  and the legacy onboarding source branch remain untouched and preserved.
- Updated the product-authoring roadmap and reconciliation report so the
  current vendor story topology no longer points at pre-merge commit `e9096f8`.

## 2026-08-26 — Tightened seeded-persona browser verification preflight

- Confirmed that the deterministic vendor verification seeder exists in the
  backend and is wired through `VendorDatabaseSeeder`; the earlier `Unauthorized`
  result came from testing against stale live fixture data before seeding.
- Tightened `RUNBOOKS/vendor-runtime-verification.md` so agents must inspect
  seeder source/wiring and reconcile the live database before using local login
  shortcuts. `Unauthorized` for a canonical persona is now treated as a
  seed-state recovery signal until that preflight is complete. The runbook now
  also makes explicit that the idempotent seeder resets fixture-owned stores
  and requires approval against a shared local database.
- Added the durable mistake-ledger entry M-18 and recorded the current
  continuation state in `MEMORY/ACTIVE_CONTEXT.md`. After approval, the two
  pending authoring migrations and persona seeding completed, and the seeded
  no-store login/onboarding/product guard smoke passed without console errors.

## 2026-08-25 — Reconciled P5 story merges with Brain records

- Verified from Git parentage that vendor P5 commit `d070117` is merged into
  vendor story commit `e9096f8`.
- Verified that backend multi-category support commit `815c343` is merged into
  backend story commit `ef48eb5`.
- Confirmed vendor `release-next` (`ba17fba`) and backend `release-next`
  (`df7fa7f`) remain untouched; both are ancestors of their story branches.
- Confirmed P5 renderer evidence maps to `b3f4602`, reproducibility/persona
  evidence maps to `d070117` and `815c343`, and the merged story commits
  contain those changes.
- Reconciled the roadmap, active context, P5 checkpoint, residual-verification
  report, and cross-repository report. Their earlier “unmerged” statements are
  now explicitly marked as historical pre-merge observations.
- The legacy vendor onboarding branch remains preserved at `e9dc9e5`; focused
  admin onboarding integration remains separate future work.

## 2026-08-24 — Continued P5 residual verification without merge

- Added an independent seeded `vendor_multi_category` persona with its own
  vendor/store and both sellable verification categories; the seeder remains
  idempotent and the focused test passed with 15 assertions.
- Updated the vendor auth/session and Playwright helpers so the multi-category
  alias is no longer the ready persona, category choices can be asserted, the
  current no-store inline guarded surface is checked correctly, and a complete
  browser executable can be supplied through `PLAYWRIGHT_EXECUTABLE_PATH`.
- Completed the backend/vendor/consumer/mobile authoring-schema audit: the
  `product-authoring.v1` contract is backend-producer/vendor-consumer only;
  consumer and mobile require no schema changes.
- Formally separated TD-PA-004 (Backend/ProductManagement PHPStan baseline,
  363 current findings) and TD-PA-005 (incomplete bundled Playwright Chromium
  cache), with owners and resume criteria in the deferred debt report.
- P5 remains unmerged and the Verification Gate remains open. No commit,
  push, cleanup, or `release-next` merge was performed.

## 2026-08-23 — Reconciled vendor onboarding branch with product-authoring P5

- Verified vendor source branch `codex/vendor-onboarding-state-machine` at
  `e9dc9e5` matches `origin/codex/vendor-onboarding-state-machine` exactly;
  it is clean and has no unpushed commits, so no source push was required.
- Confirmed vendor self-onboarding is already covered by the active story/P5
  tree: `/onboarding`, progress/status, next action, tasks, recent activity,
  and dashboard readiness redirect.
- Isolated the old branch's remaining admin-only behavior: vendor-list
  onboarding state/next action and vendor-detail onboarding tab/state/readiness.
- Recorded that dependency, slider/table, product-page, styling, and tooling
  changes on the old branch must not be merged wholesale.
- Locked the continuation sequence: finish P5 verification, explicitly merge
  P5 into the vendor story only after approval, then create a focused admin
  visibility branch and port only the missing admin behavior. Preserve the old
  source branch until semantic reconciliation and verification pass.
- Evidence: `REPORTS/TASK-vendor-onboarding-product-authoring-reconciliation.md`.

## 2026-08-21 — Completed TD-PA-001 retail import browser verification

- Reproduced and corrected the mismatch where the live import guide emitted
  `{}` for specification-free categories but preflight rejected it as a list
  and required a non-empty specification array.
- Preserved fail-closed behavior for blank/malformed JSON and for categories
  that declare linked specifications. Added a focused regression test.
- Browser verification passed for the ready vendor's valid upload, validation,
  queued processing, image/variant persistence, and invalid attribute-value
  feedback. Exact temporary product/import/image data was removed; seeded
  persona data was not changed.
- ProductImportController suite passed with 33 tests / 181 assertions; the
  idempotency regression passed; explicit-file Pint and `git diff --check`
  passed.
- Backend commit `9319fec` was pushed to the isolated branch
  `product-authoring-pluggable-families/td-pa-001-retail-import-verification`.
- Residuals are intentionally visible as TD-PA-002 (clean vendor build),
  TD-PA-004 (368-finding ProductManagement PHPStan baseline), and the final
  cross-repository contract audit. Detailed evidence is in
  `REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`.

## 2026-08-21 — Resolved TD-PA-003 product delete UUID route binding

- Reproduced the vendor product DELETE HTTP 500 with a focused test and
  confirmed Laravel had already model-bound the UUID to `Product`; the failure
  was the omitted `{subdomain}` domain argument in `destroy()`.
- Added `destroy(string $subdomain, Product $product)` and focused same-store
  success, foreign-store 403, and unknown-UUID 404 tests.
- Verification passed: 3 focused tests / 6 assertions, 81 ProductManagement
  feature tests / 371 assertions, Dockerized PHPStan/Larastan, explicit-file
  containerized Pint, and `git diff --check`.
- Backend commit `2ef0c4a` was pushed to the isolated branch
  `product-authoring-pluggable-families/td-pa-003-product-delete-route-binding`.
  After explicit approval, it was merged into story commit `c8eb7f5` and
  pushed. No P5 or `release-next` changes were made.
- Evidence: `REPORTS/TASK-product-delete-route-binding-td-pa-003-implementation.md`.

## 2026-08-21 — Implemented pluggable-family backend P4 schema contract

- Started backend phase branch `product-authoring-pluggable-families/p4-authoring-schema-contract` from story commit `236e891`.
- Added the additive `product-authoring.v1` schema DTOs and builder under the
  colocated ProductManagement module; the existing authorized category/profile
  context now supplies common, family, and live taxonomy metadata to both
  create bootstrap and product edit bootstrap.
- Disabled capabilities are omitted from renderable field metadata and exposed
  in `unavailable_fields` with backend-owned reasons. Variant SKU remains under
  the existing `variants` capability so historical retail profiles remain
  compatible.
- P4 verification is green: 121 ProductManagement tests / 510
  assertions, PHPStan/Larastan, explicit-file containerized Pint, and
  `git diff --check`. ProductPolicy and VendorOnboardingReadiness were not
  changed. Backend commit `8293840` was pushed to the phase branch, merged into
  story commit `8b5d11a`, and the story branch was pushed normally.
- Added local plan/implementation reports and uploaded the P4 plan to the
  Drive `ecommerce` product-authoring `plans` folder:
  `https://drive.google.com/file/d/1vvzbFr0_346nMCaADQJV08QMxVTgQVd7/view?usp=drivesdk`.
- Verified all completed backend product-authoring phase refs are present on
  the backend remote, including P4, and verified the vendor P3 phase ref under
  its required flat branch name. Backend story is `8b5d11a`; `release-next`
  remains `df7fa7f` and untouched.

## 2026-08-21 — Reconciled Drive artifact persistence for product-authoring P3

- Verified the connected `ecommerce/product-authoring-pluggable-families`
  folders and found the new P3 report missing from Drive.
- Uploaded the completed plan/verification report to the existing
  `verification` folder: [TASK-product-authoring-p3-validation-persistence-verification.md](https://drive.google.com/file/d/1VNadF1DYDhUZDkQEYljWxv90fJcbZikF/view?usp=drivesdk).
- Reaffirmed the contract: engineering design, investigation, triage, plan,
  and verification artifacts belong under Drive `ecommerce`; brain state and
  governance files remain in their local authoritative homes.

## 2026-08-21 — Refilled the product-authoring Drive workstream inventory

- Compared local `REPORTS/` product-authoring artifacts with every folder under
  Drive `ecommerce/product-authoring-pluggable-families`.
- Uploaded 27 missing reports to the appropriate `design`, `investigations`,
  `plans`, `triage`, and `verification` folders.
- Preserved the four existing Drive artifacts and verified the final folder
  listings after upload; no duplicate existing title was created.

## 2026-08-21 — Implemented pluggable-family backend P3 validation boundary

- Implemented the first pluggable-family backend P3 validation/persistence slice
  on `product-authoring-pluggable-families/p3-validation-persistence`:
  - added the family-owned `ProductAuthoringValidator` contract and retail
    validator;
  - routed capability validation through the existing strategy registry;
  - preserved retail-only activation, product SKU behavior, authorization, and
    unsupported-family rejection;
  - backend commit `5659f3b` was created after 83 ProductManagement tests /
    343 assertions, PHPStan, explicit-file Pint, `git diff --check`, and
    residue audit passed;
  - the phase was pushed normally, merged into story commit `236e891`, and
    story-branch verification passed with 83 ProductManagement tests / 343
    assertions, PHPStan, Pint, and `git diff --check`; `release-next` remained
    untouched.

## 2026-08-20 — Persisted deterministic vendor browser-validation personas

- Extended `RUNBOOKS/vendor-runtime-verification.md` as the single repeatable
  local browser-validation procedure instead of creating a duplicate runbook.
- Documented the approved local hostname check and the rule that a missing
  `/etc/hosts` mapping must be requested from the user, not edited silently.
- Documented the local container boundary: FrankenPHP, Postgres, PgBouncer, and
  Redis for ordinary checks; queue only for queued bulk-import verification.
- Documented the required order of migrations, idempotent onboarding bootstrap,
  idempotent verification-persona seeding, and browser validation.
- Canonical personas are now `vendor_admin`, `vendor_no_store`,
  `vendor_incomplete`, and `vendor_ready`; historical store-backed aliases are
  retained for helper compatibility. The elevated admin is explicitly not a
  substitute for ordinary vendor readiness.
- Recorded the initial evidence state: ready and incomplete browser paths were
  exercised; the no-store browser pass and cross-repository contract suite were
  still pending at that point. The no-store pass was completed later in this
  same workstream; see the entry below.

## 2026-08-20 — Exercised all ordinary vendor browser personas

- Verified the no-store persona through the local-only login button: it reaches
  `/store-required`, exposes the seeded store-type options, and remains outside
  product authoring until a store exists.
- Verified the ready persona reaches the KPI dashboard, category-driven product
  authoring, and `/vendor-capabilities` with the backend retail profile and
  available capabilities.
- Verified product authoring with a selected retail attribute: leaving variant
  images empty produces only the expected missing product-image validation; no
  `variants.0.images` required error was reproduced.
- The incomplete persona's remediation redirect was already verified. A fresh
  successful product-create/edit walkthrough and cross-repository contract
  suite remain before release.

## 2026-08-20 — Verified and removed temporary browser product data

- Created one uniquely identified ready-vendor retail product with a local
  image, confirmed the PostgreSQL product/media/variant records, and confirmed
  the image existed at the product-specific local storage path.
- Edited the product name and confirmed the update persisted while product
  image data remained available and the variant image collection stayed empty.
- Removed the exact temporary product, variant, pivots, and image file; the
  four seeded persona users remained present.
- The cleanup-only force-delete path exposed an existing
  `Imageable::withTrashed()` model-event assumption; scoped cleanup completed
  through direct transactionally bounded row removal. No production code was
  changed for that unrelated maintenance issue.

## 2026-08-20 — Deferred lower-priority product-authoring verification

- Per explicit user direction, deferred the retail-import browser walkthrough
  and clean vendor production-build rerun rather than interrupting the active
  local development session.
- Recorded them as `TD-PA-001` and `TD-PA-002` in
  `REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md` with
  resume criteria and the queue-only-for-import rule.
- Kept the full cross-repository contract suite visible as an open release
  verification item; deferred checks are not treated as passed.

## 2026-08-20 — Paused product-authoring P3 on pushed phase branches

- Created and pushed backend phase branch
  `product-authoring-pluggable-families/p3-vendor-authoring-verification`
  at commit `01aa4ab`.
- Created and pushed vendor phase branch
  `product-authoring-pluggable-families-p3-vendor-authoring-verification`
  at commit `fa54f6d`; the flat name is required because the existing vendor
  story branch occupies the hierarchical ref prefix.
- Left both story branches untouched and performed no phase merge.
- Persisted the exact resume procedure in
  `REPORTS/TASK-product-authoring-p3-phase-checkpoint.md`.

## 2026-08-20 — Tracked vendor Next.js agent guidance

- Inspected and confirmed vendor `AGENTS.md` and `CLAUDE.md` are generated
  Next.js guidance files; staged no other vendor files.
- Committed them as vendor `5f4209d` on
  `product-authoring-pluggable-families-p3-vendor-authoring-verification` and
  pushed normally.
- Marked them intentionally tracked so another machine receives the same
  Next.js guidance after checking out the P3 branch.

## 2026-08-21 — Audited retail contracts across siblings

- Audited backend authoring/import/product responses against vendor,
  consumer, and mobile retail schemas. No authoring-profile leakage or
  product/cart/order/SKU incompatibility was found.
- Backend focused authoring/import/product regression passed 39 tests and 213
  assertions; consumer formatting, lint, and TypeScript passed.
- Recorded the mobile executable-toolchain gap and remaining release risks in
  `REPORTS/TASK-product-authoring-cross-repo-contract-verification.md`.

## 2026-08-21 — Restored mobile verification dependencies

- Installed the mobile repository dependencies from its existing `bun.lock`
  with `bun install --frozen-lockfile`; no tracked files changed.
- Confirmed the original missing-tooling problem is solved. Remaining mobile
  failures are separate remediation work: 35-file formatting drift, ESLint 10
  incompatibility with `eslint-plugin-react@7.37.5`, existing TypeScript
  errors, and Expo SDK patch/package warnings.
- Kept those changes out of the product-authoring phase pending a dedicated
  mobile remediation decision.

## 2026-08-21 — Deferred mobile Expo health remediation

- Persisted the mobile formatting, ESLint, TypeScript, Expo Doctor, and
  package-warning findings in `REPORTS/TASK-mobile-expo-health-remediation.md`.
- Kept mobile remediation separate from product-authoring P3/P4/P5; no mobile
  application code or dependency manifest was changed.
- Returned the active continuation point to the product-authoring P3
  checkpoint and remaining Verification Gate.

## 2026-08-21 — Completed and merged retail vendor P3/3A verification

- Approved the accepted P3/3A scope after backend regression, vendor checks,
  browser personas, and the static cross-repository retail contract audit.
- Merged backend phase `01aa4ab` into story commit `e64189c` and pushed
  `product-authoring-pluggable-families/main`.
- Merged vendor phase `5f4209d` into story commit `7dfba44` and pushed
  `product-authoring-pluggable-families`.
- Left `release-next` untouched. Import browser verification, clean vendor
  build, and mobile Expo health remain separately documented debt.

## 2026-08-20 — Correct ProductManagement readiness test fixtures

- Fixed the three residual ProductManagement authorization failures using test fixtures only: the broader-category test now assigns a sellable descendant, and vendor index tests use stores with valid assigned sellable categories.
- Verified 34 focused ProductManagement tests and 111 assertions, PHPStan/Larastan, containerized Pint, and `git diff --check`; no production authorization/readiness files changed.
- Committed backend `f96b078`, merged into story commit `f16a91e`, and pushed. `release-next` remains untouched.

## 2026-08-20 — Correct ProductManagement module colocation

- Corrected the P0 authoring-profile migration and P1/P2 authoring tests that had been placed in backend-level migration/test directories.
- Relocated them into `Modules/ProductManagement/database/migrations/` and `Modules/ProductManagement/tests/Unit/` without changing file contents or migration identity.
- Committed as backend `2c94af5` on `product-authoring-pluggable-families/p2-module-colocation-correction`, merged into story commit `21cf1e0`, and pushed; `release-next` remains unchanged.
- Added M-17 to `MEMORY/DO_NOT_REPEAT.md`, updated the Product Authoring behavior map and plan, and retained `KNOWLEDGE/INVARIANTS.md` as the canonical module-first rule.

## 2026-08-20 — Adopt hierarchical product-authoring branch names

- Renamed the story branch to `product-authoring-pluggable-families/main` because Git cannot keep a branch named `product-authoring-pluggable-families` alongside child refs under that path.
- Renamed and pushed the phase branches as `product-authoring-pluggable-families/p1-family-registry` and `product-authoring-pluggable-families/p2-common-aggregate`.
- Deleted the old story and blunt phase refs after their hierarchical replacements were pushed; no commit history was rewritten and `release-next` was untouched.
- Updated the product-authoring plan and workflow touchpoints to use the hierarchical convention for all future phases and corrective branches.

## 2026-08-20 — Complete product-family registry P1

- Implemented the backend-owned `ProductStrategyRegistry` and changed `ProductStrategyResolver` from a static retail switch to an injected registry boundary.
- Registered only `RetailProductStrategy`; unsupported declared types remain rejected, duplicate registrations fail closed, and a test proves the registry can resolve a future family without activating one.
- Injected the resolver into category authoring and product create/update boundaries while preserving the existing retail persistence strategy and import path.
- Verified with 26 focused tests and 86 assertions, PHPStan/Larastan with no errors, explicit-file Pint formatting, and `git diff --check`.
- Committed backend phase branch as `1cb74aa`, merged into story branch as `9ee1826`, and pushed `product-authoring-pluggable-families`. `release-next` remains untouched.
- Phase evidence is persisted in the Drive `ecommerce/product-authoring-pluggable-families/verification` folder.

## 2026-08-20 — Tightened Git commit/push and phase-merge workflow

- Clarified that a plain “commit and push” request means normal `git add`, `git commit`, and `git push` from the correct repository root; GitHub connectors, `gh`, and PR publishing require explicit GitHub/PR intent.
- Locked the product-authoring branch flow: cosmetic branches integrate into `release-next`, the story branch is `product-authoring-pluggable-families`, phase branches merge back only after verification, and every merge waits for explicit user approval.
- Recorded the prior tooling confusion in `MEMORY/DO_NOT_REPEAT.md` and linked the product-specific branch names and recovery flow from the implementation plan.

## 2026-08-20 — Established engineering-document Drive root

- Established the connected Drive folder `ecommerce` as the required root for new engineering design, investigation, triage, plan, and verification artifacts, organized with related work co-located.
- Kept brain governance and state files in their authoritative local locations; no new engineering artifact is to be created outside the Drive root.
- Verified the Drive root and created the product-authoring workstream structure: `design`, `investigations`, `triage`, `plans`, and `verification`. Folder: https://drive.google.com/drive/folders/1nqhntB1t11lM6ibjYH8nEbxOizdg_yBp.
- Uploaded the active product-authoring plan into the Drive `plans` folder: https://drive.google.com/file/d/1XWcFRBfjWjhwyPZX_onZ1m1eS-46WMG-/view?usp=drivesdk.
- Synchronized local `main` and `release-next` branches with origin in backend and vendor, then created and pushed `product-authoring-pluggable-families` from `release-next` in both repositories.

## 2026-08-19 — Persisted pluggable product-family architecture plan

- Recorded the architecture continuation from the retail-only authoring rollout: a common product aggregate, family-owned extension structures, category/profile authority, and an injected family registry.
- Confirmed that the current retail strategy seam is partial; the static resolver, retail-shaped commerce assumptions, and unsupported enum values must not be treated as completed pluggability.
- Sequenced implementation into P0-P8 with registry-first work, schema/validation separation, backend authoring contracts, vendor rendering, one fully specified non-retail vertical slice, consumer commerce gates, and operational activation.
- Explicitly deferred new family activation until pricing, availability, cart/order, fulfillment, cancellation/refund, import, and cross-repository contracts are complete. Evidence: `REPORTS/TASK-product-authoring-pluggable-families-plan.md`.
- Locked the profile-version rule: products retain an immutable authoring-profile reference; category/profile changes require explicit versioning and migration rather than silently changing existing product meaning.

## 2026-08-18 — Scoped local image serving automation

- Diagnosed the vendor edit preview failure: the database image row and local file existed, but the local FrankenPHP public root lacked `public/storage`, so the URL returned a JSON 404.
- Added a local Docker-only one-shot `storage-link` helper before FrankenPHP and queue startup.
- Explicitly kept production Compose and production asset-serving assumptions unchanged.

## 2026-08-18 — Corrected onboarding bootstrap deployment ownership

- Rejected embedding `vendor:ensure-onboarding-bootstrap` in the FrankenPHP serving entrypoint because backend domain/readiness initialization must not be coupled to Docker or repeated on worker restart.
- Established the platform-independent release/init contract: run the backend command after migrations and require success before API exposure.
- Added the cross-repository ownership review checklist, backend deployment runbook reference, invariant, and mistake-prevention rule.

## 2026-08-18 — Made vendor onboarding bootstrap deployment-safe

- Persisted the business rule that store-type onboarding defaults are required runtime configuration because they establish initial category authority and readiness.
- Added startup validation/seeding with idempotent first-install behavior, PostgreSQL startup locking, and fail-closed handling for partial admin configuration.
- Recreated FrankenPHP locally; startup seeded 5 store types, 5 onboarding sets, and 60 category links, then passed a no-write readiness recheck.

## 2026-08-18 — Recorded onboarding state notification backlog

- Added a future task to notify vendors on every persisted onboarding state entry through the existing state machine authority.
- Explicitly deferred channel, template, recipient, preference, retry, idempotency, and outbox implementation decisions.

## 2026-08-18 — Implemented vendor readiness surface and dashboard gate

- Added backend readiness authorization for vendor KPI dashboard summaries and a controlled onboarding-surface API using the existing onboarding state machine.
- Added the vendor `/onboarding` renderer, readiness-aware landing navigation, dashboard denial redirect, and conditional omission of the empty “Needs your attention” card.
- Verified the first slice with 9 backend tests/54 assertions, focused PHPStan and Pint, vendor ESLint/TypeScript, and a production Next.js build. Browser validation and final code-repository publication remain pending.

## 2026-08-18 — Locked vendor readiness surface and dashboard authority

- Persisted the product decision that incomplete vendors belong on an action-oriented onboarding surface and must not see KPI dashboards.
- Defined backend readiness gating, conditional omission of empty “Needs your attention” content, and controlled API-composed card metadata as the target architecture.
- Explicitly kept the registration OTP Back button as a separate bug and outside this business-rule decision.
- Recorded the current implementation gap and future verification boundary in `REPORTS/TASK-vendor-readiness-surface-and-dashboard-authority.md`, with concise preservation semantics in `MAP/behavior-map.md`.

## 2026-08-15 — Added ClickUp story skill

- Added the canonical repository-aware ClickUp story skill under `SKILLS/clickup-story/`.
- Added `KNOWLEDGE/CLICKUP_WORKFLOW.md` for hierarchy, List ownership, reconciliation, closure, and MCP safety semantics.
- Registered the skill in `INDEXES/skills.md`, `AGENTS.md`, and `CORE/CONTEXT_ROUTER.md`; added deployment provenance to `RUNBOOKS/skill-deployment.md`.
- Cursor and Codex mirrors were deployed and verified byte-for-byte on 2026-08-15.

## 2026-08-15 — Drafted vendor onboarding ClickUp backfill

- Added a ClickUp-ready parent story, five completed phase work-item bodies, acceptance criteria, verification evidence, and comment drafts to `REPORTS/TASK-clickup-vendor-onboarding-backfill-draft.md`.
- Recorded the pending sync in `MEMORY/ACTIVE_CONTEXT.md`; live ClickUp IDs and hierarchy remain unresolved until connector rate limiting clears.

## 2026-08-15 — Tightened global strict-typing principle

- Promoted the existing one-line strict-typing quality rule into a cross-stack invariant covering PHP, TypeScript, runtime boundary validation, type assertions, pattern reuse, and verification.
- Confirmed existing backend `declare(strict_types=1)`, TypeScript `strict: true`, and Zod contract-validation patterns before documenting the rule.

## 2026-08-15 — Added Bun type-checking for brain tools

- Added `@types/bun`, TypeScript, `tsconfig.json`, and a `typecheck` script so Bun globals are editor- and compiler-typed.
- Tightened `scripts/validate-skill.ts` to narrow Bun YAML output from `unknown` mappings instead of relying on unsafe property access.

## 2026-08-15 — Completed vendor onboarding retention follow-up

- Added the backend `vendor:purge-abandoned-onboarding` command with dry-run, configurable retention, strict eligibility, and daily overlap-safe scheduling.
- Updated the vendor onboarding roadmap and operational runbook with the purge procedure and verification evidence.
- Added the completed purge Work Item and standalone ClickUp ticket draft to the queued backfill package for connector recovery.
- Added a maintained backend-local `runbook/` directory and vendor onboarding runbook, linked from the brain runbook and roadmap.

## 2026-08-15 — Persisted feature-semantics shorthand

- Added the always-loaded `Persist feature semantics: <feature>` shorthand to `AGENTS.md`.
- Added the binding workflow to `CORE/DIRECTIVES.md`: inspect verified behavior, update the relevant existing `MAP/behavior-map.md` entry with concise `Intent`, `Must preserve`, `Implementation`, and `Proof` semantics, and avoid duplicates or temporary details.
- Added the standing behavior-preservation check before modifying existing behavior.

## 2026-08-17 — Refresh sibling repositories and reconcile brain baseline

- Fetched remote refs for all five configured siblings from `CORE/SOURCE_OF_TRUTH.md`.
- Fast-forwarded the clean consumer `cosmetic` checkout to `c4424d7`.
- Confirmed backend, Docker, vendor, and mobile `cosmetic`/`bazzarify-config` checkouts were already current and clean.
- Reconciled `MEMORY/.memory-baseline`, `RECONCILIATION/LAST_SCAN.md`, and stack notes after observing the backend Laravel 13/PHP 8.5 and consumer dependency updates.
- Preserved the fetched vendor-onboarding work as `origin/codex/vendor-onboarding-state-machine` without switching active branches.

## 2026-08-11 — Persist backend model table-name convention

- Added durable backend knowledge for `HasStaticTableName::getTableName()` and the `User` model's explicit use of that shared trait.
- Routed the convention through `CORE/ROUTE_MAP_BACKEND.md` and the distilled-knowledge index so backend work loads it during intake.
- Added `M-13` to prevent replacing an established model table-name pattern before inspecting inheritance and traits.
- Preserved the older contradictory incident record as immutable history and documented why it is superseded for current code.

## 2026-08-11 — Persist vendor onboarding implementation roadmap

- Added the durable `vendor-onboarding-state-machine-roadmap.md` continuation point.
- Recorded the delivered foundation and current backend verification evidence.
- Sequenced the remaining work into registration hardening, transactional readiness synchronization, canonical read/frontend migration, and deployment hardening phases.
- Marked frontend migration as blocked until the current vendor checkout is inspected; preserved explicit non-goals and resume/verification gates.

## 2026-08-14 — Complete vendor onboarding Phase 2

- Recorded Phase 2 registration-boundary hardening as complete in the durable roadmap.
- Backend commit `581256d` added resumable onboarding attempts, progress projections, row locking, explicit replay/conflict handling, invalid-OTP safety, token-failure rollback, and configuration-selected local six-digit OTP coverage for signup and password reset.
- Applied migration `2026_08_10_120000_create_vendor_onboardings_table` in batch 16.
- Verified with Pint, PHPStan, and 16 focused tests passing with 82 assertions.
- Promoted Phase 3 transactional store completion and readiness synchronization as the next implementation phase.

## 2026-08-15 — Complete Phase 3 and start Phase 4 canonical read migration

- Recorded Phase 3 as complete after commits `6ac6bb5` and `acee0c1`; store transaction/retry hardening, bulk readiness synchronization, remediation, and restoration coverage passed.
- Inspected the vendor portal and confirmed there is no checkout/cart flow to migrate; the relevant frontend boundary is the session user/store payload and its product-authoring guards.
- Backend commit `92125ad` now emits `store.onboarding` projection fields (`uuid`, `state`, `next_action`, `product_authoring_ready`) in vendor and admin user/store payloads.
- Vendor commits `a9a3700` and `2f1833a` add the matching Zod projection, route store guards/pages/sidebar through it, and expose onboarding progress in admin detail, retaining legacy readiness fields as a compatibility fallback.
- Phase 4 is unblocked and in progress; product-import target-store eligibility remains a separate contract by design.

## 2026-08-11 — Brain path and reconciliation tightening

- Removed the duplicated backend absolute path from `AGENTS.md`; sibling path authority remains solely in `CORE/SOURCE_OF_TRUTH.md`.
- Refreshed `RECONCILIATION/LAST_SCAN.md` against the current checkout and live sibling roots.
- Confirmed all five configured siblings resolve to independent git roots and refreshed observed framework versions from live manifests.
- Preserved historical report references and compatibility redirects unchanged.

## 2026-08-10 — Brain architecture tighten (Sellthru-style harness)

Reshaped brain into tight kernel without changing sibling absolute paths or introducing `.cursor/`.

- Added `CORE/DIRECTIVES.md`, `CORE/SOURCE_OF_TRUTH.md` (sole sibling table), `CORE/CONTEXT_ROUTER.md`, `CORE/ROUTE_MAP_*`, `CORE/TASK_LIFECYCLE.md`, `CORE/DIGESTION_PROTOCOL.md`
- Split former root `GOVERNANCE.md` into binding directives + `REFERENCE/GOVERNANCE.md` (explanations) + redirect stub
- Moved `MEMORY/skills` → `SKILLS/`, `MEMORY/runbooks` → `RUNBOOKS/`, durable memory/docs → `KNOWLEDGE/`, `TASK.md` → `MEMORY/ACTIVE_CONTEXT.md`
- Added `TEMPLATES/`, `MEMORY/DO_NOT_REPEAT.md`, `INDEX.md`, `HELP.md`
- Preserved Verification Gate, authorship-home SSOT, immutable behavioral-inconsistencies, no tool-shadow dirs
- REPORTS bulk archival not in this pass


## 2026-04-24 (Retire `last_commit.txt` as an authoritative brain component)
- Trigger: `last_commit.txt` had accumulated nested self-diffs (the file echoed its own prior diff lines recursively) and no longer contributed drift context distinct from `MEMORY/.memory-baseline`. User directed removal as out of workspace intent.
- Brain changes:
  - `AGENTS.md` -> `Workspace Discipline`: dropped `last_commit.txt` from the "do not replace" sentence and from the authoritative brain components enumeration.
  - `CORE/LIFECYCLE.md` -> `1. Issue Intake`: drift-context check now references only `MEMORY/.memory-baseline`.
  - `CORE/RECONCILIATION_PROTOCOL.md` -> `Required Inputs`: `last_commit.txt` removed; `MEMORY/.memory-baseline` remains the sole drift anchor.
  - File removed from the workspace root.
- Preserved as-is (historical snapshots; editing would rewrite history): `RECONCILIATION/LAST_SCAN.md` (2026-03-09 scan) and `MEMORY/distilled/workspace-brain-audit-2026-03-09.md` continue to mention `last_commit.txt` because at that point in time it did exist.
- Rationale: single drift anchor (`MEMORY/.memory-baseline`) avoids a second file that was never reconciled against reality and had degenerated into self-recursive noise.

## 2026-04-24 (Sibling Repository Layout anchor; `backend` recognized as peer sibling; version stamps refreshed)
- Trigger: agent repeatedly miscategorized the Laravel backend. First it assumed `/Users/apache/techbizz/bazarify-backend` as the backend repo; then, after being corrected, it treated `bazzarify-docker/src/backend` as a subpath of `bazzarify-docker` rather than as its own sibling git repository. User pointed out that `/Users/apache/techbizz/bazzarify-docker/src/backend` is an independent git repo (remote `git@github.com:susantp/ecommerce.git`, own branches, own hooks) that merely happens to be nested inside the `bazzarify-docker` working tree for dev convenience. The brain had no single authoritative sibling layout and skill descriptions conflated the two repos.
- Brain changes:
  - `GOVERNANCE.md` -> `Workspace Scope` -> `Sibling Repository Layout`: new canonical table. The `backend` sibling is listed as a first-class peer alongside `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, and `bazzarify-docker`. Explicit rules: "backend" always refers to the `backend` sibling (not `bazzarify-docker`); every "all siblings" enumeration in the brain MUST include `backend`; git operations for backend work target the `backend` sibling directly; `bazzarify-docker` is infra-only.
  - `AGENTS.md` -> `Workspace Discipline` + `Backend Delivery Discipline`: reference the layout anchor; clarify that runtime commands use the `bazzarify-docker` compose file while source/git operations target the `backend` sibling.
  - `MEMORY/invariants.md` (`API Contract Parity`, `Persistent-Worker Reload Parity`, cross-stack sibling enumeration in `Deprecated API Discipline`): rewritten to name `backend` as the source-of-truth sibling and include it in every sibling enumeration.
  - `MEMORY/skills/{deprecation-migration,residue-cleanup,api-envelope-contract}/SKILL.md`: frontmatter descriptions and scope bullets enumerate `backend` as a peer sibling; `PHP / Laravel` section headers now bind to `backend` instead of `bazzarify-docker`; body text refers to `backend/...` paths with the sibling anchor instead of `bazzarify-docker/src/backend/...`.
  - `MEMORY/runbooks/{backend-tests-runbook,octane-reload,binary-downloads,envelope-schema-debugging}.md`: path references rooted at `backend` sibling with anchor cross-reference.
  - `MEMORY/distilled/{api-contracts-and-canonicalization,verification-and-runtime-stability,vendor-store-and-product-ownership}.md`: "Affected Repositories Or Modules" headers list `backend` as a sibling.
  - `CORE/LIFECYCLE.md`: Pint cleanup rule anchored at `backend` sibling.
- Rationale: sibling identity is structural. The `backend` sibling has an independent git repo, remote, and release cadence; conflating it with `bazzarify-docker` produced cross-repo bugs (e.g. the commit-msg hook belongs in the `backend` repo, not the docker repo). Centralizing the layout in `GOVERNANCE.md` keeps single-home discipline; every other brain file now references that anchor.
- Cross-sibling action this session: committed `.githooks/commit-msg` (mode `100755`) in the `backend`, `bazzarify-consumer`, and `bazzarify-app` siblings. `core.hooksPath=.githooks` confirmed on all three; `bazzarify-vendor` and `bazzarify-docker` had no hook changes in flight.
- Tech-stack version refresh (drift correction): replaced stale "Next.js 15+" labeling with current versions across `GOVERNANCE.md`, `MEMORY/skills/deprecation-migration/SKILL.md` (scope bullet, stack section header), `MEMORY/skills/residue-cleanup/SKILL.md`, and `MEMORY/skills/api-envelope-contract/SKILL.md`. Canonical stack stamps now match on-disk `package.json` / `composer.json`: `backend` = PHP 8.4+ / Laravel 12.x / Octane 2.x on FrankenPHP; `bazzarify-vendor` = Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x / Tailwind 4.x; `bazzarify-consumer` = Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x; `bazzarify-app` = Expo SDK 54.x / React Native 0.81.x / React 19.x / TypeScript 5.9.x / Zod 4.x.

## 2026-04-23 (Product Admin Store Filter + Spatie partial-on-integer Postgres crash fix)
- Trigger: admin host needed a product-list store filter without forking a parallel admin-only `/products` page. During post-implementation verification the user reported that applying the Status filter wiped the entire toolbar down to search + Apply button on the real (Postgres) dev environment — exposing a pre-existing `allowedFilters` defect that sqlite-based feature tests could not see.
- Brain changes: none. No invariant added (the Spatie partial-vs-exact-on-non-text-column trap is a candidate for a future invariant but deliberately deferred — see Follow-up below). No AGENTS.md rule added.
- Applied:
  - Backend (`bazzarify-docker/src/backend/Modules/ProductManagement`):
    - `app/Http/Controllers/Product/ProductController.php` — admin-only async store filter. New `storeOptions()` endpoint (admin-gated via `abort(403, ...)`) serving searchable store options labeled `Vendor Name - Store Name`. `index()` threads the authenticated user and request into `tableMeta()`, which `array_unshift`es a `ServerDataTableMeta::asyncSelect` definition keyed to `filter[store_uuid]` with `source: 'product-store-options'`. `AllowedFilter::callback(Product::COL_STORE_UUID, ...)` no-ops for non-admins. `stripDisallowedStoreFilter()` scrubs `filter.store_uuid` from the request query for vendor callers before QueryBuilder inspects it. `resolveSelectedStoreOption()` hydrates the picker's selected label on reload. Status-filter fix: `Product::COL_STATUS` → `AllowedFilter::exact(Product::COL_STATUS)` (bare string defaulted to Spatie's partial filter, which emits `LOWER("status") LIKE '%v%'`, rejected by Postgres on the integer `status` column; the caught `QueryException` wiped `data.payload.table`, so the Next page's `table ?? fallback` rendered `filters: []`).
    - `Modules/Core/app/Support/ServerDataTableMeta.php` — new `asyncSelect()` factory (`{ type: 'async-select', key, label, source, placeholder?, selectedOption? }`, null-pruned via `array_filter`).
    - `Modules/ProductManagement/routes/api.php` — `GET products/store-options` registered (auth:sanctum); `IdempotencyKey` middleware promoted from FQN to `use` import for consistency.
    - `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php` — 3 new tests (admin filter by `store_uuid`, vendor `store_uuid` ignored, admin store-options labeling) plus 1 regression test for the status-filter envelope. 12 passed / 36 assertions (was 8 / pre-existing).
  - Vendor (`bazzarify-vendor`):
    - `src/modules/core/domain/schemas/ServerDataTableMeta.ts` — discriminated-union branch `async-select` with `{ type, key, label, source, placeholder?, selectedOption? }`; `selectedOption` is `.nullable().optional()` per `ApiResponseSchema` shape discipline.
    - `src/modules/core/components/client/AsyncFilterSelect.tsx` (new) — shadcn Popover + Command combobox, 200ms debounce on search, `useTransition` for the fetch, `resolvedOption` re-syncs from the `selectedOption` prop so reload preserves the chosen label.
    - `src/modules/core/components/client/TableFilterToolbar.tsx` — route the `async-select` case through `AsyncFilterSelect`.
    - `src/modules/product.management/actions/product.ts` — new server action `actionGetProductStoreOptions(search?)`, envelope-validated via `ApiResponseSchema(ProductStoreFilterOptionPayloadSchema).safeParse`.
    - `src/modules/product.management/schemas/ProductFilterSchema.ts` (new) — `ProductStoreFilterOptionSchema` (`value: z.uuid()`, `label: string`) + payload wrapper, both `.strict()`.
    - `src/modules/product.management/index.d.ts` — `TProductStoreFilterOption`, `TProductStoreFilterOptionPayload`.
    - `src/modules/product.management/config/routes/product.ts` — `storeOptions` route entry.
    - `src/modules/vendor/domain/requireVendorStoreGuard.ts` — `super-admin` / `admin` bypass the vendor-store-required redirect so admins can reach `/products` on the admin host without forking a parallel page.
- Verified: `pint` clean on all touched backend files. `php artisan test --filter=ProductStoreOwnershipEnforcementTest` — 12 passed / 36 assertions. `php artisan octane:reload` — workers reloaded post-fix so both the admin store filter and the status-filter fix are live. `bunx tsc --noEmit` clean in vendor.
- Follow-up:
  - Two latent partial-LIKE-on-non-text-column defects remain in the same `allowedFilters([...])` list and are not yet reachable from the table meta UI: `'category_id'` (no such column on products; categories live in a pivot) and `BaseModel::COL_DELETED_AT`. Both 500 under Postgres if any caller sends the matching `filter[...]`. Should be converted to `AllowedFilter::exact` or dropped in a future pass.
  - Candidate invariant: "Spatie `allowedFilters([...])` bare-string registration defaults to partial/LIKE, which crashes Postgres on non-text columns and sqlite tests cannot surface it". Not added in this slice because the user's sign-off was scoped to the report + commit, not a brain rule. Worth revisiting if we see a second occurrence in any other module.
  - Browser smoke on admin `/products` (filter interactions, create/edit/view navigation after guard widening) is still pending.

## 2026-04-20 (Governance — Verification-to-Cleanup user sign-off gate)
- Trigger: user noticed that code commits, brain reconciliation, and stray-plan cleanup were all shipping immediately after verification without awaiting explicit approval. Asked why the approval gate they assumed was persisted is not in play. Audit of the brain confirmed the opposite rule was written: `GOVERNANCE.md` line 29 and `CORE/TASK_LIFECYCLE.md` phase-6 closing line both told agents to "commit by default rather than waiting for the user to restate commit preference" once verification had passed. User chose `yes_gate` — invert the policy so the lifecycle pauses at the Verification→Cleanup boundary until the user signs off explicitly.
- Brain changes:
  - `GOVERNANCE.md` → replaced the "commit by default" bullet with a two-bullet gate: (1) after Verification, the agent presents outcome and waits for an explicit same-session affirmative before entering Cleanup / Commit / Documentation Update; silence or a pivot does not count; trivial one-character / comment-only fixes may skip the gate; any new file, new invariant, cross-repo change, new dependency, or brain edit always requires it; (2) the gate is symmetric across code commits, brain reconciliation, and stray-plan cleanup — agents must not ship the ungated class (e.g. plan deletion, brain writes) first while the gated class (code commits) is still waiting.
  - `CORE/TASK_LIFECYCLE.md` → phase 5 (Verification) gains a closing bullet that pauses the lifecycle and requires explicit go-ahead before advancement. Phase 6 (Cleanup) gains a leading bullet forbidding pre-staged cleanup/commit work while waiting. Phase 6's former closing bullet (commit is the default closeout) is rewritten to "once signed off, commit is the expected closeout — do not leave a signed-off slice uncommitted" — preserving the anti-stall clause but only after the gate has passed.
  - `AGENTS.md` → new cross-repo operating rule (placed at the top of the rules block) spelling out the gate contract: what the agent presents, what it MUST NOT do before sign-off (commit code, reconcile brain at the enumerated paths, delete plans in `~/.cursor/plans/**` or `REPORTS/**`, advance the "commit" TODO), what counts as a valid affirmative, what does not (silence, thanks-only, topic pivot, clarifying question), the trivial-fix exception, and the symmetry requirement across all three action classes.
- Applied: this policy change is the first slice to practice the new gate — the four diffs were drafted in-message, presented to the user for review, explicit "go ahead finalize it" was received, and only then committed.
- Verified: `rg -n "commit by default" GOVERNANCE.md CORE/` returns zero matches; `rg -n "explicit go-ahead" GOVERNANCE.md CORE/ AGENTS.md` returns the three expected hits; the previous Dashboard slice's commits (`b2a72f8`, `d0ee99a`, `29e80dd`) are acknowledged as having shipped under the old rule and are retained per the user's explicit instruction on question `current_slice`.
- Follow-up: future agent slices must treat the Verification-to-Cleanup gate as merge-blocking workflow discipline. When a slice's verification is self-evidently trivial (typo / comment-only), the agent should still state why it is skipping the gate rather than silently advancing. When a slice mixes trivial and non-trivial edits, the gate applies to the whole slice (the non-trivial portion dominates).

## 2026-04-20 (Tenant-Scoped Summary Envelope — Dashboard overview module)
- Trigger: user asked for a tenant-specific dashboard homepage (vendor-scoped for vendors, cross-tenant for admin/super-admin) with a reusable, lean API and live queries + 60s cache + 7/30/90-day period toggle. The existing homepage was a placeholder card. Phase 1 explicitly collapses `admin` and `super-admin` into the `global` scope because the backend has no store-allowlist model yet.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Tenant-Scoped Summary Envelope (2026-04-20)` after `Variant Editor Parity`. 8 rules: (1) single invokable `GET /api/v1/dashboard/summary?window=7d|30d|90d`, canonical `data.payload.summary` envelope, consumer validates with `z.safeParse`; (2) `DashboardScope::fromUser` resolves scope once; admin+super-admin collapse to `global` until an allowlist model exists; (3) vendor order predicate joins `order_items.store_uuid` and revenue sums `order_items.row_total` (a single order may carry items from multiple stores) with a merge-blocking non-leakage feature test; (4) `KpiPayload { value, previous, deltaPct, sparkline }` uniform shape; (5) period lives in URL query string, client toggle uses `router.replace` inside `useTransition`; (6) `AttentionBuilder` owns zero queries; (7) `Cache::remember("dashboard:summary:{scope->cacheKey()}:{window}:vN", 60, ...)` with cache-miss fallthrough; (8) raw `GROUP BY` over `Product` must `->withoutGlobalScope(DefaultColumn::class)` or Postgres strict mode rejects the query. Composes with `API Envelope Schema Contract` and `Contract And Envelope`.
  - `AGENTS.md` → new cross-repo merge-blocking operating rule enumerating all 8 points, inserted above the `Variant Editor Parity` rule.
- Applied:
  - Backend (`bazzarify-docker/src/backend/Modules/Dashboard` — new module):
    - `module.json`, `composer.json`, `modules_statuses.json` entry registering the module under `api/v1/dashboard`.
    - `routes/api.php`: `Route::get('summary', DashboardController::class)->name('summary')`.
    - `app/Providers/DashboardServiceProvider.php` + `RouteServiceProvider.php`: `Dictionary::SUBDOMAIN_PLACEHOLDER` with `['api','ensure.acceptJson','auth:sanctum']`, prefix `api/v1/dashboard`, name `api.v1.dashboard.`.
    - `app/Http/Controllers/DashboardController.php` (invokable): validates, resolves scope, delegates to service, wraps `self::handleSuccess('Dashboard summary', ['summary' => $payload])`.
    - `app/Http/Requests/DashboardSummaryRequest.php`: `window` in `['7d','30d','90d']`, default `7d`; typed accessors `window()` / `days()`.
    - `app/Services/Scope/DashboardScope.php`: readonly `{ kind, storeUuids, isVendor(), isGlobal(), isEmpty(), cacheKey() }`; `fromUser` checks `hasRole('vendor')` against `Store::query()->where(owner_uuid, $user->uuid)->value(primary_uuid)`.
    - `app/Services/DashboardService.php`: orchestrates aggregators, merges recent streams, wraps in `Cache::remember('dashboard:summary:{scope->cacheKey()}:{window}:v1', 60, ...)` with a try/catch fallthrough.
    - `app/Services/Aggregators/OrdersAggregator.php`: orders count via scoped `Order` query (vendor uses `whereExists` on `order_items.order_uuid = orders.uuid AND store_uuid IN (...)` — no join so COUNT doesn't inflate), revenue sums `OrderItem.row_total` for vendor / `Order.grand_total` for global; daily buckets keyed by `DATE(created_at)`; 5-row recent feed; `stuckConfirmed` (>24h in CONFIRMED status).
    - `app/Services/Aggregators/ProductsAggregator.php`: active + draft status counts as of `$asOf`, daily buckets restricted by status, 5-row "recent active" feed, `staleDrafts` (>7d in DRAFT). Uses `->withoutGlobalScope(DefaultColumn::class)` for raw aggregations (DefaultColumn appends `uuid, status` to explicit selects, which PG strict mode rejects).
    - `app/Services/Aggregators/ImportsAggregator.php`: imports count in window + daily buckets + 5-row recent feed + failed/partial counts for attention.
    - `app/Services/Aggregators/TenantsAggregator.php` (global only): stores + users totals + daily buckets + top-5 stores by product count with revenue (join `stores` ← `products`, secondary `order_items` SUM by `store_uuid`).
    - `app/Services/Attention/AttentionBuilder.php` (pure): composes `store_onboarding` (vendor without store), `import_failed`, `import_partial`, `draft_stale`, `order_stuck` from aggregator counts and user/scope signals; owns zero queries.
    - `app/Support/KpiPayload.php`: readonly `{ value, previous, deltaPct, sparkline }` with a `build()` factory that produces `null` / `100.0` / percentage delta according to the invariant.
    - `tests/Feature/Http/Controllers/DashboardControllerTest.php`: 6 cases — auth required, invalid window, global super-admin envelope shape, vendor scope omits `stores`/`users` KPIs and surfaces `import_failed` attention, vendor-without-store emits `store_onboarding`, cross-tenant revenue non-leakage with two stores seeded.
  - Vendor frontend (`bazzarify-vendor/src/modules/dashboard`):
    - `schemas/dashboard-summary-schema.ts`: `DashboardSummarySchema` (+ `DashboardSummaryPayloadSchema`) mirroring envelope shape; `DASHBOARD_WINDOWS` const, `DashboardWindow` / `DashboardScope` / `TDashboardSummary` types exported.
    - `actions/getDashboardSummary.ts`: `"use server"`; `authAxiosInstance().get("/dashboard/summary?window=...")`; `ApiResponseSchema(DashboardSummaryPayloadSchema).safeParse(...)`; returns `TDashboardSummary | { error, errorCode? }` — schema failure logs issues and returns `{ error }` rather than loosening the schema.
    - `components/server/DashboardContainer.tsx` (rewritten): reads `?window` from Next.js `searchParams`, calls `actionGetDashboardSummary`, renders `PageContainer` with `DashboardPeriodToggle` in `actionSlot`, then KPI grid, attention + recent activity two-column split, and a global-only `DashboardTopStores` panel.
    - `components/client/DashboardPeriodToggle.tsx`: shadcn `ToggleGroup` (7d/30d/90d) + `router.replace` inside a `useTransition` — URL is the source of truth for the window.
    - `components/client/DashboardKpiGrid.tsx`: fixed tile order by scope; vendor scope adds a derived Revenue-per-order tile computed in-component from `orders` + `revenue`.
    - `components/client/DashboardKpiTile.tsx`: value (NPR currency or integer), delta pill (green up / red down / neutral, `invertDelta` supported for "drafts"), inline Sparkline.
    - `components/client/Sparkline.tsx`: ~60-LOC pure SVG `<polyline>` + filled area; zero chart libs.
    - `components/client/DashboardAttentionList.tsx`: severity-coloured row cards, count badge when `count > 1`, empty-state message.
    - `components/client/DashboardRecentActivity.tsx`: icon-per-kind, relative timestamps via `date-fns.formatDistanceToNow`.
    - `components/client/DashboardTopStores.tsx`: global-only revenue + product-count leaderboard.
- Verified: `tsc --noEmit` clean on vendor. `php -l` clean on all 14 new backend files. `composer dump-autoload -o` + `php artisan module:list` confirm the module is registered. `php artisan route:list --path=dashboard` exposes `GET /api/v1/dashboard/summary`. Pest: 6 of 6 feature tests green under SQLite. Postgres strict-mode regression confirmed fixed: raw SQL from the repro case now renders as `select DATE(created_at) as day, COUNT(*) as c from "products" where status=1 and ... group by day` — no `uuid, status` leakage.
- Follow-up: (a) phase 2 introduces a `store_allowlist` model so `admin` can have genuine cross-tenant reads distinct from `super-admin`; at that point `DashboardScope::fromUser` branches `admin → scoped-admin` instead of `admin → global`. (b) If a second consumer needs `KpiPayload` / `Sparkline`, extract to a shared primitives module. (c) Real-time updates (websocket / SSE) are deliberately out of scope for phase 1 — the 60s cache + URL-driven period toggle is the freshness contract.

## 2026-04-20 (Variant Editor Parity — phase 1 refactor covers create + edit, UI/state only)
- Trigger: after shipping `Sparse-Variant Edit Parity`, architectural review of `useVariant` + `AttributeSelector` + `VariantGrid` flagged eight non-standard patterns vs Shopify/Medusa/Saleor baselines (no explicit per-row delete, index-based React keys, attribute cap absent, cartesian regeneration on single-value changes, no bulk edit, cascade remove without confirmation, server-persisted vs draft rows indistinguishable at identity layer). User chose "UI/state only, cap at 3 attributes, both create and edit in-scope" as the north star for phase 1.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Variant Editor Parity (2026-04-20)` after `Sparse-Variant Edit Parity`. 9 rules: (0) create ≡ edit parity unless explicitly differentiated; (1) row identity = UUID or stable `tmp-<uuid>`, never index — React keys, input refs, image refs, and selection state all key off `rowId`; (2) explicit per-row delete + `removed_variant_uuids[]` top-level FormData envelope + confirmation for UUID rows; (3) cartesian is opt-in/bootstrap-only — subsequent rows come from explicit "Add variant" or "Generate missing combinations"; (4) cascade-delete confirmation with mode-aware copy; (5) 3-attribute cap enforced at 3 layers (backend FormRequest → hook → UI tooltip); (6) grandfather clause for legacy products whose current count already exceeds 3 — edit stays open with `max(3, current)` as the effective cap; (7) bulk edit is rowId-driven; (8) FormData envelope fixed — `removed_variant_uuids` rejected on create via `size:0`, each UUID must belong to product on update. Composes with `Sparse-Variant Edit Parity` and `SSR Render Determinism`.
  - `AGENTS.md` → new cross-repo merge-blocking operating rule enumerating all 9 points, inserted after the `Sparse-Variant Edit Parity` rule.
- Applied:
  - Backend (`bazzarify-docker/src/backend/Modules/ProductManagement`):
    - `app/Support/VariantAttributeCap.php` (new): `MAX_ATTRIBUTE_DIMENSIONS = 3` constant, `countForProduct(Product)` = distinct attribute_uuid count via `variant_attributes` join, `applyToValidator(validator, variants, cap)` adds a `variants` error when the payload references more than `cap` distinct `attributeUuid` values.
    - `app/Http/Requests/CreateProductRequest.php`: `withValidator()` applies a fixed cap of 3; `removed_variant_uuids` must be an array sized 0 on create.
    - `app/Http/Requests/UpdateProductRequest.php`: `withValidator()` applies `max(3, countForProduct($product))` as the cap (grandfather clause); new `removed_variant_uuids[]` rule with `Rule::exists` scoped to the product under the route-model-bound `product`.
    - `app/Contracts/Operations/Retail/RetailVariantOpsInterface.php` + `app/Services/Operations/Retail/RetailVariantOps.php`: new `deleteMany(Product, string[])` method — validates ownership (all UUIDs belong to the product), soft-deletes the matching variants in one call. Ownership mismatch → `ValidationException` on `removed_variant_uuids`.
    - `app/Services/PersistenceStrategies/RetailProductStrategy.php::update()`: consumes `$data['removed_variant_uuids']` and routes to `variantOps->deleteMany()` before precheck/update loop.
  - Vendor frontend (`bazzarify-vendor/src/modules/product.management`):
    - `hooks/useVariant.ts`: rewrote. New public shape `{ toggleValue, removeValue, combinations, rows, variantData, columns, addVariant, generateMissingCombinations, deleteRow, bulkApply, removedVariantUuids, resetRemovedVariantUuids, variantCountByValue, attributeCap }`. Row identity = `variantData[key].uuid` or `rowIdsRef.current[key]` with a lazy `tmp-<uuid>` allocation. `applyToggle` now returns `{ ok:false, reason:"cap" }` when adding a new dimension past the configured `attributeCap` (default 3, caller may raise for grandfather). Cascade removal of a value collects UUIDs of dropped server rows into `removedVariantUuids`. New `addVariant(combo)` / `generateMissingCombinations()` / `deleteRow(rowId)` / `bulkApply(rowIds, patch)`.
    - `index.d.ts`: `VariantRow` + `VariantToggleResult` types; `VariantSelectorState` gains `{ attributeCap, variantCountByValue }` and toggle/remove return `VariantToggleResult`; `VariantState` gains `{ rows, addVariant, generateMissingCombinations, deleteRow, bulkApply, removedVariantUuids }`.
    - `hooks/useProductAuthoring.ts`: passes `attributeCap = mode === "update" ? max(3, legacyAttributeCount) : 3` into `useVariant`. Hydration computes `legacyAttributeCount` from `product.variants[].attributes[].attribute.uuid` distinct count. Submission appends `removed_variant_uuids[N]` as top-level FormData alongside `removed_product_image_uuids[N]`.
    - `ui/AttributeSelector.tsx`: wrapped in `TooltipProvider`, reads `attributeCap` and `variantCountByValue` from props. Toggling a value that would activate a new dimension past the cap surfaces a toast and a tooltip on the disabled select. Removing a value that would drop more than one row opens an `AlertDialog` with the affected-count copy.
    - `ui/VariantGrid.tsx`: switched React keys from index to `row.rowId`. Added a leading selection-checkbox column (header has tri-state select-all), added a trailing delete-button column; UUID-backed deletions route through a per-row `AlertDialog`. Image input refs now key on `rowId` so focus/file-input state survives arbitrary toggles.
    - `ui/AddVariantDialog.tsx` (new): dialog rendering one `Select` per active attribute; hardens against duplicate combos using the live `existingComboKeys` set.
    - `ui/VariantBulkEditBar.tsx` (new): price / stock / availability patch bar; shown only when `selectedRowIds.size > 0`; patch fields left blank leave the corresponding field untouched.
    - `ui/ProductVariant.tsx`: orchestrates the new pieces. Lifts `selectedRowIds` state, passes it to bulk bar and grid, and clears row selection on delete. Hides the "Add variant" + "Generate missing combinations" strip until at least one attribute is active.
    - `components/client/product/Create.tsx`: simplified `variantState` prop spread to pass the whole shape (previously destructured a subset, which dropped the new fields).
  - Added shadcn `alert-dialog` via `bunx shadcn@latest add alert-dialog`; no other dependencies added.
- Verified: `tsc --noEmit` clean on vendor; PHP syntax clean on all 6 backend files via `php -l`. Authoring-flow smoke trace (walk-through, not executed): create mode — toggling three attributes seats the cartesian, adding a fourth attribute blocks with toast + tooltip; "Add variant" with a value pre-used is rejected; bulk edit applies price/stock only to checked rows; delete on a `tmp` row drops without confirm. Edit mode — toggling a value that drops a saved variant stages its UUID in `removedVariantUuids` and submits as `removed_variant_uuids[0]`; backend `UpdateProductRequest` `exists` rule rejects UUIDs not owned by the product (422 with field `removed_variant_uuids`); `RetailVariantOps::deleteMany` soft-deletes via Eloquent `$variant->delete()` and the `SoftDeletes` trait on `BaseModel`. Legacy-over-3 simulation — `useProductAuthoring` with a product whose hydration yields 4 active attributes passes `attributeCap = 4` into `useVariant` and matches the backend's `max(3, countForProduct)` grandfather cap; user can edit existing attributes but cannot add a fifth.
- Follow-up: phase 2 (out of scope for this pass) will add drag-reorder for attribute columns, a `position` column on variants, and optional `compare_at_price` / `barcode`. Phase 2 must continue honouring the Variant Editor Parity invariant — specifically points (1), (2), (5), (6).

## 2026-04-20 (Sparse-Variant Edit Parity — product edit grid respects actual variants, not cartesian)
- Root cause: after bulk-importing a product with 2 variants (`Indianred/Small`, `Lightcoral/Medium`), opening the product edit page rendered **4** rows in the variants grid — the 2 real variants plus 2 empty placeholders (`Indianred/Medium`, `Lightcoral/Small`). DB inspection (`variant_attributes` join) confirmed only 2 variants existed. Defect traced to `useVariant` in `bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts`: `combinations` was always derived from the full cartesian product of `variantSelections` (the union of attribute values seen on hydration), regardless of which combos actually existed in `variantData`. For manually-authored products the cartesian grid is the intended UX; for bulk-imported or otherwise sparse variant sets it fabricates records the user never created and the backend never stored. User surfaced this as "duplicate for each variant — one has correct data but other duplicate has none".
- Brain changes:
  - `MEMORY/invariants.md` → new `## Sparse-Variant Edit Parity (2026-04-20)` after `SSR Render Determinism`. Establishes: (1) the displayed row set is the authoritative record set, not a synthetic cartesian of the dimension-selector state; (2) data store drives rendered rows, selector state drives what the user can toggle; (3) toggle semantics — adding a value in an active dimension seeds new rows for that value × other active dimensions' selected values; removing a value drops only rows containing it; crossing the dimension-active boundary (0 ↔ ≥1) rebuilds from cartesian, preserving data by key; (4) hydration seeds exactly the records that exist, never expands to cartesian "to be helpful"; (5) diagnostic signature = user reports variants showing "twice, one empty, one with data" after bulk/partial import, DB has strictly fewer rows than the grid. Composes with `User-Visible Atomicity` and `Live-Catalog Sample Parity`.
  - `AGENTS.md` → new cross-repo merge-blocking operating rule inserted before the `SSR Render Determinism` rule. Applies to every multi-dimension editor (variants, pricing grids, feature flags, tax rules, shipping zones, any future combinatorial authoring surface).
- Applied:
  - `bazzarify-vendor/src/modules/product.management/hooks/useVariant.ts`: rewrote. `combinations` is now `useMemo` over `Object.keys(variantData).map(parseComboKey).filter(c => c.length > 0)` — variantData keys are the single source of truth. New internal `applyToggle(attribute, value)` handles all toggle paths deterministically: dimension-change → cartesian rebuild with data preservation; add in active dimension → seed `value × other-attrs' cartesian` combos; remove → filter out combos containing the value at the attribute's column index. Public `toggleValue` and `removeValue` both delegate to `applyToggle` (removeValue is now a no-op when the value isn't present). `handleVariantChange` / `handleImageUpload` / `handleImageRemove` fall back through a shared `EMPTY_VARIANT_SEED` constant instead of inline `{}` / defaults.
- Verified: `tsc --noEmit` clean on vendor. Behavioural trace for the bug product (`019db2cf-95b9-711b-926d-6be9a664b915`, DB 2 variants): hydration sets `variantData` to 2 entries → `combinations` returns 2 → grid renders exactly 2 rows with data. Create-mode trace: toggling first attr seeds 1 combo; toggling second attr's first value rebuilds from cartesian (1 combo); subsequent value adds seed incrementally; removals filter correctly.
- Follow-up: the Sparse-Variant Edit Parity rule now governs every future combinatorial editor in the Bazarify stack — pricing rules by region × tier, feature flags by env × cohort, tax configurations by jurisdiction × class, shipping zones, etc. Before merging any such editor, confirm the rendered row set derives from the actual record store, never from a cartesian product of the selector state alone.

## 2026-04-20 (SSR Render Determinism — product view page SSR-safe rich-text rendering)
- Root cause: new product inspection view (`bazzarify-vendor/src/modules/product.management/components/client/product/ProductInspectionView.tsx`) rendered rich-text fields via a sanitizer (`sanitizeRichHtml`) that used `DOMParser` behind a `typeof window !== "undefined"` guard. On Node SSR the helper returned `""` and the component fell through to the "No content" empty-row; on the client after hydration the helper returned real sanitized HTML. React surfaced "A tree hydrated but some attributes of the server rendered HTML didn't match the client properties" with a `+ Client / - Server` diff pointing straight at the mismatched `<div>` class and `dangerouslySetInnerHTML.__html`. The user-reported predecessor bug (`input.replace is not a function`) was a separate defect in the same helper — rich-text fields can arrive as Lexical `SerializedEditorState` JSON, not just HTML strings. Both defects composed: one crashed render; the fix for the first introduced the second.
- Brain changes:
  - `MEMORY/invariants.md` → new `## SSR Render Determinism (2026-04-20)` after `Validation Rule Affordance Parity`. Establishes: (1) every pure render-time helper in a Next.js client component MUST produce byte-identical output on Node and browser given the same input; (2) bans browser-only APIs (`DOMParser`, `document`, `window`, `navigator`, `localStorage`, `IntersectionObserver`, `requestAnimationFrame`), environment-branching `typeof window !== "undefined"` that changes visible output, non-deterministic sources (`Date.now`, `new Date`, `Math.random`, `crypto.randomUUID`) committed to rendered text/attributes, and locale-default formatters; (3) fallback pattern = environment-agnostic pure implementation (regex / string parsing) OR defer to `useEffect` + state with a stable server-rendered placeholder; (4) anti-pattern = "guard with `typeof window`" — that IS the mismatch, not the fix; (5) diagnostic signature = Next.js hydration banner's `+ Client / - Server` diff on the offending element. Composes with `Edge-Layer Envelope Parity` and `API Contract Parity` — deterministic symmetry across the server/client boundary at the render layer.
  - `AGENTS.md` → new cross-repo merge-blocking operating rule inserted before the `Validation Rule Affordance Parity` rule. Enumerates the banned primitives, the required replacement pattern, and the diagnostic signature.
- Applied:
  - `bazzarify-vendor/src/modules/product.management/utils/sanitizeRichHtml.ts`: replaced DOMParser-based walker with a regex-based allowlist sanitizer that runs identically on Node and browser. Added `toHtmlSource(unknown)` normalizer that handles HTML strings, Lexical `SerializedEditorState` objects (text-extraction + paragraph-wrap + HTML escape), and unknown shapes. Public `sanitizeRichHtml` and `isRichHtmlEmpty` signatures widened to `unknown` — caller shape drift cannot reintroduce the crash.
  - `bazzarify-vendor/src/modules/product.management/components/client/product/ProductInspectionView.tsx`: `RichContent` prop widened to `unknown` to reflect runtime truth (`TProduct.description` can be HTML string OR SerializedEditorState despite the declared `string | undefined` type).
- Verified: `tsc --noEmit` clean; backend status-endpoint probe cycled DRAFT → ACTIVE → DRAFT → ARCHIVED → DRAFT successfully; validation probe confirmed `status` enum rule rejects `99`, `"not-a-number"`, and empty payloads.
- Follow-up: the SSR Render Determinism rule now governs every future Next.js client component. Before merging any component that consumes external/dynamic data and renders into the DOM, audit pure helpers it calls for the banned primitives. When a browser-only API is genuinely required (canvas, clipboard preview, drag-drop visual), render a stable placeholder and upgrade via `useEffect` + state — never branch initial render.

## 2026-04-20 (Validation Rule Affordance Parity — bulk-import page surfaces `import_key` grouping rule at point of action)
- Root cause: the preflight validator enforces that rows sharing an `import_key` must keep product-level columns identical and that `import_key` groups stay contiguous, but the upload page never surfaced those rules before submission. A user hit "Rows sharing the same import_key must keep product-level fields identical" after authoring a CSV with differing `base_price` values across rows meant to be variants of one product — a rule the field labels alone could not convey. Discovery-by-failure is acceptable for typos and malformed values, but not for business rules about how rows relate to each other.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Validation Rule Affordance Parity (2026-04-20)` after `Live-Catalog Sample Parity`. Establishes: (1) every input surface whose validator enforces cross-row / cross-field / cross-entity integrity rules MUST surface those rules inline between data-entry and submit — not in a tooltip, help page, or only in the downloadable template; (2) canonical placement = prominent callout + explicit chip/token list of affected columns + companion "what differs" partition list; (3) diagnostic signature = user hits a validation error whose message names fields they DID fill and the input surface contains no visible text mentioning that rule; (4) fix is UI-only, never relax the validator; (5) "the backend returns a helpful error" is not a substitute — a rule only discoverable via the error channel burns one user's batch to teach them something the surface could have shown for free. Composes with `Navigation Information Architecture` and `User-Visible Atomicity`.
  - `AGENTS.md` → new cross-repo merge-blocking operating rule inserted before the `Live-Catalog Sample Parity` rule. Enumerates the cross-row / cross-field / cross-entity rule families, mandates callout + chip list + partition list as the minimum bar, cross-references the new invariant.
- Applied:
  - Vendor (`bazzarify-vendor/src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx`): consolidated the 4 stacked Cards (Intro+Prereqs+Workflow+Limits / Field Guide / Eligibility / Upload Package) into 2 compact Cards. Card 1 (action card) surfaces the amber `import_key` grouping callout directly above the CSV + ZIP inputs, with an explicit chip list of the 9 product-level columns that must be identical. Card 2 (reference) moves Prerequisites / Workflow / Image Rules / Field Guide / Grouping Rules into a Tabs control with `Grouping Rules` opened by default — chip-by-chip partition of product-level vs variant-level columns. Store picker and eligibility collapsed into a single-row strip. UI-only — zero API/contract changes, same `guidePayload.guide.*` consumption.
- Verified: `tsc --noEmit` clean on vendor; no ProductImport schema/type drift; no changes to any action, route handler, or backend code.
- Follow-up: the Validation Rule Affordance Parity rule now governs every future input surface whose validator enforces a rule beyond field-level typing — tax-rule editors, shipping-zone builders, order-split screens, status-transition forms, variant-matrix generators, any future multi-row or parent-child editor. Before merging any such surface, confirm the rule is stated inline between inputs and submit, and the affected fields are named explicitly (chips / tokens / list) so the user can grep their own payload.

## 2026-04-20 (Live-Catalog Sample Parity + Postel's-law validator — bulk import template and preflight rewired to live catalog)
- Root cause: user selected `category_slug: asus-laptops` in the downloaded sample CSV but kept the template's hardcoded shoe-template payload (`specifications_json: {"material":"mesh","fit":"regular"}`, `variant_attributes_json: {"Colors":"Red","Sizes":"42"}`). Preflight surfaced six errors: two "Specification X is not linked to the selected category", two "Variant attributes must include a value for …", two "Attribute X is not linked to the selected category". Investigation revealed **two independent defects** and one latent time-bomb:
  1. `ProductImportCsvDefinition::sampleRows()` and `FIELD_GUIDE` were hardcoded to `mens-running-shoes` / `{"Color":"Red","Size":"42"}` — pure fiction. The template never reflected the live taxonomy of the actor's store, so copying the template faithfully produced invalid CSVs for any category other than the fictional one. This is the user-facing symptom.
  2. `ProductImportPreflightValidator::validateRow()` and `ProductImportCatalogBuilder::renderSpecificationsCsv()` both treated `Category::COL_SPECIFICATIONS` as an array of **string keys**, but the live schema stores it as an array of **Specification UUIDs**. The validator therefore compared the user's spec key (`ram`) against a list of UUIDs (`["4195ebac-…","b10946fb-…",…]`) — that comparison could never succeed, for any user, for any well-formed CSV. This defect was latent because until the catalog endpoint landed, bulk import was gated to hand-crafted test CSVs from internal QA that happened to match nothing, masking the silent failure. The catalog builder's specifications.csv was correspondingly emitting raw UUIDs where the user expected keys.
  3. Validator compared attribute names / values with `Str::lower(trim(…))` **on the lookup side only**; the normalized-payload resolver in the normalizer fell back through `$parsedVariantAttributes[$name] ?? $parsedVariantAttributes[Str::lower($name)]`, which still missed `Colors` (capitalized plural) because the DB canonical is `colors`. Fine for DB-consistent payloads, broken for any title-cased user input even when the match logic had already accepted it.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Live-Catalog Sample Parity (2026-04-20)` section after `Persistent-Worker Reload Parity`. Establishes: (1) hardcoded taxonomy-owned keys in user-facing samples/templates/examples are a defect farm; (2) the sample generator must receive the actor's scope (store/tenant) and query the same models the paired validator queries, never a parallel constants file; (3) admin scope gating must mirror the catalog/export endpoint's (`target_store_uuid`); (4) frontend button must be disabled until the gating parameter is present; (5) `FIELD_GUIDE` / inline examples must pull from the same generator as the downloadable file; (6) diagnostic signature when a user error cites a plausible real-world value that came from the system-provided template — almost always live-catalog drift; (7) **Postel's Law at the validator boundary** — user-entered taxonomy identifiers match case-insensitively and whitespace-trimmed against a lookup map that preserves canonical casing, validator rewrites user's payload keys to canonical casing after the match. Composes with `API Contract Parity` and `Binary-Endpoint Middleware Allowlist Parity`.
  - `AGENTS.md` → new cross-repo operating rule inserted before the `BinaryFileResponse` rule. Merge-blocking, enumerates taxonomy-owned concepts, mandates the scope-pass-through + validator-normalization contract, cross-references the new invariant.
- Applied:
  - Backend (`bazzarify-docker/src/backend/Modules/ProductManagement`):
    - `ProductImportPreflightValidator`: preloads `Specification::whereIn(COL_PRIMARY_UUID, $uuids)` alongside the category attributes, each category context now carries `allowed_specification_keys` (array of real keys) and `specification_key_map` (lowercased→canonical). The specifications block in `validateRow()` matches `Str::lower(trim($specKey))` against the key map, rewrites the normalized payload with canonical casing, and surfaces `Allowed specifications: os, ram, storage, refresh-rate` in `suggestions` (previously emitted raw UUIDs). The variant-attribute block resolves unknown attribute names with a new `Allowed attribute names: colors, sizes` suggestion. The normalized-payload resolver for variants now pre-builds a lowercased+trimmed lookup from `$parsedVariantAttributes` so any casing of the user's keys resolves to the canonical attribute meta.
    - `ProductImportCatalogBuilder`: new `loadSpecificationsForCategories()` that `whereIn`s all category specification UUIDs and plucks them keyed by UUID → key; `renderSpecificationsCsv` and the `specification_count` column now emit the real keys instead of raw UUIDs; `categorySpecificationKeys` renamed to `categorySpecificationUuids` to reflect the stored shape.
    - `ProductImportCsvDefinition`: `sampleRows(?Store $store = null)` and `fieldGuide(?Store $store = null)` replace the previous `const FIELD_GUIDE` + hardcoded-sample static methods. When a store is provided, the first sellable category's real spec keys and attribute names/values are used to synthesize a valid sample row (placeholders for free-text fields like `name`, `description`, `base_price`). When no store is available (admin without `target_store_uuid`), a placeholder row with `"replace-with-category-slug-from-catalog"` / `"replace-with-spec-key"` / `"replace-with-attribute-name"` guides the user to the catalog ZIP.
    - `ProductImportController::template()` now requires `ImportActor` gating (`assertImportActor`) and delegates scope resolution to `resolveCatalogStore()` — admins must pass `target_store_uuid`, vendors auto-resolve. `guide()` calls a new `resolveSampleStore()` helper to feed the live-catalog sample generator. Template response metadata extended with `requires_target_store_uuid`.
  - Vendor (`bazzarify-vendor/src`):
    - `ProductImportGuidePayloadSchema.guide.template` + `TProductImportGuidePayload.guide.template` extended with `requires_target_store_uuid: boolean` (mirrors catalog).
    - `ProductImportUploadForm` computes `templateDisabled` / `templateHref` mirroring the catalog pattern; renders disabled button with tooltip when `requires_target_store_uuid && !selectedStoreUuid`, otherwise a real `Link` with `?target_store_uuid=…` appended.
    - Template proxy `/products/import/template/route.ts` now forwards `?target_store_uuid=` from the client URL to the upstream backend URL (via `URL.searchParams.set`), buffers the response via `arraybuffer`, and adds `Content-Length` + `Cache-Control: no-store` for parity with the catalog proxy.
  - Octane reloaded. Validator + template + field guide verified end-to-end via the real Next.js proxy with a forged vendor Sanctum session.
- Follow-up: the same Live-Catalog Sample Parity rule now governs every future `/template`, `/sample`, `/example`, `/guide` endpoint across Bazarify (tax templates, shipping templates, payment-method examples, any future CSV/JSON template). The validator's Postel's Law contract extends to every backend that accepts taxonomy-bearing user input — case-insensitive, trimmed, canonicalized; strict string equality is a UX defect, not a correctness requirement.

## 2026-04-20 (Binary-endpoint middleware allowlist parity — catalog ZIP blocked by `EnsureAcceptJson` path-allowlist drift)
- Root cause: the Bulk-Import Catalog download surfaced to the user as "unable to expand — unsupported format". End-to-end probe with a forged session JWT showed the Next.js proxy returning 118 bytes of JSON (`{"data":{"message":"","payload":null},"metaData":{"error":"JSON request required.","errorCode":400}}`) under `Content-Type: application/json`, not the expected ZIP. Isolation: direct-curl to backend also returned the same JSON envelope → proxy was innocent, backend was the layer. `php artisan route:list --path=product-imports/catalog` confirmed the route was registered and reachable. The blocker was `Modules\AuthManagement\Http\Middleware\EnsureAcceptJson::handle()`, which short-circuits every non-`application/json` request with a 400 envelope EXCEPT for paths that are explicitly allowlisted. The allowlist named only the two pre-existing binary endpoints (`product-imports/template`, `*/error-report`) and had not been updated when the catalog route landed. The request never reached the controller; the controller's `BinaryFileResponse` / `streamDownload` choice was irrelevant to the observed corruption.
- This is a defect class, not a one-off: every new binary endpoint in a backend that runs a path-allowlisted `Accept: application/json` guard will silently fail the same way. The failure is invisible from the controller and the response IS envelope-shaped, so `Edge-Layer Envelope Parity` does not fire. A dedicated invariant was warranted.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Binary-Endpoint Middleware Allowlist Parity (2026-04-20)` section inserted before `## Binary Response Discipline Under Octane`. Declares: (1) path-string allowlists on Accept-gating middleware are a defect-farming pattern; (2) the diagnostic signature (curl through proxy = 100-200 byte JSON envelope with `errorCode:400`, `route:list` shows the route is live, `ZipArchive::open` on the source artifact works); (3) three canonical fixes ranked by structural strength — tactical path-add, structural `Accept`-header matching, defensive route-group exclusion with Accept-header matching as recommended; (4) pre-merge audit that `rg`s for `wantsJson|expectsJson|acceptsJson` across the backend and requires a curl-confirmed magic-number check for every new binary endpoint. Composes with `Binary Response Discipline Under Octane` (transport layer) and `Edge-Layer Envelope Parity` (non-binary envelope bypass).
  - `AGENTS.md` → new cross-repo operating rule inserted before the `streamDownload`/BinaryFileResponse rule. Merge-blocking; names the allowlist middleware explicitly, enumerates binary MIMEs, encodes the `xxd | head -2` magic-number check as a mandatory verification step, cross-references the new invariant.
- Applied: `Modules\AuthManagement\Http\Middleware\EnsureAcceptJson::handle()` allowlist extended to include `product-imports/catalog`. Octane reloaded. End-to-end re-probe through the real Next.js proxy with a forged vendor+admin session returned `HTTP/1.1 200 OK`, `Content-Type: application/zip`, `Content-Disposition: attachment; filename=product-import-catalog-<store>.zip`, `Content-Length: 2910`, first 4 bytes `504b 0304`, `unzip -l` lists three entries (categories.csv 545B, specifications.csv 3551B, attributes.csv 18551B), `unzip -p categories.csv` returns real catalog rows. Probe Sanctum token revoked after verification.
- Follow-up: the recommended structural refactor (Accept-header-driven middleware rather than path-allowlist) is NOT applied in this session because it widens the guard surface; it is documented as the preferred fix for the next time a binary endpoint is added so the allowlist can be removed entirely.

## 2026-04-20 (Binary response discipline under Octane — `streamDownload` → `BinaryFileResponse` + buffered proxy)
- Root cause: bulk-import catalog download arrived at the browser as a ZIP that macOS Archive Utility refused to expand ("unsupported format"). Builder inspection via `php artisan tinker` showed the source file was structurally valid (`504b 0304` magic, 3 entries, matching sizes). The corruption was introduced by the transport layer. `ProductImportController::catalog()` used `response()->streamDownload(fn() => echo $chunk, ...)` with `fread` chunks; under FrankenPHP + Laravel Octane the streaming callback's output is captured through PHP's output buffer before Octane re-emits it as a single response body, and that pipeline does not preserve arbitrary non-ASCII bytes losslessly (null bytes, the 0x80–0xFF range, multi-byte sequences that are not valid UTF-8). CSV/text survived because ASCII/UTF-8 is a safe round-trip; ZIP/PDF/image bytes do not. This class of failure is the transport-layer analogue of the `API Contract Parity` and `Persistent-Worker Reload Parity` defects already in the brain: the code reads correct at the source, the bug only exists at runtime, and the symptom lies about its location (user sees "bad zip" and suspects the builder, not the Octane echo pipeline).
- Brain changes:
  - `MEMORY/invariants.md` → new `## Binary Response Discipline Under Octane (2026-04-20)` section inserted before `## Persistent-Worker Reload Parity`. Declares: (1) `streamDownload` with `echo` is text-payload-only under Octane/FrankenPHP; (2) canonical binary pattern is `response()->download($path, ...)->deleteFileAfterSend()` which routes through Symfony `BinaryFileResponse` and bypasses PHP output buffering; (3) client-side proxies must buffer binary via `arrayBuffer()` and re-emit with explicit `Content-Length`, not pass `ReadableStream` through; (4) three-step diagnostic recipe (curl direct, compare magic with `xxd | head -2`, isolate builder via tinker); (5) composes with `Persistent-Worker Reload Parity` — reload required after switching the route handler. Searchable-terms block included so future agents greping for `streamDownload zip corrupt`, `unsupported format zip`, `Octane binary echo`, `PK magic missing`, `BinaryFileResponse Octane`, etc. land on this invariant.
  - `AGENTS.md` → new cross-repo operating rule inserted before the Octane-reload rule. Merge-blocking, enumerates binary MIME types explicitly, mandates the `response()->download(...)->deleteFileAfterSend()` pattern for backend and `arrayBuffer()` + `Content-Length` for the Next.js/BFF proxy, encodes the `xxd` magic-number triage recipe for fast location of the broken layer.
- Applied: `ProductImportController::catalog()` migrated from `streamDownload` to `response()->download($zipPath, $filename, ['Content-Type' => 'application/zip'])->deleteFileAfterSend()`; the vendor Next.js proxy `src/app/(auth)/products/imports/catalog/route.ts` switched from `new NextResponse(upstream.body, ...)` to `const buffer = await upstream.arrayBuffer(); new NextResponse(buffer, { headers: { 'Content-Length': ..., ... } })`. Post-fix tinker probe confirmed ZIP bytes = `504b030414000200`, 492 bytes, 3 entries open cleanly with `ZipArchive`. The `fputcsv()` PHP 8.4 `$escape`-parameter deprecation warning that surfaced during the tinker probe was fixed in the same PR per the Deprecated API Discipline invariant (all five call sites in `ProductImportController` + `ProductImportCatalogBuilder` now pass `escape: ''`).
- Follow-up: the rule now governs every current and future binary-download endpoint in the Bazarify ecosystem (catalog ZIP, template CSV upgrade to binary, invoice PDFs, store-logo serving, receipt PDFs, QR-code images, any future report export). Agents encountering "unsupported format" / "corrupt archive" / "not a PDF" on a Bazarify download must run the 3-step diagnostic in the invariant before making any other code change.

## 2026-04-20 (Persistent-worker reload parity — Octane/FrankenPHP staleness elevated to invariant + pre-merge step)
- Root cause: vendor guide fetch surfaced `[product-import-guide-schema] ✖ Invalid input: expected object, received undefined → at data.payload.guide.catalog` immediately after the Bulk-Import Catalog CSV feature landed. Both sides of the contract were correctly aligned at the source level — `ProductImportController::guide()` emitted the `catalog` leaf and `ProductImportGuidePayloadSchema.guide.catalog` required it — but FrankenPHP + Laravel Octane workers in the `frankenphp` container had not been reloaded, so they were still executing the pre-edit bytecode of `ProductImportController` and the runtime guide response lacked `catalog`. This is the second time in the same session the user hit a worker-staleness failure ("oh i forgot octane reload of backend, now it's solved"); the brain had no rule forcing the reload, so the defect kept recurring on every backend edit that extended a payload.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Persistent-Worker Reload Parity (2026-04-20)` section after `Client/Server Identifier Format Parity`. Establishes: (1) Octane/FrankenPHP caches classes and serializer output across requests, source edits are NOT live until `php artisan octane:reload`, no auto-reload by default; (2) any payload-widening backend edit requires the reload BEFORE asserting matching client schema change works; (3) canonical docker-compose-exec command (from any cwd); (4) diagnostic signature — leaf is emitted in source, missing at runtime = staleness, not drift; (5) explicit anti-fix — never mask the staleness by making the new client field optional, that hides the reload requirement from the next agent. Composes with `API Contract Parity` (source-level rule) as the runtime-level rule that makes source-level parity observable.
  - `MEMORY/skills/api-envelope-contract/SKILL.md` → pre-merge checklist expanded from seven steps to eight with new step 8 **Persistent-worker reload** (command + diagnostic signature + anti-fix warning). New antipattern **Stale Octane/FrankenPHP workers** explicitly listed alongside contract-drift antipatterns, because the failure modes are visually indistinguishable and the fix paths diverge. Related-references and commit-time reminder updated to cite the new invariant + reload requirement. Mirrored to `/Users/apache/.cursor/skills/api-envelope-contract/SKILL.md` and `/Users/apache/.codex/skills/api-envelope-contract/SKILL.md`; diff-clean against canonical.
  - `AGENTS.md` → new cross-repo operating rule immediately after the client/server identifier parity rule. Merge-blocking, applies to every backend-touching PR in `bazzarify-docker`, names the canonical reload command, the diagnostic signature, and the anti-fix prohibition (never "fix" worker staleness by loosening the client schema).
- Applied: `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan octane:reload` to make the newly landed `catalog` leaf live. End-to-end parity restored without any schema loosening.
- Follow-up: the same rule now governs every future backend-touching PR. Agents hitting a client schema failure at a leaf that exists in the source must reload Octane first and re-reproduce before widening / loosening the client schema. Deploy/CI pipelines should eventually codify the reload as a post-deploy step for Octane workers.

## 2026-04-20 (Bulk-import catalog CSV bundle)
- Feature: end users manually typing `category_slug`, `specification_key`, attribute names, and attribute values into the import CSV kept tripping preflight validator's strict case-sensitive match (`Color` ≠ `color`, `Red` ≠ `red`). Adding fuzzy-matching to the validator would hide typos instead of preventing them, so the chosen fix surfaces the exact strings from the database as a downloadable catalog.
- Scope: new `GET .../product-imports/catalog` endpoint returns a ZIP with three flat CSVs — `categories.csv` (slug, label, attribute_count, specification_count), `specifications.csv` (category_slug, category_label, specification_key), `attributes.csv` (category_slug, category_label, attribute_name, allowed_values pipe-delimited). Vendors auto-scope to their owning store; admins must pass `?target_store_uuid=...` (missing uuid throws `ValidationException` so `bootstrap/app.php` wraps the envelope — per the Edge-Layer Envelope Parity invariant). Reuses the `Store::sellableCategories` scope + the same attribute eager-load `ProductImportPreflightValidator` already uses so the catalog cannot drift from what the validator accepts.
- Contract files: `bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportCatalogBuilder.php` (new), `bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/ProductImport/ProductImportController.php::catalog()` (new) + extended `guide()` with `catalog: { api_path, requires_target_store_uuid }`, `bazzarify-docker/src/backend/Modules/ProductManagement/routes/api.php` (new route), `bazzarify-vendor/src/modules/product.management/schemas/ProductImportSchema.ts::ProductImportGuidePayloadSchema` (new `catalog` object per API Contract Parity), `bazzarify-vendor/src/modules/product.management/config/routes/product.ts` (new `importCatalog`), `bazzarify-vendor/src/app/(auth)/products/imports/catalog/route.ts` (new Next.js proxy mirroring the error-report handler), `bazzarify-vendor/src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx` ("Download Catalog" button gated on `target_store_uuid` for admins).
- Brain policy: no new invariant or skill. This feature is a straight reuse of the streamed-download proxy pattern (template + error-report), the `Edge-Layer Envelope Parity` invariant (admin missing `target_store_uuid` → `ValidationException` not bare `JsonResponse`), and the `API Contract Parity` invariant (new guide leaf cited to its PHP construction site in the Zod schema).

## 2026-04-20 (Schema/serializer payload parity — envelope contract widened to payload leaves)
- Root cause: vendor bulk-import validate-rows action surfaced `Product import validation schema validation failed. [product-import-validate-schema] ✖ Invalid input: expected record, received array → at data.payload.rows[0].suggestions ✖ Invalid input: expected record, received array → at data.payload.rows[1].suggestions`. Third schema-drift failure in the same feature after (a) `metaData.error` happy-path narrowing and (b) middleware envelope bypass. The common cause across all three: schemas were authored from intent, not from the backend serializer. For `rows[].suggestions`, the backend at `bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php:479` emits `array_values(array_unique($suggestions))` where every push is a string (`$suggestions[] = 'Choose a sellable category...'`). The wire shape is JSON `string[]` (or `[]` when empty). The client schema at `bazzarify-vendor/src/modules/product.management/schemas/ProductImportSchema.ts:114` declared `z.record(z.string(), z.unknown())` because `suggestions` "felt like" a keyed dict. Two sibling latent drifts in the same schema: `rows[].errors` (Record<string, string[]> for INVALID rows, `[]` for READY rows — PHP `array` dual-shape collapse) and `ProcessPayload.result.status` (`$import->status?->value` is nullable, schema had `z.string()` non-nullable).
- Brain changes:
  - `MEMORY/invariants.md` → renamed `## API Envelope Schema Contract (2026-04-20)` to `## API Contract Parity — envelope + payload (2026-04-20)` and expanded from envelope-only to a two-layer contract. New binding clauses: (1) payload-leaf parity is mandatory — every leaf in `data.payload` maps 1:1 to a Zod field derived from the PHP construction site, not from intent, field names, PHP type hints, or Eloquent cast metadata; (2) PHP `array` is a dual-shape type — `[]` when empty, `{}` when keyed, and any field that can flip between the two must accept both branches via `z.union([z.array(...), z.record(...)])` or be normalized server-side. Canonical PHP → Zod mapping table added inline for push/keyed-assign/keyed-push/nullsafe-enum/conditional-relation/date accessor patterns. Schema-field annotation requirement added: every widened field must carry a one-line comment citing the backend source (file + method) so the next agent cannot re-tighten blindly.
  - `MEMORY/skills/api-envelope-contract/SKILL.md` → title and intent reframed from "API Envelope Contract" to "API Contract Parity — Envelope + Payload". New `### data.payload leaves (per-endpoint)` section with the full PHP → Zod mapping table and a "dual-shape" note. Pre-merge checklist extended from six steps to seven with the new step 7 **Payload leaf-field audit** (open the controller's serializer, trace every field to its PHP construction site, map via the table, annotate the Zod field with a source citation). Three new antipatterns: **Intent-derived payload schema** (declaring `z.record` because the field name feels like a dict), **PHP empty-branch blindness** (forgetting that an empty PHP array serializes as `[]` not `{}`), **Cast-declaration bias** (trusting `$casts => 'array'` as the wire shape when the serializer round-trip collapses through `json_encode`/`json_decode`). Commit-time reminder updated to require the real-response sample + DTO cross-check + per-leaf walk of the serializer. Mirrored to `/Users/apache/.cursor/skills/api-envelope-contract/SKILL.md` and `/Users/apache/.codex/skills/api-envelope-contract/SKILL.md`; diff-clean against canonical.
  - `AGENTS.md` → the existing API envelope rule rewritten as a single two-layer rule: schemas must match the backend shape at BOTH the envelope layer AND every leaf inside `data.payload`, with the PHP → Zod mapping table cited inline and `MEMORY/skills/api-envelope-contract/SKILL.md` as the binding pre-merge checklist. Merge-blocking, cross-repo, enforced proactively whenever a schema-validation failure surfaces at any path (envelope or payload leaf).
- Sibling fix (`bazzarify-vendor`):
  - `src/modules/product.management/schemas/ProductImportSchema.ts` — three field fixes plus one expansion. (1) `ProductImportRowSchema.suggestions`: `z.record(z.string(), z.unknown()).nullable()` → `z.array(z.string()).nullable()` with source-citation comment (`// Backend (ProductImportPreflightValidator) emits array_values(array_unique(...)) of plain strings...`). (2) `ProductImportRowSchema.errors`: `z.record(z.string(), z.unknown()).nullable()` → `z.union([z.array(z.string()), z.record(z.string(), z.array(z.string()))]).nullable()` (dual-shape: Record<string, string[]> for INVALID rows, `[]` for READY rows) with source-citation comment. (3) `ProductImportProcessPayloadSchema.result.status`: `z.string()` → `z.string().nullable()` with source-citation comment citing `ProductImportProcessor::buildReplayResult`. (4) `ProductImportTableFilterSchema` typed-object branch extended with `fromKey`, `toKey`, `maxMonths` optional fields so `ServerDataTableMeta::dateRange` entries are structurally typed instead of surviving only via `.passthrough()`.
  - Serializer audit of every other schema in the file vs its backend serializer (`serializeImport`, `serializeRow`, `serializeTargetStoreOption`, `resolveImportEligibility`, `importsTableMeta`, `guide()`, `buildReplayResult`): no further drift. `ProductImportRecordSchema`, `ProductImportTargetStoreSchema`, `ProductImportEligibilitySchema`, `ProductImportGuidePayloadSchema`, `ProductImportTableMetaSchema`, `ProductImportActivePayloadSchema`, `ProductImportListPayloadSchema` all match.
  - `src/modules/product.management/index.d.ts` — aligned hand-authored `TProductImportRow.errors` / `.suggestions` and `TProductImportProcessPayload.result.status` with the widened schema. Duplicate-source-of-truth risk flagged for a follow-up: these `.d.ts` aliases should be replaced with `z.infer<typeof Schema>` so the schema is the single source of truth and this class of drift becomes unrepresentable. UI consumers (`ProductImportDetailScreen.flattenMessages`) already handle both `string[]` and `Record<string, string[]>` defensively, so no UI change was required.
  - `npx tsc --noEmit` clean.
- Follow-up: the same PHP → Zod mapping table now governs every future Zod schema authored against a Bazarify backend serializer. Agents hitting a schema-validation failure at any payload leaf must run the seven-step checklist in `api-envelope-contract` — in particular step 7 (Payload leaf-field audit) — before widening. No backend change was needed for this error; the serializer was correct and the client schemas had drifted.

## 2026-04-20 (Edge-layer envelope parity + client/server identifier format parity)
- Root cause: vendor bulk-import POST surfaced `Product import upload schema validation failed. [product-import-upload-schema] ✖ Invalid input: expected object, received undefined → at data ✖ Invalid input: expected object, received undefined → at metaData`. Two defects compounded. (a) Client: `bazzarify-vendor/src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx` used `crypto.randomUUID()` with a fallback of `${Date.now()}-${Math.random().toString(16).slice(2)}` when the browser did not expose `crypto.randomUUID` (e.g. on non-secure HTTP contexts such as LAN IP dev). The fallback string is not a UUID, so the `Idempotency-Key` header failed server-side UUID regex validation. (b) Backend: `bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Middleware/IdempotencyKey.php::handle()` responded to invalid keys with a bare `return new JsonResponse(['message' => 'Invalid Idempotency-Key header. Must be a UUID.'], 400)`. That `JsonResponse` bypassed `bazzarify-docker/src/backend/bootstrap/app.php`'s exception-handler envelope wrapper, so the client received a payload with neither `data` nor `metaData` — exactly the Zod shape the schema failure reported.
- Brain changes:
  - `MEMORY/invariants.md` → two new sections. `## Edge-Layer Envelope Parity (2026-04-20)`: every middleware / guard / rate-limiter response in any Bazarify sibling backend (currently `bazzarify-docker`, plus any future sibling) must conform to the shared `ResponseDTO` envelope or throw a typed exception so the global handler wraps it; returning a bare `{ message }` JSON from middleware is forbidden; the diagnostic signature `Invalid input: expected object, received undefined at data AND at metaData simultaneously` points at an edge-layer bypass, not a controller bug. `## Client/Server Identifier Format Parity (2026-04-20)`: client-generated identifiers (idempotency keys, correlation IDs, pre-allocated UUIDs) must match the server's accepted format in every runtime context the client can execute in, with `crypto.randomUUID` secure-context unavailability called out explicitly; the `${Date.now()}-${Math.random()...}` fallback is forbidden; `uuid` package `v4()` is the canonical pure-JS v4 generator; omitting the header is preferable to sending a malformed value when graceful degradation is acceptable.
  - `MEMORY/skills/api-envelope-contract/SKILL.md` → pre-merge checklist expanded from five steps to six: new step 3 **Middleware / edge-layer bypass audit** (list every middleware on the route, open each `handle`, flag any direct `JsonResponse` that is not built from `ResponseDTO`). Two new antipatterns: **Edge-layer envelope bypass** and **Client/server identifier format drift** with concrete examples. Related-brain-references expanded to cite the two new invariants. Mirrored to `/Users/apache/.cursor/skills/api-envelope-contract/SKILL.md` and `/Users/apache/.codex/skills/api-envelope-contract/SKILL.md`; diff-clean against canonical.
  - `AGENTS.md` → two new operating rules. (1) Every HTTP response from middleware / guards / filters / rate limiters must conform to the shared envelope or throw so `bootstrap/app.php` wraps it; the diagnostic signature and the middleware audit step of `api-envelope-contract` are called out inline. (2) Client-generated identifiers for server validation must produce values matching the server's format in every runtime context; `crypto.randomUUID` secure-context unavailability is called out; `uuid` `v4()` is the canonical pure-JS generator; hand-rolled `${Date.now()}-${Math.random()...}` fallbacks are forbidden.
- Sibling fix (`bazzarify-vendor`):
  - `src/modules/product.management/components/client/product-import/ProductImportUploadForm.tsx` — imported `import { v4 as uuidv4 } from "uuid"` (package already in `package.json` at `^13.0.0`); replaced both `crypto.randomUUID`-with-Math-random-fallback sites (initial `useRef` value + `rotateIdempotencyKey`) with `uuidv4()`. Generator now produces a valid v4 UUID in every runtime context (secure/non-secure, Node/browser, HTTPS/HTTP).
  - `./node_modules/.bin/tsc --noEmit` clean.
- Sibling fix (`bazzarify-docker`):
  - `src/backend/Modules/ProductManagement/app/Http/Middleware/IdempotencyKey.php` — added `use Illuminate\Validation\ValidationException;`; added `@throws \Illuminate\Validation\ValidationException` PHPDoc line to `handle()`; the `if (!is_string($key) || !preg_match(...))` branch now `throw ValidationException::withMessages([Dictionary::IDEMPOTENCY_HEADER => [...]])` instead of `return new JsonResponse(...)`. `bootstrap/app.php`'s render hook now wraps the response in the shared envelope (`ResponseDTO` with `metaData.error = {"Idempotency-Key": ["Invalid Idempotency-Key header. Must be a UUID."]}`, HTTP 422), so any future client that hits this edge case receives an envelope-conformant error and `getValidationFeedback` renders the field-keyed message inline.
- Follow-up: any new middleware added to a Bazarify backend must run the `api-envelope-contract` pre-merge checklist step 3 before merge — the bypass shape is invisible in controller tests and only surfaces when the middleware short-circuits under specific header values.

## 2026-04-20 (API envelope schema contract + diagnostic log serialization + api-envelope-contract skill)
- Root cause: `[product-import-active-schema]` failed at runtime with `"✖ Invalid input → at metaData.error"`. The client-side `MetaDataSchema` in `bazzarify-vendor/src/modules/core/domain/schemas/MetaDataSchema.ts` declared `error: z.union([z.string(), z.record(z.string(), z.string())])` — a happy-path-only union. The backend `MetaDataDTO` at `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` declares `string|array|null`, and the global exception handler at `bazzarify-docker/src/backend/bootstrap/app.php` emits at least five runtime branches the schema did not accept: Laravel `ValidationException` → `Record<string, string[]>` (values are arrays, not strings); business-rule envelopes (e.g. `assertNoActiveImportForStore`) → `Record<string, unknown>` with mixed-value records (`{ store_uuid: string[], active_import: { uuid, status } }`); plus the `null` default branch. Concurrently, `logImportSchemaFailure` was passing a plain object `{ message, stack, payload }` as the second argument to `console.error`, which the Next.js server error overlay collapsed to `{}` via its non-introspectable-object serializer, suppressing the diagnostic signal; further compounded by duplicate logging (inline `console.error` at the `!parsed.success` branch AND outer-catch log), producing a "populated log + `{}` log" pattern that masked which record was authoritative.
- Brain changes:
  - `MEMORY/invariants.md` → new `## API Envelope Schema Contract (2026-04-20)` section binding every Bazarify TypeScript sibling that consumes the shared `{ data: { message, payload }, metaData: { error, errorCode, executionTime } }` envelope; documents the authoritative runtime shape sourced from `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` and the global exception handler; forbids happy-path-only schemas; requires real-response sampling before widening; forbids duplicate logging of the same schema-validation event. New `## Diagnostic Log Serialization (2026-04-20)` section binds every client surface whose output flows through the Next.js error overlay or RSC serialization boundary: plain-object `console.error` args are forbidden, payloads must be stringified at the call site, and `{}` log output is as severe as a deprecated logger call.
  - New skill `MEMORY/skills/api-envelope-contract/SKILL.md` with: enumerated authoritative runtime shape per envelope field (table mapping `ValidationException` / auth errors / query errors / business rules / DTO default to their concrete shapes), minimum-correct Zod union (`z.union([z.string(), z.record(z.string(), z.unknown())]).nullable()`), five-step pre-merge checklist (DTO cross-check, exception-handler cross-check, real-response sample, downstream consumer audit, log/throw discipline), known canonical mapping, antipatterns. Mirrored to `/Users/apache/.cursor/skills/api-envelope-contract/SKILL.md` and `/Users/apache/.codex/skills/api-envelope-contract/SKILL.md`; diff-clean against canonical.
  - `MEMORY/agent-skills-registry.md` → `api-envelope-contract` registered with canonical + mirror paths and derivation note tying it to the concrete `[product-import-active-schema]` bug.
  - `AGENTS.md` → two new Operating Rules added above the existing residue rule: (1) envelope Zod schemas must reflect the widest runtime shape the backend emits — happy-path-only schemas are a correctness defect; (2) diagnostic `console.error` calls must stringify their payload at the call site and must not duplicate-log the same schema-validation event.
- Sibling fix (`bazzarify-vendor`):
  - `src/modules/core/domain/schemas/MetaDataSchema.ts` — `error` union widened from `z.union([z.string(), z.record(z.string(), z.string())])` to `z.union([z.string(), z.record(z.string(), z.unknown())]).nullable()`. Now accepts every runtime branch the backend emits.
  - `src/modules/product.management/actions/import.ts` — new `safeStringify` helper and `throwSchemaFailure` named-function declaration (named-function is required so TypeScript's `never`-return flow-narrowing re-narrows `parsed.success` on fall-through; an arrow-const with `: never` did not narrow). All 9 `console.error(...) + throw new Error(...)` pairs replaced with `throwSchemaFailure(marker, parsed.error, label)` which embeds `z.prettifyError(parsed.error)` into the thrown `Error.message` so the single outer `catch` log carries the full detail. `logImportSchemaFailure` now emits a single stringified template literal — marker, message, stringified payload, stack — rather than a plain object, so the Next.js error overlay shows everything instead of `{}`.
  - `./node_modules/.bin/tsc --noEmit` clean.
- Follow-up: the real schema-validation failure that the `{}` log previously masked now surfaces in the overlay with the prettified path (e.g. `at metaData.error`) and the full stack, making the next backend-contract drift diagnosable in a single log line instead of two.

## 2026-04-20 (Deprecation global-scope hardening + session residue cleanup + residue-cleanup skill)
- Root cause: the bulk-import + navigation-IA session in `bazzarify-vendor` closed with three concrete residues despite the intent to close clean — unused `ProductImportActiveImportErrorSchema` (schema declared but no call site imported it; the 409 branch in `actionCreateProductImport` hand-rolled `in`-operator guards instead), unused `TMenuItem` alias in `src/modules/core/data.ts` (a backward-compat shim whose every external call site already migrated to `TMenuLink`), and an unpaired `REPORTS/TASK-product-csv-bulk-import-chunk7-verification.md` (no matching implementation report; content is runtime observation only). Separately, the existing Deprecated API Discipline invariant was persisted with softer framing than the Navigation IA invariant, creating ambiguity that a future agent could read it as vendor-scoped.
- Brain changes:
  - `MEMORY/invariants.md` → Deprecated API Discipline opener rewritten to explicitly enumerate every sibling repo (`bazzarify-vendor`, `bazzarify-docker`, `bazzarify-consumer`, `bazzarify-app`, and any future sibling) with a new per-sibling diagnostic-class bullet list (TS6387 for TS siblings, PHPStan/`E_USER_DEPRECATED` for the Laravel backend, Expo SDK + Kotlin/Swift `@Deprecated` for mobile). New `## Session Residue Discipline (2026-04-20)` section added with the same enumeration and searchable terms (`residue`, `orphan`, `dead code`, `unconsumed schema`, `backward-compat alias`, `unpaired report`, `session close`).
  - New skill `MEMORY/skills/residue-cleanup/SKILL.md` with: core rule (task closes clean or it doesn't close), six-step pre-merge checklist (new-symbol consumer scan via `git diff | xargs rg`, `tsc --noUnusedLocals/--noUnusedParameters` diff-scoped, report-pairing audit, backward-compat alias audit, session-authored TODO/FIXME audit, placeholder/stub scan), per-stack recipes (TypeScript, PHP/Laravel, Next.js, React Native/Expo, future-sibling), common antipatterns, and related brain-refs. Mirrored to `/Users/apache/.cursor/skills/residue-cleanup/SKILL.md` and `/Users/apache/.codex/skills/residue-cleanup/SKILL.md`; diff-clean against canonical.
  - `MEMORY/skills/deprecation-migration/SKILL.md` frontmatter `description` tightened to explicitly enumerate the five sibling repos; new top-of-body "Scope" section mirrors the invariant enumeration; mirrors re-synced to Cursor and Codex (diff-clean).
  - `MEMORY/agent-skills-registry.md` → `residue-cleanup` registered with the same frontmatter fields used for `deprecation-migration`.
  - `AGENTS.md` → deprecation rule hardened to explicitly enumerate every sibling repo AND any future sibling; new operating rule added immediately above it requiring the residue checklist before task close in any sibling, with symmetric merge-blocking enforcement weight.
- Sibling fix (`bazzarify-vendor`):
  - `src/modules/product.management/actions/import.ts` — imported `ProductImportActiveImportErrorSchema`; replaced the hand-rolled `in`-operator guard block in the 409 branch with a focused `safeParse` on `error.response.data?.metaData?.error?.active_import`. Happy-path behavior unchanged; the 409 handler is now shape-validated by the previously-orphaned schema, turning it into the single source of truth for the concurrency-error contract.
  - `src/modules/core/components/client/SidebarMenuButton.tsx` — the 3 `TMenuItem` occurrences (import + 2 prop types) replaced with `TMenuLink`.
  - `src/modules/core/data.ts` — `export type TMenuItem = TMenuLink;` deleted; `rg "TMenuItem" src/` returns zero.
  - `src/modules/product.management/index.d.ts` — standalone `TProductImportActiveImportError` type deleted (Zod inference on the schema is the type source of truth; parallel manual type was new residue the moment the schema was consumed).
  - `REPORTS/TASK-product-csv-bulk-import-chunk7-verification.md` → renamed via `git mv` to `TASK-product-csv-bulk-import-chunk7-runtime-probe.md` (honest naming matching the content; no retro-implementation stub).
  - `./node_modules/.bin/tsc --noEmit` clean; `tsc --noUnusedLocals --noUnusedParameters` returns only the 4 pre-existing hits in `orderIndexColumns.tsx` (×2), `utils.session.ts`, and `jsonResponse.utils.ts` — none session-introduced.
- Follow-up: future agents entering any sibling repo see both invariants with the same enumeration and the same enforcement weight; the residue-cleanup skill is the authoritative pre-close checklist they must run before closing any task.

## 2026-04-20 (Deprecation discipline invariant + deprecation-migration skill)
- Root cause: agents repeatedly authored deprecated Zod v4 `parsed.error.flatten()` calls in `bazzarify-vendor/src/modules/product.management/actions/import.ts` (8 call sites) despite the existing generic rule in `AGENTS.md`. At runtime `.flatten()` produced log output that serialized as `{}`, burying the real schema-validation failures (`[product-import-active-schema] {}` and the corresponding outer-catch `[product-import-active] {}`). The deprecated logger call was actively suppressing the diagnostic signal it existed to produce.
- Brain changes:
  - `MEMORY/invariants.md` → new `## Deprecated API Discipline (2026-04-20)` section formalizing zero-tolerance as a cross-stack invariant with searchable terms (`deprecation`, `TS6387`, `zod flatten`, `prettifyError`, `flattenError`, `treeifyError`, `@deprecated`, `E_USER_DEPRECATED`).
  - New skill `MEMORY/skills/deprecation-migration/SKILL.md` with: zero-tolerance core rule, five-step pre-merge checklist, quick-detection recipes (TypeScript `TS6387` grep, git-diff-scoped Zod grep, PHP deprecation grep, `composer outdated`), and per-stack migration maps for Zod v4, Laravel/PHP, Next.js 15+, Expo. The map is agent-extensible: encountering an unmapped deprecation requires migrating it AND adding a row so the lookup cannot recur.
  - `MEMORY/agent-skills-registry.md` → registered `deprecation-migration` with canonical path and Cursor/Codex mirror paths. Mirrored the skill to both tool directories.
  - `AGENTS.md` → existing "Never introduce or preserve deprecated APIs…" operating rule hardened: now explicitly merge-blocking, references the new skill, names TS6387 / ESLint `deprecation/deprecation` / PHPStan / `E_USER_DEPRECATED` / `@deprecated` as the concrete diagnostic classes, and includes the canonical Zod v4 mapping (`flatten()` → `z.flattenError()` or `z.prettifyError()`; `format()` → `z.treeifyError()`).
- Sibling fix (`bazzarify-vendor`):
  - `src/modules/product.management/actions/import.ts` — all 8 `parsed.error.flatten()` calls replaced with `z.prettifyError(parsed.error)` which emits a path-grouped human-readable string; `logImportSchemaFailure` now serializes `error.message` + `error.stack` + `payload` so outer-catch logs are no longer blank `{}`. `tsc --noEmit` clean, `rg TS6387` yields zero matches.
- Follow-up: the real schema-validation failure masked by the `{}` log will now surface on the next render of the active-import probe; when it does, the readable `prettifyError` output will pinpoint the field the backend envelope is violating and the fix will be localized to the schema or the backend DTO.

## 2026-04-20 (Navigation IA + shadcn-ui skill + RSC function-prop rule)
- Navigation IA persisted to brain:
  - `MEMORY/invariants.md` → new `## Navigation Information Architecture (2026-04-20)` section with 8 rules and searchable terms
  - `AGENTS.md` → new operating rule making the nav IA check universal across sibling repos
  - `MEMORY/skills/nextjs-best-practices/SKILL.md` → new `### Navigation Information Architecture` subsection with five pre-merge checks and antipatterns
- Server/Client boundary checklist strengthened for the `icon: IconType` / `ComponentType` case (React's "Functions cannot be passed directly to Client Components" error on config objects that embed component references). Fix is render-in-server, pass-as-ReactNode.
- New skill `shadcn-ui` registered:
  - canonical: `MEMORY/skills/shadcn-ui/SKILL.md`
  - mirrored to Cursor and Codex
  - `agent-skills-registry.md` updated
  - new operating rule in `AGENTS.md` making shadcn CLI the source of truth for anything under `@/components/ui/*`
- Sibling worked example (`bazzarify-vendor`):
  - new `SidebarMenuGroup` client component + `Collapsible` primitive under `@/components/ui/`
  - nav model migrated from flat `TMenuItem` to discriminated `TMenuEntry`
  - vendor + admin sidebars rewritten: Products becomes a group `[All products, Imports]`, admin gets Settings group, `Order` → `Orders`, placeholder `Vendor Products` entry removed
  - boundary bug fixed: AppSidebar now pre-renders icons into ReactNodes before passing to `SidebarMenuGroupComponent`
- Reports:
  - `REPORTS/TASK-navigation-information-architecture-implementation.md`
  - `REPORTS/TASK-navigation-information-architecture-verification.md`
- Repair round 2 (same day): shadcn CLI canonicity verified (hand-authored collapsible matches CLI output byte-for-byte); collapse-toggle fixed (decoupled `open` state from `groupActive`, one-way auto-expand via effect); active-highlight refactored to industry-standard single-most-specific-match via new `modules/core/lib/nav-active.ts`; parent group buttons no longer double-highlight with active child; Radix Collapsible keyframes registered in `globals.css` for smooth expand/collapse animation.
- Repair round 3 (same day): active-state contrast defect fixed. Parent group label was going invisible when a group became active because `--sidebar-accent-foreground` and `--sidebar` both resolved to the brand orange. Introduced a third semantic tier (`--sidebar-selected` / `--sidebar-selected-foreground`) in `bazzarify-vendor/src/app/globals.css` sourced from `bazzarify-app/constants/Colors.ts` Slate-900 (`#0F172A`); dark-mode inverts selected to brand orange. Re-pointed `--sidebar-accent*` to the selected tier (Option A — shadcn's built-in data-[active=true] rules flow through without per-site overrides). Dropped the broken `data-[group-active=true]:text-sidebar-accent-foreground` rule. Hover states use `bg-sidebar-selected/15` so hover never looks committed. Vendor/admin `--sidebar` chrome overrides untouched. Brain: `MEMORY/invariants.md` Navigation IA section gained active-state-contrast bullet; `MEMORY/skills/nextjs-best-practices/SKILL.md` gained three new antipatterns (`Contrast collapse on active state`, `Double-highlight`, `Over-matching paths`) and a four-point "Pre-merge active-state contrast check" preferring token re-pointing over per-site `data-[active]:` overrides.

## 2026-04-14 (Sparrow DDD + condition-ordering rule)
- Fixed Sparrow SMS response handling and DDD-aligned the SMS verification layer:
  - `startVerification` now inspects HTTP status and `response_code` body field; Sparrow business errors logged internally only, callers receive generic `error:true`
  - `DynamicConfigManager` constructor-injected into `SparrowSmsVerificationService`; `app()` service locator removed
  - `normalizePhone()` extracted and deduplicated across `startVerification` and `checkVerification`
  - Boolean condition reordered cheapest-first in Sparrow service
  - Dead Twilio imports/properties removed from Sparrow and Placeholder services
  - `VendorRegistrationController`: phone normalization removed from controller, OTP check delegated to `PasswordResetService::isVerificationApproved`, all `$request->get()` replaced, `bcrypt()` removed
  - `AuthManagementServiceProvider` binding updated to inject `DynamicConfigManager`
  - New feature test for SMS provider failure path
- Brain updated:
  - `GOVERNANCE.md` and `AGENTS.md`: condition-ordering rule persisted (cheapest-to-most-expensive in boolean short-circuit expressions)
- Task report: `REPORTS/TASK-sparrow-ddd-response-fix.md`

## 2026-04-14
- Password reset follow-up: deprecated code cleanup + OTP page UX:
  - replaced all `$request->get()` calls with `$request->input()` in `ResetPasswordController` (deprecated Symfony ParameterBag method)
  - cleaned up `xdebug.ini`: removed conflicting `discover_client_host`, set `mode=debug` and `start_with_request=yes`; rebuilt dev container for PhpStorm step-debugging readiness
  - OTP verification page (Gap 3 UX): masked phone display (`••••XXXX`), "Check your phone" headline, expectation-setting subtitle, clearer "Go back and verify your details" back-link
  - removed deprecated `AppRouterInstance` private Next.js import from vendor reset password hooks; `useRouter()` now owned internally by each hook
- Files changed:
  - `bazzarify-docker/src/backend/.../ResetPasswordController.php`
  - `bazzarify-docker/src/backend/conf.d/xdebug.ini`
  - `bazzarify-vendor/src/modules/guest/components/client/PasswordVerificationForm.tsx`
  - `bazzarify-vendor/src/modules/guest/components/client/ResetPasswordVerification.tsx`
  - `bazzarify-vendor/src/modules/guest/components/client/ResetPasswordForm.tsx`
  - `bazzarify-vendor/src/modules/guest/hooks/usePasswordResetFlow.tsx`

## 2026-04-04
- Added a brain-wide deprecated-code avoidance rule:
  - agents must not introduce or preserve deprecated APIs, libraries, framework features, or code paths when a supported replacement exists
  - deprecation warnings are treated as migration work to complete, not optional cleanup
- Memory alignment:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-deprecated-code-avoidance-rule.md`

## 2026-04-04
- Completed a safer vendor password recovery slice across backend, vendor, and workspace governance:
  - backend forgot-password now resolves by strict stored `email + phone` match and no longer mutates `users.phone` during recovery
  - vendor forgot-password now has a real request step and OTP verification step with reset-specific transport/hook ownership
  - admin self-service recovery remains blocked; this slice formalized the manual admin-recovery stance instead of adding a weaker reset path
- Memory alignment:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-safer-vendor-password-recovery-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-safer-vendor-password-recovery-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-safer-vendor-password-recovery-cleanup.md`

## 2026-04-12
- Added an Eloquent projection guardrail to the workspace brain:
  - appended/accessor attributes must not be selected as if they were physical SQL columns
  - anchored with `Variant::ATTR_AVAILABLE_TO_SELL`, which is serialized after hydration but is not a `variants.available_to_sell` column
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-cleanup.md`

## 2026-04-10
- Paused the current Spring backend ProductManagement implementation thread and recorded the next-step backlog in `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`.
- Backlog emphasis:
  - initialize git in `/Users/apache/techbizz/bazarify-backend`
  - clean up application-port to persistence-entity leakage
  - add local Postgres-backed runtime config
  - begin the first ProductManagement read-side implementation slice

## 2026-04-09
- Added a global Module-First Hierarchical Packaging rule to the brain:
  - organize code first by module/feature ownership, then by layer, then by responsibility cluster
  - avoid flat technical dumping grounds such as broad `services`, `utils`, or single-bucket `persistence` folders
  - future agents should preserve or improve hierarchy when editing any repo in the Bazarify ecosystem

## 2026-04-09
- Added a global domain-error transport-boundary rule to the brain:
  - business failure semantics must originate in domain/application-owned error types
  - framework/controller/transport layers may only translate those into HTTP/envelope/UI-safe responses
  - domain error models must stay independent of framework exception classes and transport response objects
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-domain-error-transport-boundary-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-domain-error-transport-boundary-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-domain-error-transport-boundary-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-domain-error-transport-boundary-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-domain-error-transport-boundary-cleanup.md`

- Added Phase 0 Spring migration design details to the brain:
  - defined the preferred internal identity contract as a short-lived signed JWT carried in a trusted internal header
  - anchored the first Spring-owned endpoint set to vendor/admin ProductManagement read flows
  - explicitly deferred product writes, imports, image mutation, and auth-platform rewrite from the first slice
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-cleanup.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-followup-backlog-note.md`

## 2026-04-09
- Added a Spring Boot admin/vendor migration baseline to the brain:
  - persisted a separate distilled migration note for modular Spring migration
  - locked the transition direction around explicit internal identity contracts instead of shared Laravel Redis sessions
  - set the preferred first slices to authenticated admin/vendor modules, with product-management reads as the leading candidate
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-admin-vendor-migration-baseline-cleanup.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/distilled/spring-boot-admin-vendor-migration.md`

## 2026-04-09
- Added a mandatory backend Pint discipline rule to the workspace brain:
  - repo-tracked code changes in the main backend must run containerized Pint inside `frankenphp` before closeout
  - the existing canonical command remains `vendor/bin/pint --dirty --format agent`
  - docs-only backend slices do not require the formatter step
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-pint-discipline-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-pint-discipline-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-pint-discipline-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-pint-discipline-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-pint-discipline-cleanup.md`

## 2026-04-09
- Added a backend-owned toggle explanation rule to the workspace brain:
  - non-obvious UI controls should include concise helper copy when they front backend-owned semantics or backend-derived outcomes
  - anchored the rule with the vendor product variant availability toggle:
    - vendor controls `available`
    - backend computes `available_to_sell`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-owned-toggle-explanation-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-owned-toggle-explanation-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-owned-toggle-explanation-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-owned-toggle-explanation-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-backend-owned-toggle-explanation-cleanup.md`

## 2026-04-09
- Added a memory-efficient selection-surface rule to the workspace brain after the vendor store-onboarding selector redesign:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/architecture-direction.md`
- Outcome:
  - large option-universe selectors should keep selected-state separate from discovery-state
  - search-first or paginated discovery is preferred over eager-loading full selectable datasets into initial render on constrained/authenticated surfaces
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-memory-efficient-selection-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-memory-efficient-selection-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-memory-efficient-selection-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-memory-efficient-selection-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-memory-efficient-selection-cleanup.md`

## 2026-04-06
- Added a backend container command convention to the brain:
  - backend command execution now explicitly means the real core backend `frankenphp` service under `bazzarify-docker`, not the `bazzarify-consumer` proxy repo
  - future agents should prefer `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ...` for backend commands
  - when `BAZZARIFY_DEV_PATH` is unavailable in the shell, agents should fall back to `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-backend-container-command-convention.md`
- Replaced the Expo app auth patch stack with a session-authority redesign:
  - introduced a single mobile auth session controller with explicit phases for bootstrap, login, logout, authenticated, and reauth-required transitions
  - refactored `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts` into storage-only helpers and moved runtime auth mutation into the session controller
  - replaced duplicated auth/private route-prefix ownership with one shared route-policy source and narrowed root auth navigation back to the resolver
  - moved login/register success side effects out of auth action handlers and into session-driven effects, while shifting cart/address hydration behind authenticated session entry and resume refresh
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md` to record the new governed mobile auth pattern
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redesign-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redesign-verification.md`
- Added the upstream Expo skill package to the brain-owned skill system:
  - added canonical packages under `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/` for:
    - `building-native-ui`
    - `expo-api-routes`
    - `expo-cicd-workflows`
    - `expo-deployment`
    - `expo-dev-client`
    - `expo-module`
    - `expo-tailwind-setup`
    - `expo-ui-jetpack-compose`
    - `expo-ui-swift-ui`
    - `native-data-fetching`
    - `upgrading-expo`
    - `use-dom`
  - retained upstream supporting `references/` and `scripts/` directories where present
  - normalized a small set of imported frontmatter fields so the Expo skills validate in the local brain/Cursor/Codex skill system
  - added Cursor mirror packages under `/Users/apache/.cursor/skills/`
  - added Codex mirror packages under `/Users/apache/.codex/skills/`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md` with Expo package provenance, scope, and mirror status
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/skill-deployment.md` with the new canonical and mirror targets
  - updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md` so future agents auto-route matching Expo-specific tasks to the canonical brain-owned Expo skills
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-expo-skills-install-and-auto-routing-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-expo-skills-install-and-auto-routing-verification.md`

## 2026-04-04
- Added the upstream `solid` skill package to the brain-owned skill system:
  - added canonical package `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/solid/` including `SKILL.md` plus supporting `references/*.md`
  - added Cursor mirror package under `/Users/apache/.cursor/skills/solid/`
  - added Codex mirror package under `/Users/apache/.codex/skills/solid/`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md` with scope, trigger, provenance, and mirror status
  - updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md` so future agents auto-route matching SOLID/TDD/code-quality/architecture tasks to the canonical brain-owned `solid` skill
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/skill-deployment.md` and `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/README.md` to support package-style skills with `references/`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-solid-skill-install-and-auto-routing-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-solid-skill-install-and-auto-routing-verification.md`

## 2026-04-04
- Migrated reusable skill authority into the brain workspace:
  - added canonical skill registry `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md`
  - added canonical skill payloads under `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md` so skill-routing rules now target brain-owned copies instead of Cursor-local paths
  - added `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/skill-deployment.md` so Cursor and Codex mirrors are treated as deployments, not authority
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md` so future skill inventory/content/deployment changes update the canonical skill surfaces
  - installed and verified Codex mirrors for `laravel-simplifier`, `react-native-best-practices`, and `nextjs-best-practices`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-skill-authority-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-skill-authority-verification.md`

## 2026-04-04
- Added a Next.js skill install and auto-routing note for future agents:
  - installed the personal `nextjs-best-practices` skill derived from the Vercel upstream `react-best-practices` skill
  - when work targets a sibling Next.js repository and the task is best-practices review, performance work, polish, or review of recently modified code without intended behavior change, proactively use the installed skill
  - the instruction now lives in the brain workspace `AGENTS.md` so the user does not need to request the skill explicitly each time
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-nextjs-skill-install-and-auto-routing-implementation.md`

## 2026-04-04
- Added a React Native skill install and auto-routing note for future agents:
  - installed the personal `react-native-best-practices` skill derived from the Callstack upstream skill
  - when work targets a sibling React Native/Expo repository and the task is best-practices review, performance work, polish, or review of recently modified code without intended behavior change, proactively use the installed skill
  - the instruction now lives in the brain workspace `AGENTS.md` so the user does not need to request the skill explicitly each time
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-react-native-skill-install-and-auto-routing-implementation.md`

## 2026-04-04
- Added a Laravel skill auto-routing note for future agents:
  - when work targets a sibling Laravel/PHP repository and the task is cleanup, simplification, polish, or review of recently modified code without intended behavior change, proactively use the installed `laravel-simplifier` skill
  - the instruction now lives in the brain workspace `AGENTS.md` so the user does not need to request the skill explicitly each time
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-laravel-skill-auto-routing-implementation.md`


---

Older entries (2026 pre-April, February-March) archived verbatim in `MEMORY/change-log-archive/2026.md`.

## 2026-08-18
- Persisted the research roadmap for future category-driven product authoring abstraction:
  - confirmed the backend `ProductType` / strategy seam is retail-only in implementation, despite declared `wholesale` and `virtual` values
  - established store-category authorization as the preferred vendor selection boundary
  - recorded universal product SKU and capability-conditional variant SKU guidance
  - mapped backend, vendor, consumer, mobile, import, contract, migration, and verification touchpoints
  - detailed evidence: `REPORTS/TASK-product-authoring-abstraction-analysis.md`
  - durable roadmap: `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`
## 2026-08-15
- Completed Phase 4 of the vendor-onboarding state-machine migration:
  - migrated admin user-list readiness output and `store_status` filters to prefer canonical onboarding state, preserving category-count fallback for legacy stores
  - added the user-to-onboarding relationship and focused filter/projection coverage
  - exposed onboarding state and next action in the vendor admin user table
  - backend commit `f6d8716`; vendor commit `65f011e`
  - verification: Pint passed; 8 focused backend tests passed with 59 assertions; vendor ESLint and TypeScript passed
- Phase 5 is now the active handoff: production-like backfill dry-run/idempotence, PostgreSQL constraint verification, compatibility cleanup, and operational runbook reconciliation.
- Phase 5 backfill slice completed:
  - added committed-rerun idempotence coverage for vendor:backfill-onboarding
  - backend commit 394b132
  - Pint passed; Octane reload completed; 7 focused tests passed with 45 assertions
  - production-like anomaly review and PostgreSQL constraint verification remain next
- Phase 5 backfill verification completed:
  - dry-run scanned 3 vendor users with 0 anomalies and rolled back 3 proposed creates
  - local apply created 3 onboarding rows; committed rerun returned 3 unchanged
  - PostgreSQL primary key, unique phone/user, status index, and foreign keys verified; migration is in batch 16
  - remaining Phase 5 work is compatibility cleanup and operational runbook reconciliation
- Phase 5 compatibility audit and operations guidance:
  - confirmed legacy category/readiness fields still have active consumers in remediation, admin detail, and product-import payloads
  - preserved those fields with explicit removal gates instead of deleting live compatibility behavior
  - added RUNBOOKS/vendor-onboarding-state-machine.md for dry-run/apply/replay, anomaly review, constraints, and Octane reload
- Phase 5 compatibility migration completed:
  - removed legacy category_count and top-level product_authoring_ready from vendor session and admin user-detail payloads
  - removed corresponding vendor schema fields, guard fallbacks, and UI consumers
  - preserved product-import target-store readiness fields as a separate contract
- Vendor onboarding state-machine Phase 5 is complete:
  - backfill, PostgreSQL constraints, compatibility migration, and operational runbook are reconciled
  - backend commit a97a34e; vendor commit 7e46ca6

## 2026-08-18
- Extended the product-authoring abstraction roadmap with a vendor capability profile:
  - the future profile explains vendor/store identity, selling readiness, assigned categories, resolved product profiles, capabilities, and blocked reasons
  - the profile is a read model of backend authority, reachable from the account menu and onboarding-aware dashboard
  - the detailed analysis and durable roadmap remain in `REPORTS/TASK-product-authoring-abstraction-analysis.md` and `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`

## 2026-08-26
- Reconciled the product-authoring P5 verification gate after vendor story
  merge `6e4dd18`:
  - proper `NODE_ENV=production` vendor build passed, correcting the earlier
    non-standard-environment build interpretation
  - vendor TypeScript, ESLint, assertion scripts, admin list/detail smoke, and
    seeded no-store onboarding/product guard passed
  - Bun registered zero conventional test cases; mixed development navigation
    exposed React negative-timestamp diagnostics and a logged onboarding
    `NEXT_REDIRECT`, while isolated admin routes were clean
  - retained TD-PA-002, TD-PA-004, and TD-PA-005 as explicit follow-up debt
    and kept `release-next` untouched
- Evidence is recorded in `REPORTS/TASK-product-authoring-p5-phase-checkpoint.md`,
  `REPORTS/TASK-product-authoring-p5-residual-verification.md`, and
  `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.
- Resolved `TD-PA-002` through an isolated vendor build: stopped the dev
  server, removed only generated `.next` residue, passed
  `NODE_ENV=production bun run build`, restored the server on port 3000, and
  updated the deferred-debt and P5 records. `TD-PA-004` and `TD-PA-005` remain
  open.
- Scoped the first `TD-PA-004` remediation slice to the ten deprecated Laravel
  request accessors in five ProductManagement controllers; test-only
  `imagedestroy()` findings remain separate.
- Completed and pushed the remaining ProductManagement deprecation cleanup:
  controller request accessors and test image cleanup now use supported APIs;
  PHPStan moved from 363 to 349 findings with zero deprecated diagnostics.
  Merged verified TD-PA-001 into backend story `6f06f20`; vendor story remains
  `6e4dd18`, both `release-next` refs remain untouched, and the legacy vendor
  onboarding branch remains preserved.
- Semantically reconciled the legacy vendor onboarding branch at `e9dc9e5`:
  self-onboarding was already in the story/P5 tree and admin visibility was
  already integrated through `3105157` into story merge `6e4dd18`; unrelated
  legacy changes were excluded. The legacy branch was then explicitly deleted
  locally and remotely.
- Kept the remaining 349 non-deprecation ProductManagement PHPStan findings
  durable as `TD-PA-004` follow-up work; all deprecated diagnostics remain
  cleared.

## 2026-08-27

- Started product-authoring P6 with an approved wholesale vertical-slice
  contract. Wholesale reuses existing variant/SKU/image/inventory/shipping
  behavior and adds only a family-owned positive MOQ extension; unsupported
  import/booking/fulfillment expansion remains out of scope.
- Persisted the P6 contract, implementation sequence, verification requirements,
  and exit gate in `REPORTS/TASK-product-authoring-p6-wholesale-vertical-slice.md`,
  linked it from the durable roadmap, and recorded it in active context.
- Completed the P6 implementation slice across backend and vendor. Migrations
  18 and 19 are applied; focused and complete ProductManagement suites passed;
  Pint, PHPStan, vendor typecheck/lint/build, and Octane reload passed. The
  seeded ready-vendor browser walkthrough also passed for wholesale create and
  MOQ edit persistence; no wholesale seed activation was added.

## 2026-09-02

- Completed and pushed the P7 provider-neutral payment/refund boundary on
  backend phase commit `469dd37`.
- Added cash-in-hand collection/refund as the only concrete adapter, with
  idempotent collection, payment-state guards, and item-level refund tests.
  Future payment methods remain fail-closed and no external gateway was added.
- Cleared the backend architecture/security gate failures exposed during P7
  verification: streamed/binary controller return unions, atomic UUID-based
  import temp files, and an inventory test fixture that now states the
  backend-authoritative variant price.
- Full backend verification is 279 passed / 3 skipped / 1,456 assertions;
  vendor typecheck/lint/build pass. The canonical consumer-BFF checkout is
  unavailable locally and five existing native TypeScript errors remain a
  separate cleanup slice. Wholesale consumer purchasing remains disabled.
- Evidence: `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-implementation.md`
  and `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-verification.md`.


- 2026-09-14: Consolidated the Brain, infra, backend, consumer, vendor, and mobile repositories under /Users/apache/techbizz/bazzarify/{brain,infra,src/*}. Git metadata and sibling untracked files were preserved; current path authority is CORE/SOURCE_OF_TRUTH.md and the migration evidence is REPORTS/TASK-workspace-layout-migration-implementation.md.


- 2026-09-14 follow-up: removed the unsupported postgres18 case from infra/build-image.sh after validating no postgres18 infra context exists; syntax and fail-closed unsupported-target execution passed from the new infra root.


- 2026-09-15: reconciled preserved untracked sibling artifacts after the
  workspace move. Kept consumer `AGENTS.md`/`CLAUDE.md` because they are
  Next.js-generated local guidance, cleared the disposable mobile
  `codex-resumes.txt`, and migrated the substantive mobile address-flow plan
  into `KNOWLEDGE/mobile-delivery-address-flow.md` with its implementation
  claims explicitly marked unverified.

- 2026-09-16: after the P7 verification gate passed, merged backend phase
  `product-authoring-pluggable-families/p7-commerce-contract-gate` into the
  backend story branch `product-authoring-pluggable-families/main` as
  `ca807fa`. Consumer and mobile remain on their dedicated P7 branches; no
  `release-next` merge or wholesale activation occurred.

- 2026-09-16: implemented and verified P8.1 on backend phase branch
  `product-authoring-pluggable-families/p8-activation-readiness`. Added an
  administrator-only, read-only category authoring readiness contract that
  checks immutable profile identity, strategy registration, import capability,
  product/profile integrity, and wholesale extension integrity. Retail import
  behavior and wholesale activation remain unchanged. Evidence is in
  `REPORTS/TASK-product-authoring-p8-activation-readiness-implementation.md`
  and `REPORTS/TASK-product-authoring-p8-activation-readiness-verification.md`.

- 2026-09-16: implemented and verified P8.2 on backend phase branch
  `product-authoring-pluggable-families/p8-family-import-contract` at commit
  `e1bad7f`. Added registry-backed versioned retail and wholesale import
  contracts covering fields, grouping, media, SKU, idempotency, and stable
  errors; wholesale MOQ metadata is descriptive only and import/activation stay
  disabled. Backend focused and ProductManagement regression suites, PHPStan,
  Pint, architecture, Octane reload, and diff checks passed. The Codex in-app
  browser loaded the existing seeded ready-vendor retail import screens without
  browser console warnings/errors; canonical host/port unavailability required
  a loopback port for this local smoke. Evidence is recorded in the paired P8.2
  implementation and verification reports.

- 2026-09-16: implemented and verified P8.3 on backend phase branch
  `product-authoring-pluggable-families/p8-family-import-processing` at commit
  `258adce` and pushed it to the matching origin ref. Family-aware preflight
  and processing now resolve the category profile and adapter per group,
  preserve retail import behavior, validate grouped wholesale MOQ, and persist
  the wholesale extension inside the existing transaction. Automated checks
  passed at 144 ProductManagement tests / 594 assertions and 40 focused tests /
  212 assertions, with containerized Pint and diff checks passing; targeted
  PHPStan retains the known baseline. Codex in-app Browser route/tab smoke
  passed without console warnings/errors, while full upload/queue E2E remains
  follow-up evidence. The temporary vendor process was stopped and port 3013
  was clear. Wholesale import and activation remain disabled pending P8.4.
- 2026-09-16: implemented and verified P8.4 on backend phase branch
  `product-authoring-pluggable-families/p8-guarded-activation`. Added
  administrator-only transactional activation and rollback with readiness and
  import-contract gates, immutable profile handling, reprofile protection, and
  structured activation audit logs. ProductManagement verification passed at
  147 tests / 611 assertions, with PHPStan, Pint, architecture checks, route
  listing, Octane reload, and diff checks passing. No vendor or buyer UI
  changed, no broad wholesale activation occurred, and P8.5 operational
  browser/upload evidence remains next.
- 2026-09-16: implemented and pushed the P8.5 compatibility/telemetry slice.
  Backend commit `969f40b` adds structured readiness failure categories;
  vendor commit `e01e6d3` accepts wholesale authoring profiles in the category
  schema. Full ProductManagement and vendor/static checks plus in-app Browser
  smoke passed. The real admin activation walkthrough and complete upload/
  queue runtime evidence remain open; no broad wholesale activation occurred.
- 2026-09-17: completed and pushed the vendor P8.5 admin readiness and guarded
  activation/rollback surface (`3054d18`). In-app Browser verification showed
  7/7 readiness checks passing and idempotent rollback. Upload/queue runtime
  evidence is also complete. The remaining operational proof is one controlled
  non-retail activation; first identify an existing candidate profile UUID or
  add a backend-driven profile definition/selection step. Wholesale remains
  opt-in and no release merge occurred.

- 2026-09-17: completed the P8.5 candidate-selection follow-up. Backend commit
  `ee56d6d` adds an admin-only read endpoint for backend-generated candidate
  definitions/readiness; vendor commit `83f0a23` presents those candidates and
  submits definitions through guarded activation. Codex in-app Browser
  activated wholesale v2 on one verification category and rolled back to
  retail v1; the immutable wholesale version remains deprecated history, no
  products were reprofiled, and no other category was changed. Backend passed
  150 ProductManagement tests / 627 assertions; vendor TypeScript, ESLint,
  production build, and the controlled browser flow passed. The Compose
  queue-worker health indicator remains a separate follow-up. Details are in
  `REPORTS/TASK-product-authoring-p8-operational-evidence-verification.md`.

- 2026-09-19: completed and pushed the reusable administrator ticket boundary
  for resumable product review. Backend `6b79e6e` adds the ticket module,
  product-review projection, guarded legacy-table rename, and API coverage;
  vendor `b107a91` adds the admin queue/detail UI and navigation. Full Pint,
  PHPStan, focused backend tests, vendor static/build checks, and in-app
  Browser queue/detail verification passed. The next bounded slice is media
  staging and complete review/finalizer integration; publication remains
  separate and no standalone state-machine framework was introduced.

- 2026-09-19: implemented and verified the P5 draft-owned media staging
  boundary. Backend stages validated uploads under a draft namespace in
  `product_draft_media`, exposes optimistic upload/delete endpoints, and
  removes staged files and rows on delete or abandon without creating live
  image records. Vendor schema, routes, server actions, and
  `useProductDraft` consume the contract. Focused draft coverage passed 7
  tests / 57 assertions; the full ProductManagement suite passed 159 / 689;
  changed-scope PHPStan, Pint, vendor TypeScript/lint/format/build, route and
  diff checks passed. In-app Browser could not reach the package-script
  server (`ERR_CONNECTION_REFUSED`), so no browser mutation was attempted.
  Aggregate renderer upload wiring, finalizer/publication, and private edit
  commit remain the next bounded slice.

- 2026-09-19: strengthened the Brain Browser recovery rule after a resumed
  P5 smoke stopped at `ERR_CONNECTION_REFUSED`. The canonical procedure now
  requires checking the declared package-script process and backend/API,
  replacing a stale error-interstitial tab with a fresh tab in the same
  in-app Browser binding, inspecting the dev-server output and host mapping,
  and retrying once before recording a limitation. A fixture must not be
  created or called verified until that recovery sequence is attempted. The
  durable rule is M-21 in `MEMORY/DO_NOT_REPEAT.md` and the vendor runtime
  runbook's Browser connection-refusal recovery.

- 2026-09-19: applied the Browser recovery rule to the live P5 check. The
  missing approved `/etc/hosts` loopback mapping was restored, the vendor
  package-script server was restarted, and the Browser used the seeded
  ready-vendor persona instead of the admin/no-store persona. The canonical
  `/products/create` flow created a temporary draft, advanced to Category
  details with progress counts, resumed the exact step and setup summary in a
  fresh tab, and then abandoned the fixture. Browser console warnings/errors
  were empty. The P5 media verification report now contains this addendum;
  its earlier connection-refusal note is historical and superseded.

- 2026-09-20: implemented and verified the P5 backend review finalizer
  (backend commit `81014e4`, pushed). Administrator approval now commits create drafts and private edit revisions
  through the registered product strategy, leaves the resulting product at
  non-public `PENDING`, copies and cleans staged product media, and rejects
  stale edit targets without mutating the ticket. ProductManagement passed
  161 tests / 708 assertions; targeted PHPStan, Pint, syntax, route, diff,
  and Octane checks passed. No publication action or standalone state machine
  was added. The next bounded slice is vendor approval-flow integration and
  separate publication.

- 2026-09-20: completed the vendor P5 review-state integration (commit
  `6afe635`, pushed). Product-review status changes now use the product-draft
  review endpoint, while generic ticket updates remain reusable for priority
  and other ticket types. Vendor static/build checks and in-app Browser queue/
  detail verification passed; the temporary fixture was removed. Separate
  publication remains next.

- 2026-09-20: completed and pushed the separate P5 publication action. Backend
  commits `3878bec` and `a3174d1` add an administrator-only `PENDING -> ACTIVE`
  endpoint and block the generic status-route bypass. Approval remains
  non-public. The full ProductManagement suite passed 163 tests / 715
  assertions; focused publication coverage passed 2 / 7 assertions, with
  targeted PHPStan, Pint, route, Octane, and residue checks green. The
  publication API is documented as a separate backend boundary; no vendor
  publication UI or Browser publication walkthrough was claimed.

- 2026-09-21: closed the remaining P5 proof/UI slice. Backend `d2303af` and
  `22f5f28`
  verifies full private edit finalization and active-draft resume while
  preserving the target product UUID and non-public `PENDING` status. Vendor
  `bed070a` adds the admin-only Publish control over the existing publication
  endpoint, preserves non-admin visibility boundaries, and handles partial
  publication responses safely. ProductManagement passed 164 tests / 731
  assertions; vendor TypeScript, lint, format, build, and in-app Browser
  admin/non-admin checks passed. A fresh second Browser tab reopened the exact
  edit URL after hydration and showed Step 2 current, the saved setup summary,
  `Step 2 of 5 · 1 completed · 4 remaining`, and `Draft resumed`; console
  errors were zero after the check. No standalone state machine was added.

- 2026-09-26: clarified the Bun-only TypeScript tooling rule after D2 tests
  used Node's test/assert modules. Bun-run tests now use `bun:test`; detailed
  guidance is in `RUNBOOKS/local-sibling-runtime.md` and the incident entry is
  M-27 in `MEMORY/DO_NOT_REPEAT.md`.
- 2026-09-26: verified, committed and pushed multi-tenant Slice D2, then
  locally no-ff merged/pushed backend story `ae09345` and vendor story
  `82272f9`; live refs match and both `release-next` refs remain unchanged.
  Backend scoped tests, PHPStan and Pint pass; vendor Bun tests, lint, build
  and formatting pass. The remaining sequence is E, F, then G. Recorded an
  accidental `node -e` script inspection in M-27 as a Bun-only process lapse.

- 2026-09-27: corrected the multi-tenant active checkpoint from Slice E to
  Slice F after reconciling backend/vendor story refs. Slice E feature and
  story merge SHAs and its Browser proof boundary are now in the plan and
  paired reports. M-27 now explicitly rejects Node-compatible assertion/test
  modules and requires checking `bun:test` before claiming an API is absent.
  Backend/vendor `release-next` remain unchanged; Slice F is next.
- 2026-09-27: implemented and verified multi-tenant Slice F. Brain now records
  the host-to-membership invariant, maps the backend/vendor/infra routes to a
  tenant-host runbook, and pairs implementation/verification evidence. The
  full backend route regressions traced to Core config being loaded after route
  registration; early merge fixed the empty route-domain defect. Slice G is
  active; no `release-next` promotion was performed.
- 2026-09-27: completed multi-tenant Slice G closeout. Backend and vendor
  Slice F features were locally no-ff merged into their existing
  `multi-tenant/main` branches, pushed, and reconciled against live refs. Infra
  was pushed on its feature branch; local MySQL/Nginx operator files remained
  unstaged. No `release-next` branch was promoted. M-27 now explicitly bans
  Node's bare `assert` module as well as `node:assert`/`node:test`; Slice F's
  vendor test uses `bun:test`. See paired Slice G implementation/verification
  reports.

- 2026-09-27: completed a full-stack image/runtime follow-up for the
  multi-tenant story. Vendor and Consumer Docker builds now use Bun 1.4.2 and
  their existing declared build commands; the vendor image includes its patch
  files before frozen install, and the Consumer lockfile uses Bun 1.4's
  canonical format. Infra image-build failure handling was corrected; the
  existing Nginx Docker ignore rules already protected local config and logs.
  Vendor feature `241eaca` was merged and pushed to story `4e24c87`; Consumer
  feature `4d3eb12` was pushed from the release-next base without promotion;
  infra feature `ebff744` was pushed. The stack and host routes returned 200;
  see `TASK-multi-tenant-slice-g-verification.md`. M-26 records the Compose
  recovery, and M-27 records the Bun-only probe correction.

# 2026-09-28 — Tenant store commerce Slice D

Completed COD refund authority across backend, vendor, Consumer, and mobile. Refund requests are item/allocation-scoped, tenant-authorized, linked to the original collection, and do not alter refunded quantity until return evidence is confirmed. Feature branches were locally merged into and pushed through the existing story branches; `release-next` was unchanged. See the paired tenant store commerce implementation and verification reports.

# 2026-09-29 — Tenant store commerce Slice E

Completed delivery-unit operations and per-store buyer tracking across backend, Vendor, Consumer, and mobile. Clarified and enforced that `vendor.*` and `admin.*` identify application roles, not tenants; both are tenant-context-neutral. Updated host-resolution guidance and behavior map. Story branches were pushed and reconciled; only the required Infra Compose host allowlist was pushed on `bazzarify-config`. Existing local Infra operator artifacts remain untouched; no `release-next` promotion occurred. See the paired tenant store commerce implementation and verification reports.

# 2026-09-30 — iOS simulator host recovery

Corrected the mobile runtime guidance after Device Hub accessibility enumeration timed out while the simulator itself remained usable. The runbook now directs agents to verify the booted device and inspect its screen with host `simctl`, keeping Expo launch, device health, and macOS automation permission separate. The Slice F verification report records the native Home screenshot and the exact input-permission limit.

Completed the interaction fallback with verified native Home → Cart → Home navigation. The host's input permission was available; the remaining failure was foreground focus between activation and input. The runbook now contains the tested same-process activation/input command, current-window coordinate conversion, and mandatory visual result check. Device Hub AX enumeration still fails, but no longer blocks native screen inspection or tested taps. The observed AntDesign font warning remains a separate Slice F runtime finding.

# 2026-12-09 — Configurable branding Slice B

Delivered tenant workspace branding and portal identity to Backend and Vendor `branding/main`; no `release-next` promotion occurred. Slice B verification and exact refs are in the paired branding reports. Infra routing guidance now distinguishes production `docker-compose.yaml` from local backend development using `docker-compose-dev.yaml` with the source checkout mounted at `/app`.

# 2026-12-17 — CB-03A2 Gitleaks and promotion policy

Recorded the approved five-repository Gitleaks policy and clarified the branch-promotion runbook for allowed feature pushes, green-check story delivery, PR-only application `release-next`/production targets, and Brain direct-main allowance. GitHub branch-protection configuration remains a separate explicit owner-authorization gate; scanner/configuration and protection controls are still planned, not verified or enforced. Detailed decisions and implementation acceptance criteria are in the CB-03A2 analysis and plan.
