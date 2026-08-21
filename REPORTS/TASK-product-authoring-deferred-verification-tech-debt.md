# Product Authoring — Deferred Verification Technical Debt

Date: 2026-08-20
Status: explicitly deferred by user; not a product-authoring failure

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

### TD-PA-003 — Product delete route model binding

The vendor product delete endpoint currently returns HTTP 500 for a UUID path:
`ProductController::destroy(Product $product)` receives the raw string because
the route parameter is named `uuid` instead of the implicit-binding name
`product`. Correct the route/controller contract in a separate backend/vendor
maintenance slice and add an authorization-aware regression test. P5 cleanup
used the exact confirmed temporary UUID through the local backend model; no
seeded persona data was changed.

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
