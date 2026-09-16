# Product-authoring P8.5 — operational evidence verification

Status: **partial P8.5 verification complete; admin activation UI remains open**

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

The full upload/queue runtime path is now verified. P8.5 remains open because
the vendor portal has no admin authoring-activation surface. Implement the
category readiness/activation UI against the existing admin-only backend
endpoints, then perform the controlled activation and rollback walkthrough in
Codex in-app Browser. Keep wholesale activation opt-in; no broad activation or
release merge is implied.
