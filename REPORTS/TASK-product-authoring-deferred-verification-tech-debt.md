# Product Authoring — Deferred Verification Technical Debt

Date: 2026-08-24 (updated 2026-09-18)
Status: TD-PA-001 through TD-PA-005 are resolved and the cleanup refs are
published. The create/edit in-app Browser route smoke passed on 2026-09-18.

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

### TD-PA-004 first bounded slice — controller request accessor migration — resolved

The first remediation slice is limited to the ten deprecated
`Illuminate\Http\Request::get()` calls reported in these ProductManagement
controllers: `AttributeController`, `SpecificationController`,
`CategoryController`, `ViewSpecificationsController`, and `ProductController`.
They were replaced with Laravel's supported `$request->input()` API with keys
and defaults unchanged. Pint and the affected controller tests passed. The
ProductManagement PHPStan baseline fell from 363 to 353, with no deprecated
diagnostics remaining in the controllers. The four deprecated `imagedestroy()`
calls in `CategorySchemaManagementTest` were then handled as a separate
test-only slice; the affected suite and Pint passed, and the final baseline is
349 with zero deprecated diagnostics.

### TD-PA-001 — Retail import browser walkthrough — resolved

The valid and invalid retail import flows were run against the ready persona
with the queue worker enabled. Validation feedback, queued processing,
images, variants, idempotent processing, and exact cleanup passed. The
implementation and evidence are in
`REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`.
The backend fix is pushed as commit `9319fec` on
`product-authoring-pluggable-families/td-pa-001-retail-import-verification` and
is now merged into the backend story by merge commit `6f06f20`.

### TD-PA-002 — Clean vendor production-build rerun — resolved

Owner: Vendor developer-experience/verification maintainers.

Scope: an independently reproducible production build with the active local
development process stopped and stale generated output handled deliberately.
The build passed during this P5 continuation, but the dev server was kept
running for browser verification, so the clean-isolation criterion is not yet
closed.

Resolution: stopped the vendor development process, removed only the generated
`/Users/apache/techbizz/bazzarify-vendor/.next` cache, and ran
`NODE_ENV=production bun run build` successfully on story commit `6e4dd18`.
TypeScript completed, all eight static pages generated, and the full route
manifest was finalized. The vendor development server was then restored on
port 3000. No application code changed.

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

### TD-PA-004 — ProductManagement PHPStan/Larastan baseline cleanup — resolved and published (2026-09-18)

Owner: Backend/ProductManagement maintainers.

Scope: the existing ProductManagement module baseline, including application
and test findings that predate this P5 verification slice. The last recorded
pre-P8 story baseline was 349 non-deprecation findings; this is not a P5
authoring-contract failure. All 14 PHPStan deprecation findings from the prior
baseline have been removed. The current P8.5 branch baseline is tracked below.

Decision: formally separate this as a bounded backend quality-remediation
slice. Do not weaken PHPStan configuration, baseline away findings, or hide
new findings to close a product phase.

Resolution: eight bounded commits on `codex/td-pa-004-phpstan-cleanup` brought
ProductManagement PHPStan from 349 findings to zero without changing its
configuration or baseline. The full ProductManagement test suite passed (151
tests / 629 assertions), and the zero-finding analysis passed. The commits are
published at backend branch tip `f0ea052`, which also contains the verified
Compose-path documentation correction.

### TD-PA-004 deprecation slices — resolved (2026-08-26)

- Backend story commit `72b94a6` replaced ten deprecated `Request::get()` calls
  in five ProductManagement controllers with `$request->input()`.
- Backend story commit `9f45027` replaced four deprecated `imagedestroy()` test
  calls with explicit reference cleanup using `unset()`.
- Containerized Pint passed for both slices; affected tests passed with 4 tests
  and 11 assertions for controller behavior, then 5 tests and 21 assertions
  for category schema image behavior.
- PHPStan now reports 349 findings with zero deprecated diagnostics. The
  remaining findings are non-deprecation remediation debt under TD-PA-004.

### TD-PA-004 first P8 bounded slice — category-authoring test typing (2026-09-18)

- Backend work branch: `codex/td-pa-004-phpstan-cleanup`, based on P8.5
  backend commit `ee56d6d`.
- Backend commit `b36e731` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.
- The P8.5 baseline was 373 findings across 51 files. The first slice removed
  all 11 findings introduced in P8's `CategoryAuthoringActivationTest`,
  `CategoryAuthoringCandidateTest`, and `CategoryAuthoringReadinessTest`,
  restoring the total to 362 across 48 files. This matches the measured P7
  baseline; the remaining 362 findings are still open TD-PA-004 work.
- The edits make test users explicit and access the declared profile status
  attribute through Eloquent's `getAttribute()`. No production code or runtime
  behavior changed.
- Verification: full targeted ProductManagement PHPStan completed with 362
  findings and no diagnostics in the three touched files; the three focused
  feature suites passed (8 tests / 39 assertions); containerized Pint and
  `git diff --check` passed.
- Backend commit `b36e731` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.

### TD-PA-004 second P8 bounded slice — recursive category relation typing (2026-09-18)

- `Category::parent()` and `Category::parentRecursive()` now declare their
  `BelongsTo<Category, $this>` relation types. `CategoryRecursiveLoader` reads
  loaded relation attributes through `getAttribute()` while preserving the
  existing `unknown` fallback for missing parents.
- Full targeted ProductManagement PHPStan decreased from 362 findings across
  48 files to 350 across 47 files; `CategoryRecursiveLoader` has no remaining
  diagnostics. The four pre-existing findings in `Category.php` are unrelated
  to these relation declarations and remain open in TD-PA-004.
- Verification: `CategoryRecursiveLoaderTest` and
  `ProductAuthoringBootstrapTest` passed (7 tests / 65 assertions);
  containerized Pint and `git diff --check` passed. No runtime behavior
  changed.
- Backend commit `6a442b5` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.

### TD-PA-004 third P8 bounded slice — nested category model typing (2026-09-18)

- `Category::getNestedCategories()` now reads the existing category ID through
  `getAttribute()` and writes the existing serialized `children` attribute via
  `setAttribute()`. Nullsafe calls were removed where the `collect()` fallback
  guarantees a collection. Root/child ordering and the serialized attribute
  shape remain unchanged.
- A focused regression test covers ordered roots and nested children. The
  ProductManagement PHPStan count decreased from 350 to 346; the two changed
  files report zero errors under the existing configuration.
- Verification: three category tests passed (3 tests / 17 assertions),
  containerized Pint passed for both changed files, and `git diff --check`
  passed. Full ProductManagement PHPStan reported 346 existing findings outside
  the edited files; no baseline or configuration change was made.
- The residue audit found no new exported symbols, aliases, unowned work
  markers, placeholders, or stubs. The existing helper now has a direct
  regression-test caller; the deferred-debt report remains a standalone
  tracker artifact.
- Backend commit `cf0df27` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.

### TD-PA-004 fourth P8 bounded slice — category controller typing (2026-09-18)

- `CategoryController` now reads an optional parent category's legacy ID with
  an explicit null fallback and compares the guaranteed image-dimension tuple
  directly. The existing root/child selection and square-icon validation
  behavior are unchanged.
- Full ProductManagement PHPStan decreased from 346 findings across 46 files to
  342 across 45 files. Focused analysis reports no errors in the edited
  controller; PHPStan configuration and baseline are unchanged.
- Verification: `CategoryCreateTest` and `CategorySchemaManagementTest` passed
  (8 tests / 38 assertions), containerized Pint passed, and `git diff --check`
  passed.
- The residue audit found no new symbols, aliases, unowned work markers,
  placeholders, or stubs. No report artifacts were added.
- Backend commit `8d05ea8` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.

### TD-PA-004 fifth P8 bounded slice — category-create test typing (2026-09-18)

- `CategoryCreateTest` now declares the factory-created admin/vendor users as
  `User` and reads category database fields with `getAttribute()`. Assertions
  and test behavior are unchanged.
- ProductManagement PHPStan decreased from 342 findings across 45 files to 334
  across 44 files. Focused analysis reports no errors in the edited test file;
  no configuration or baseline changes were made.
- Verification: `CategoryCreateTest` passed (3 tests / 17 assertions),
  containerized Pint passed, and `git diff --check` passed.
- The residue audit found no new symbols, aliases, unowned work markers,
  placeholders, or stubs. No report artifacts were added.
- Backend commit `3cd44be` is pushed to
  `origin/codex/td-pa-004-phpstan-cleanup`.

### TD-PA-005 — Playwright bundled Chromium runtime health — resolved (2026-09-18)

Owner: Vendor developer-experience/verification maintainers.

Scope: the local Playwright browser cache. The matching Playwright 1.59.1
Chromium and headless-shell revision 1217 are now installed. The vendor browser
helper accepts `PLAYWRIGHT_EXECUTABLE_PATH` as an optional recovery override;
with that variable unset, the ready-vendor persona check passed through the
bundled browser at `/products/create`.

Decision: formally separate the cache repair from product-authoring behavior;
the system-Chrome run remains a Playwright-controlled verification, not an
uncontrolled browser fallback.

Resolution: the exact bundled runtime was installed and the persona check
passed without the override. The helper's override remains available as a
recovery path. The in-app Browser's first tab had become a connection-error
interstitial that blocked further navigation; a fresh tab connected to the
package-script server on canonical port 3001. With the store-backed local
persona, `/products/create` rendered successfully and no product was created
or changed. The server started for this check was stopped afterward. The helper
fix is published as vendor commit `85e48b1` on
`codex/td-pa-005-playwright-runtime-health`.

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
