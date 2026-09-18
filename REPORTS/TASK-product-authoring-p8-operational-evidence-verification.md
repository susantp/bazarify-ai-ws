# Product-authoring P8.5 — operational evidence verification

Status: **P8.5 backend-driven candidate selection and controlled local activation/rollback verified; the local Compose queue-worker healthcheck mismatch is also corrected and verified**

## Verification

- ProductManagement suite: **147 passed, 611 assertions**.
- Targeted PHPStan for the readiness service: passed with no errors.
- Containerized Pint: passed.
- Vendor `bunx tsc --noEmit`: passed.
- Vendor ESLint for the changed schema: passed.
- FrankenPHP workers reloaded after the backend edit.
- Codex in-app Browser loaded `/vendor-capabilities` and
  `/products/imports/new` after reload with no browser warnings or errors.
- `git diff --check`: passed.
- Temporary vendor process was stopped.

## Runtime verification addendum (2026-09-17)

- Codex in-app Browser used the visible local login controls to authenticate
  the seeded ready vendor. `/products/imports/new` showed the ready
  `Verification Store With Categories` target and its two sellable categories.
- Uploaded a one-row CSV and image ZIP through the page's file chooser. Import
  `01a0ab89-98b4-7093-bcb9-5f5cff088085` validated as **1 valid / 0 invalid**.
- The Process Import action returned the queued state. The Redis worker log
  recorded `ProcessProductImportJob RUNNING` followed by `DONE`; reloading the
  in-app detail page showed **completed, 1 succeeded / 0 failed, 100%**.
- Browser error/warning logs were empty on the import and admin category
  screens. The queue-worker container was labeled `unhealthy` by Compose while
  its `queue:work redis` process was running and completing the job; the
  container health indicator should be reviewed separately.
- The seeded admin persona opened category management and the
  `Verification Electronics` detail page. That existing UI exposes category
  attributes, specifications, and icon management, but no authoring readiness,
  activation, or rollback controls. No activation was performed in the
  browser.
- Existing backend `CategoryAuthoringActivationTest.php` passed: **3 tests / 16
  assertions**, including guarded activation and rollback, blocked
  re-profiling, and vendor authorization.
- Cleanup removed the temporary import, product, variant, database references,
  staged import files, generated product-image directory, and `/private/tmp`
  upload fixtures. Follow-up counts were zero for the temporary product,
  variant, and import. The vendor dev process and queue worker were stopped.

## Remaining P8.5 work (historical snapshot; superseded by dated addenda below)

The full upload/queue runtime path and the vendor admin readiness surface are
verified. Final closeout still requires the vendor commit/push and brain
reconciliation after the verification gate. A real non-retail activation
walkthrough also requires an existing candidate profile UUID; the UI keeps that
operation explicit and was not used to activate wholesale behavior here.

## Admin activation UI verification addendum (2026-09-17)

- Vendor category detail now renders an `Authoring activation` card driven by
  the backend readiness endpoint. The card shows the active profile summary and
  every readiness check, with no duplicated family or capability rules.
- Codex in-app Browser opened `/categories/verification-electronics/view` as the
  seeded admin persona and rendered **Ready**, **7 passed / 0 failed**, and the
  active retail profile (`v1`).
- The empty candidate-profile guard produced `Enter a candidate profile UUID.`
  without issuing an activation request.
- Rollback using the already-active profile UUID returned the backend's
  idempotent success toast and left the category unchanged.
- Browser warning/error logs were empty. Vendor TypeScript, touched-file
  ESLint, `git diff --check`, and the production build all passed.
- The temporary vendor dev process was stopped after the walkthrough.

The vendor UI was committed as `3054d18` and pushed to
`product-authoring-pluggable-families-p8-operational-evidence`. This brain
verification update was committed as `a4fe37a` and pushed to `main`.
Wholesale activation was not performed. The UI currently accepts an existing
backend-owned profile UUID; the backend activation endpoint also accepts a new
profile definition, but the UI does not expose that path yet. A controlled
non-retail activation walkthrough therefore needs an existing candidate UUID
or a follow-up backend-driven candidate-definition/selection surface.

## Backend-driven candidate selection and activation follow-up (2026-09-17)

- Added an admin-only backend `authoring-candidates` read endpoint. It returns
  backend-generated profile definitions only for families supported by both
  the persistence strategy and import-contract registries, with candidate
  readiness evaluated without creating or activating a profile. Wholesale's
  import capability is proposed only in this candidate definition; the stored
  baseline profile remains unchanged until guarded activation.
- Replaced the vendor's freeform activation UUID input with the backend-provided
  candidate list, readiness checks, and guarded activate buttons. Activation
  submits the returned definition; the UI captures the prior active profile
  UUID for rollback.
- Backend focused feature tests passed: **8 tests / 39 assertions**. The full
  ProductManagement suite passed: **150 tests / 627 assertions**. Targeted
  PHPStan, explicit-file Pint, and `git diff --check` passed.
- Vendor TypeScript, touched-file ESLint, production build, and `git diff
  --check` passed. Consumer and mobile contract scans found no consumers of
  these admin-only endpoints. The vendor page successfully parsed the live
  backend candidate response through the shared API envelope schema.
- In the Codex in-app Browser, `Verification Electronics` started on
  **retail v1**, with **7/7** readiness checks passing and no products to
  reprofile. Activating the backend-provided wholesale candidate created
  **wholesale v2**, with **7/7** checks passing. The rollback action restored
  **retail v1**; the reloaded readiness surface showed retail active and
  wholesale again available as a candidate. As required by immutable profile
  history, wholesale v2 remains as a deprecated version after rollback; no
  products were reprofiled and no other category was changed.
- Browser warning/error logs were empty. The vendor dev process was stopped;
  a follow-up request to its temporary port confirmed no listener remained.
- Corrected the rollback success toast wording noticed during the walkthrough;
  touched-file ESLint passed after the copy change.
- Closeout audits found no deprecated APIs, session-authored TODO/FIXME markers,
  placeholders, or orphaned route/action/controller symbols. The candidate
  definition type is module-private; exported candidate/request types have
  consumers. The touched-path TypeScript unused-symbol scan found no
  `TS6133`/`TS6196` diagnostics. The implementation/verification report pair
  is present.
- The local Docker API socket denied direct shell access for an additional
  read-only database query. The activation and rollback were nevertheless
  exercised through the real in-app Browser/API flow, and the post-rollback
  readiness response confirmed the active retail profile.
- Backend changes are on
  `product-authoring-pluggable-families/p8-operational-evidence`; vendor
  changes are on `product-authoring-pluggable-families-p8-operational-evidence`.
  Backend commit `ee56d6d` and vendor commit `83f0a23` contain this follow-up.
  The Brain report and related continuation/roadmap/behavior-map reconciliation
  are included in the Brain closeout commit.

## Queue-worker healthcheck follow-up (2026-09-18)

- The local dev queue-worker inherited the shared FrankenPHP image check for
  `http://localhost:2019/metrics`, but its entrypoint is `php artisan
  queue:work redis`; it does not run the HTTP metrics server. Docker's health
  log repeatedly reported connection refused on port 2019 while the prior
  import job had completed successfully.
- Infra `docker-compose-dev.yaml` now explicitly disables that inherited check
  with `test: [ "NONE" ]`, matching the existing production queue-worker
  definition. No worker-specific heartbeat or stuck-job signal was introduced.
- `docker compose config --format json` resolved the worker healthcheck to
  `{"test":["NONE"]}`. Recreated only the worker with
  `up --no-build --no-deps -d queue-worker`; it ran the expected
  `queue:work redis` entrypoint and showed `Up` without a false `unhealthy`
  state. The inspection showed the disabled check and no health state. No test
  job was dispatched. The worker was stopped after verification and exited 0.
- Infra commit `b1c6963` (`fix(infra): disable inherited queue worker
  healthcheck`) contains the Compose change.
- Residual: Docker no longer reports a misleading HTTP health result for this
  CLI worker; a separate worker-heartbeat/stall detector remains future work.
- Residue closeout audit passed: no new exported symbols, aliases, routes,
  TODO/FIXME markers, or placeholders were introduced; the P8 operational
  implementation/verification report pair is present.
