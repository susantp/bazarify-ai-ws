# Product-authoring P8.5 — operational evidence verification

Status: **P8.5 admin surface implemented, verified, committed, and pushed; controlled non-retail activation evidence remains**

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

## Remaining P8.5 work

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
