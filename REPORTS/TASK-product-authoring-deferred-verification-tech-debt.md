# Product Authoring — Deferred Verification Technical Debt

Date: 2026-08-21
Status: TD-PA-001 and TD-PA-003 are resolved; TD-PA-002 and TD-PA-004 remain open

## Problem statement

The retail-only product-authoring rollout has completed its core backend,
vendor, persona, create/edit, and canonical retail-import verification. The
remaining items are explicitly tracked so a future agent can resume without
mistaking repository-wide tooling debt or release-audit work for a product
authoring regression.

## Confirmed facts

- Ready, incomplete, and no-store vendor personas were exercised locally.
- Ready-vendor product creation and editing were verified against PostgreSQL
  and local image storage, then the temporary records and file were removed.
- The retail import browser walkthrough is complete for the canonical ready
  vendor's valid and invalid one-row packages. Queue processing, images,
  variants, idempotency, grouped rows, and retry behavior remain covered by
  focused backend tests; the manual browser session did not repeat the grouped
  multi-row case.
- The browser walkthrough exposed and corrected a real contract mismatch:
  canonical categories without linked specifications generate `{}` in the
  live guide, and preflight now accepts that object while retaining fail-closed
  validation for blank JSON and categories that declare specifications.
- A clean vendor production-build rerun would require stopping or interrupting
  the active Next.js development process because the current `.next` output is
  owned by that process. The previously recorded build result passed; the
  clean rerun is deferred.
- The full cross-repository contract verification remains a separate open
  release verification item.

## Deferred technical debt

### TD-PA-001 — Retail import browser walkthrough — resolved

The valid and invalid retail import flows were run against the ready persona
with the queue worker enabled. Validation feedback, queued processing,
images, variants, idempotent processing, and exact cleanup passed. The
implementation and evidence are in
`REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`.
The backend fix is pushed as commit `9319fec` on
`product-authoring-pluggable-families/td-pa-001-retail-import-verification`.

### TD-PA-002 — Clean vendor production-build rerun

Stop the active local vendor development process at a safe time, remove only
stale generated build residue if present, rerun the production build, and
record the result independently from the already-passed static checks. Do not
change application code merely to avoid interrupting a user's active local
session.

### TD-PA-003 — Product delete route model binding — resolved

The defect was the omitted domain argument in
`ProductController::destroy(Product $product)`, not a missing UUID binding. The
domain-scoped route supplies `{subdomain}` before `{product}`; Laravel had
already resolved the UUID to a `Product`, but PHP assigned the domain string to
`$product`. The isolated backend branch
`product-authoring-pluggable-families/td-pa-003-product-delete-route-binding`
now declares `destroy(string $subdomain, Product $product)` and adds focused
success, 403, and 404 tests. Backend commit `2ef0c4a` is pushed normally. Full
evidence is in
`REPORTS/TASK-product-delete-route-binding-td-pa-003-implementation.md`.

No policy, readiness, P5, story-branch, or `release-next` behavior changed.

### TD-PA-004 — ProductManagement PHPStan/Larastan baseline cleanup

The full ProductManagement analysis currently reports 368 existing findings.
The touched import validator reports 7 existing findings at unrelated lines;
none were introduced by TD-PA-001. This is a separate quality-remediation
slice: classify the baseline, fix it in bounded module groups, and require a
zero-new-finding policy before calling the module statically clean. Do not
weaken PHPStan configuration or hide the baseline to close a product phase.

## Open release verification

- Complete the full cross-repository contract audit before calling the retail
  release verification complete.
- Complete TD-PA-002 and TD-PA-004 before treating the product-authoring
  verification set as fully green.
- Do not activate a non-retail product family until its commerce contracts and
  consumer/mobile behavior are explicitly specified and verified.

## Ownership and prevention

This is verification debt, not permission to weaken contracts or mark the
deferred checks as passed. The next agent must resume from this report and the
canonical procedure in `RUNBOOKS/vendor-runtime-verification.md`, preserve
the queue-only-for-import container rule, and remove temporary data after the
walkthrough.
