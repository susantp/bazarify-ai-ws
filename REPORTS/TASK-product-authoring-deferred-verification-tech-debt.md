# Product Authoring — Deferred Verification Technical Debt

Date: 2026-08-21
Status: TD-PA-001 and TD-PA-002 remain explicitly deferred; TD-PA-003 is resolved

## Problem statement

The retail-only product-authoring rollout has completed its core backend,
vendor, persona, and create/edit verification. Two lower-priority verification
activities are intentionally deferred so the current work can stop without
interrupting the active local development session.

## Confirmed facts

- Ready, incomplete, and no-store vendor personas were exercised locally.
- Ready-vendor product creation and editing were verified against PostgreSQL
  and local image storage, then the temporary records and file were removed.
- The retail import boundary is implemented and covered by focused backend
  regression tests, but its browser walkthrough was not run.
- A clean vendor production-build rerun would require stopping or interrupting
  the active Next.js development process because the current `.next` output is
  owned by that process. The previously recorded build result passed; the
  clean rerun is deferred.
- The full cross-repository contract verification remains a separate open
  release verification item.

## Deferred technical debt

### TD-PA-001 — Retail import browser walkthrough

Run the valid and invalid retail import flows in the browser with the queue
worker enabled only for this check. Verify template/catalog/preflight/processing
feedback, grouped rows, images, variants, duplicate retries, idempotency, and
cleanup of all temporary import data.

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

## Open release verification

- Complete the full cross-repository contract audit before calling the retail
  release verification complete.
- Do not activate a non-retail product family until its commerce contracts and
  consumer/mobile behavior are explicitly specified and verified.

## Ownership and prevention

This is verification debt, not permission to weaken contracts or mark the
deferred checks as passed. The next agent must resume from this report and the
canonical procedure in `RUNBOOKS/vendor-runtime-verification.md`, preserve
the queue-only-for-import container rule, and remove temporary data after the
walkthrough.
