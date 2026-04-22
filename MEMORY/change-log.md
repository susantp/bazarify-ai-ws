# Memory Change Log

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
  - `MEMORY/invariants.md` → Deprecated API Discipline opener rewritten to explicitly enumerate every sibling repo (`bazzarify-vendor`, `bazzarify-docker`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling) with a new per-sibling diagnostic-class bullet list (TS6387 for TS siblings, PHPStan/`E_USER_DEPRECATED` for the Laravel backend, Expo SDK + Kotlin/Swift `@Deprecated` for mobile). New `## Session Residue Discipline (2026-04-20)` section added with the same enumeration and searchable terms (`residue`, `orphan`, `dead code`, `unconsumed schema`, `backward-compat alias`, `unpaired report`, `session close`).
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

## 2026-03-30
- Completed product CSV bulk-import Chunk 6:
  - backend import processing can now run through a queue-backed path for real background progress
  - duplicate process requests while queued now replay current state instead of dispatching duplicate jobs
  - vendor import UI now polls backend import status during processing and derives terminal summaries from backend state
  - dev compose now includes a dedicated queue worker for local async import processing
  - explicitly removed downloadable error-report direction from this rollout; operational debugging should rely on persisted row errors and logging instead
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk6-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk6-verification.md`

## 2026-03-30
- Added a global public runtime error-tracking rule:
  - public/user-visible failures must leave developer-trackable diagnostic records
  - generic user copy is acceptable only when the failure remains visible to developers through structured logs/reporting
  - production logging/aggregation remains a deliberate open-source backlog item, not an ad hoc console-only strategy
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-public-runtime-error-tracking-rule-and-backlog.md`

## 2026-03-30
- Completed product CSV bulk-import Chunks 4 and 5:
  - backend now exposes canonical import guidance, field definitions, prerequisites, image rules, and actor eligibility
  - admin imports now enforce target-store product-authoring readiness and can query narrow target-store options
  - vendor now has a real `/products/import` entry surface with:
    - guidance rendered from backend config
    - sample CSV download through the vendor auth boundary
    - explicit store-missing/store-not-ready feedback
    - upload, validation review, and processing summary UI
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk4-5-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk4-5-verification.md`

## 2026-03-30
- Added a global idempotency boundary rule:
  - retry-prone mutations must be reviewed for duplicate-execution risk
  - prefer lightweight backend-owned replay/guard behavior using natural resource/state boundaries before inventing generic idempotency-key systems
  - recorded backlog targets including order placement, future payment flows, refunds/payouts, fulfillment retries, and webhook consumers
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-idempotency-boundary-rule-and-backlog.md`

## 2026-03-30
- Completed product CSV bulk-import Chunk 3:
  - added the real backend processing endpoint for validated imports
  - processing now streams contiguous `import_key` groups and writes one product per group
  - each product group runs in its own transaction so one failing group does not poison the rest of the import
  - processing now reuses the existing retail product authoring strategy with explicit target-store support for admin imports
  - image archive entries are materialized back into normal uploaded files so product and variant images still use the standard backend image path
  - preflight now also enforces contiguous `import_key` groups to match the streaming processor model
  - processing endpoint now replays terminal results idempotently instead of re-running duplicate product writes
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk3-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk3-verification.md`

## 2026-03-30
- Extended product CSV import direction:
  - user-facing import guidance should be backend-owned config, not vendor-hardcoded copy
  - vendor UI should render minimal but detailed instructions directly from backend so the template, validation rules, and help copy stay aligned

## 2026-03-30
- Completed product CSV bulk-import Chunk 2:
  - added backend CSV template download and native SPL-based preflight validation
  - staged row validation now persists full row-level errors and suggestions into import rows
  - import validation now resolves existing categories, target-store authority, category-linked attributes, and existing attribute values before any product write
  - image filename references are now preflight-checked against the uploaded ZIP archive
  - admin imports no longer bypass target-store category authority during validation
  - the JSON-only API middleware now explicitly allows the CSV template download route
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk2-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk2-verification.md`

## 2026-03-30
- Opened product CSV bulk-import feature analysis:
  - confirmed current backend product authoring is good for single-product mutation but not yet ready for staged CSV import
  - locked the implementation direction around backend-owned import sessions, preflight validation, async-ready progress, and CSV + ZIP image packaging
  - added store-readiness gating as an explicit requirement so bulk import cannot bypass existing vendor authoring prerequisites
  - reviewed the large-import video direction and kept only the parts that fit Bazarify:
    - streamed parsing
    - header-based mapping
    - chunked/background processing
  - explicitly rejected copying a raw benchmark-style importer because Bazarify must preserve backend validation, category/store authorization, SKU allocation, variants, and image orchestration
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-roadmap.md`

## 2026-03-30
- Completed product CSV bulk-import Chunk 1:
  - backend import sessions and staged import rows now exist
  - backend upload/status contracts now exist for CSV package staging
  - vendor imports are blocked unless store authoring prerequisites are already satisfied
  - admin imports require explicit target store context
  - import semantics are locked to existing store/category authority; import will not create categories or bootstrap readiness
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk1-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-csv-bulk-import-chunk1-verification.md`

## 2026-03-30
- Updated the brain entrypoint with the legacy order-total dry-run command so historical total drift checks are discoverable from `INDEX/README.md`.

## 2026-03-30
- Completed legacy order grand-total remediation:
  - added a guarded backend command to backfill historical orders whose persisted `grand_total` no longer matched stored monetary components
  - kept the remediation app-level and minor-unit based to avoid mixed-type SQL arithmetic on the legacy `payment_fee` column
  - verified the command with focused tests and then executed it against the live dev dataset
  - corrected 2 historical mismatched orders; post-remediation dry-run now reports 0 mismatches
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-grand-total-legacy-remediation-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-grand-total-legacy-remediation-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-grand-total-legacy-remediation-verification.md`

## 2026-03-30
- Completed store-scoped order shipping attribution:
  - order items now persist `row_shipping`
  - cart/order aggregate math now carries shipping consistently
  - backend store-scoped order projections now include vendor-attributable `shipping_total`
  - vendor detail surfaces now render backend-projected shipping inside the vendor slice
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-shipping-attribution-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-shipping-attribution-verification.md`

## 2026-03-30
- Completed store-scoped order monetary projection alignment:
  - backend now projects vendor-scoped order money fields on both index and show
  - vendor list no longer shows platform `grand_total` as if it belonged to the vendor slice
  - vendor detail no longer reconstructs scoped totals in UI from item rows
  - shipping and payment fee remain platform-level because item-level shipping attribution is not yet persisted
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-monetary-projection-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-monetary-projection-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-monetary-projection-verification.md`

## 2026-03-30
- Added a global backend core-logic boundary rule:
  - core marketplace logic should default to backend ownership
  - when pricing, totals, fee logic, attribution, inventory, authorization, or similar domain rules appear in vendor/consumer/mobile layers, treat that as drift and move the canonical rule back to backend when feasible
- Opened the next order-calculation slice on store-scoped monetary projection:
  - vendor authorization is correct, but vendor monetary detail still recomputes scoped totals in UI
  - vendor order detail needs backend-projected store-scoped monetary semantics rather than frontend reconstruction from row fields
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-backend-core-logic-boundary-rule.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-store-scoped-monetary-projection-analysis.md`

## 2026-03-30
- Completed order payment-fee configuration and total-alignment slice:
  - analyzed current total discrepancies across backend cart/order creation, consumer proxy, and Expo payment flow
  - moved payment-fee authority out of hard-coded enum/app constants into backend DB-backed payment-method configuration
  - aligned live order persistence so `grand_total` includes `payment_fee`
  - aligned backend cart/order payloads so fee preview and order totals are emitted from backend authority
  - aligned consumer proxy and Expo app so COD fee is no longer hard-coded client-side
  - updated focused tests to the current field-keyed validation envelope where needed
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-payment-fee-config-and-total-alignment-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-payment-fee-config-and-total-alignment-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-payment-fee-config-and-total-alignment-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-payment-fee-config-ui-backlog-note.md`

## 2026-03-22
- Completed category sellability/browse rollout Chunk 7 on regression and cleanup:
  - reran the key backend regression slices for product authoring bootstrap, category schema management, sellable store-category authority, onboarding bulk apply, and consumer category browse
  - verified consumer proxy type safety still holds after the browse-contract rollout
  - fixed one remaining Expo app browse-path residue where the root categories screen still pushed to the old `/(tabs)/categories/[child]` pathname instead of `/categories/[child]`
  - left legacy internal names such as `leaf_category_uuid` and three-column `subChild` authoring context as known technical residue rather than broadening this final slice into another refactor
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk7-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk7-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk7-cleanup.md`
- Completed category sellability/browse rollout Chunk 6 on store-category authority alignment:
  - onboarding sets, store creation, and direct store-category sync now reject non-sellable categories
  - store onboarding/admin vendor UI now selects from sellable categories instead of a leaf-only list
  - vendor store readiness and admin user store-readiness views now count only sellable assigned categories
  - fixed the long-standing `vendor/{user}/stores/{store}/categories` controller signature mismatch while adding sync coverage
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk6-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk6-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk6-cleanup.md`
- Completed category sellability/browse rollout Chunk 5 on category schema-management consequences:
  - broader categories can now gain sellability through attributes without a hidden leaf-only admin gate
  - sellable categories can no longer be stripped back to zero attributes through the current update flow
  - vendor category management now explains sellability explicitly and exposes a direct schema-management action from the category list
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk5-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk5-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk5-cleanup.md`
- Completed category sellability/browse rollout Chunk 4 on consumer app/category proxy alignment:
  - consumer proxy schemas now accept the additive category browse payload
  - category browse screens on mobile now use one shared category-context surface
  - root, sub, and third-level category routes all render child-category refinement and product feed together
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk4-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk4-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk4-cleanup.md`
- Completed category sellability/browse rollout Chunk 3 on backend browse contracts:
  - consumer category show now returns additive browse context with:
    - current category
    - path
    - immediate children
    - paginated products
    - `self_and_descendants` aggregation
  - legacy `payload.category` remains intact for compatibility while the app catches up
  - consumer product browse now reuses the same summary-query foundation as product search
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk3-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk3-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk3-cleanup.md`
- Corrected the category sellability rule across backend foundation and task memory:
  - sellability is attribute-backed only
  - specifications remain optional metadata and do not make a category sellable
  - removed the temporary specs-only sellable blocker branch from the rollout roadmap
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-roadmap.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk1-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-cleanup.md`
- Completed category sellability/browse rollout Chunk 2 on vendor authoring:
  - category browsing path is now separate from committed category
  - specs/variants no longer reset on every category click
  - create/edit now submit the committed category rather than assuming the third selected node is final
  - edit hydration filters old `unknown` ancestor placeholders when reconstructing the category path
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk2-cleanup.md`
- Completed category sellability/browse rollout Chunk 1 foundation:
  - category sellability is now inferred from attached attributes only
  - product category semantics now have a primary-category alias on top of the legacy leaf column
  - vendor category assignment now accepts broader sellable ancestors when store grants currently exist on descendants in that branch
  - assigned vendor category tree now expands broader granted nodes into visible descendants
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk1-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk1-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-chunk1-cleanup.md`
- Locked the new category-domain direction:
  - remove the rigid leaf-only product assignment assumption
  - infer category sellability from attached attributes only
  - keep the rollout one-directional for now and do not add explicit non-sellable management
  - include store-category authorization as part of the same impacted domain
  - redesign consumer category pages so each level shows both child categories and products
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-category-sellability-and-browse-roadmap.md`
- Closed the last product edit numeric-boundary leak:
  - edit/bootstrap hydration was still injecting numeric `base_price`, variant `stock`, and variant `price` into string-form authoring state
  - fixed by normalizing those hydrated values back to strings before they enter form state
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-edit-hydration-numeric-normalization.md`
- Added a global numeric-input boundary rule:
  - integer and decimal user-entered values may remain strings at form/input edges
  - frontend must normalize before computation
  - backend must validate/normalize again before business logic
  - string-form numeric input must not leak into domain semantics
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-numeric-input-boundary-rule.md`
- Added a global field-validation wiring rule:
  - preserve field-keyed validation through API/BFF transport
  - wire it into actionable inline/section feedback on form surfaces
  - treat summary-only validation feedback as an anti-pattern when users are expected to correct fields
  - clear field-level validation feedback when the user repairs the relevant input
- Task report:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-global-field-validation-wiring-rule.md`
- Completed product authoring validation-feedback follow-up:
  - backend validation exceptions now preserve field-keyed error bags instead of flattening to one summary string
  - vendor product create/update server actions now preserve raw validation details for form rendering
  - create/edit product authoring now shows stronger inline and section-level feedback for backend-validated failures
  - temporary product-edit diagnostics were removed after root cause confirmation
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-validation-feedback-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-validation-feedback-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-validation-feedback-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-validation-feedback-cleanup.md`
- Refactored product authoring bootstrap direction:
  - documented the real edit-flow problem as layered async bootstrap choreography, not just the stale `Product::user` relation defect
  - established the product authoring bootstrap rule in invariants and behavior map
  - migrated the governed task from local stale-relation repair into a broader bootstrap refactor slice
- Completed the slice:
  - backend now exposes one category authoring-context contract and embeds it into edit payloads
  - vendor create/edit pages now resolve bootstrap data on the server and no longer use the old promise-handoff edit hydration path
  - focused backend bootstrap and existing product update tests both passed
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-bootstrap-refactor-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-bootstrap-refactor-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-bootstrap-refactor-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-bootstrap-refactor-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-bootstrap-refactor-cleanup.md`
- Product authoring runtime follow-up:
  - shared date-range trigger was moved off a fragile `data-[state=open]` utility path
  - stale `.next.stale.*` directories inside the vendor repo were identified as a Tailwind/Turbopack content-scan hazard because old generated class tokens can be re-ingested if left under repo root
  - local vendor image rendering needed explicit dev-only private-IP allowance because backend storage hosts resolve to loopback in local DNS
- Scope correction:
  - the hidden-error reveal rule is global across runtime surfaces, not vendor-only
  - the vendor runbook now carries only vendor-specific application of that global rule
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-product-authoring-runtime-regression-followup.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-hidden-error-reveal-rule-scope-correction.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-local-next-image-private-ip-note.md`

## 2026-03-15
- Implemented unified server-driven table rollout Chunk 3:
  - migrated `/products` onto the shared server-driven list shell
  - refined the shared shell to use draft-first filters with explicit submit
  - moved pagination controls to both top-right and bottom positions
  - widened backend product index filters to include `sku` and `status`
- Outcome:
  - products now share the canonical server-driven table path
  - the stronger backend-provided filter metadata direction is recorded for the next refinement pass
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk3-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk3-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk3-cleanup.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-filter-metadata-direction-note.md`

## 2026-03-15
- Added a vendor/admin UI consistency note:
  - preserve established design system and brand token usage when extending vendor/admin surfaces
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-design-consistency-note.md`

## 2026-03-15
- Implemented unified server-driven table rollout Chunk 1 and Chunk 2:
  - added a canonical server-driven vendor table shell
  - added shared skeleton feedback for both route load and pending table updates
  - migrated `/categories` away from the legacy client-owned table flow
- Outcome:
  - the reusable pattern is now proven on a real Spatie-backed list surface
  - the next migration target is `products`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk1-2-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk1-2-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-unified-server-datatable-chunk1-2-cleanup.md`

## 2026-03-15
- Implemented Chunk 6 of store onboarding rollout:
  - added backend admin users index with store readiness and store-type visibility
  - replaced the old `/users` identity-only page with an onboarding visibility surface
  - added a small reusable filter toolbar for current admin visibility needs
- Follow-up correction:
  - removed the temporary local `/api/admin/users` layer
  - re-anchored `/users` to a server-driven fetch flow after drift review
  - corrected shared dynamic table overflow so admin tables scroll within the viewport instead of expanding page width
- Outcome:
  - admin can now inspect store presence and onboarding readiness from `/users`
  - visibility work is complete without mixing in the later `/users` -> `consumers` rename
  - chunk 6 is runtime-closed
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk6-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk6-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk6-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk6-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk6-cleanup.md`

## 2026-03-15
- Implemented Chunk 5 of store onboarding rollout:
  - added superadmin onboarding-set management per store type
  - added vendor admin surface under `/vendors/onboarding`
  - corrected the vendor-to-backend admin path from `vendor/v1/...` to `vendor/...`
  - corrected backend update handling to account for the module subdomain route parameter
- Outcome:
  - onboarding defaults can now be curated explicitly per store type
  - admin changes are clearly future-store-only and do not mutate existing stores
  - chunk 5 is runtime-closed, not just statically verified
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk5-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk5-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk5-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk5-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk5-cleanup.md`

## 2026-03-15
- Implemented Chunk 4 of store onboarding rollout:
  - added runtime distinction between store existence and product-authoring readiness
  - added zero-category remediation route/state for legacy stores
  - updated guards so product authoring now requires assigned runtime categories
- Outcome:
  - zero-category legacy stores no longer enter product authoring as if they were ready
  - no-store, zero-category, and ready-store personas now resolve to different intended routes
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk4-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk4-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk4-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk4-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk4-cleanup.md`

## 2026-03-15
- Closed the remaining Chunk 3 runtime verification gap:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-verification.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-category-set-roadmap.md`
- Outcome:
  - Chunk 3 is now runtime-closed rather than only statically verified
  - the onboarding rollout can now move to Chunk 4 without carrying the earlier post-creation UX verification caveat
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-closeout.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-blocker-closure-verification.md`

## 2026-03-15
- Added a local-only vendor auth throttle bypass for verification personas and updated runtime guidance:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - repeated local persona-backed CLI/browser verification no longer has to fail on vendor auth throttling
  - the brain now records the local-only bypass rules and the one-time cache clear needed for stale pre-bypass limiter state
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-auth-throttle-bypass-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-auth-throttle-bypass-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-auth-throttle-bypass-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-auth-throttle-bypass-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-auth-throttle-bypass-cleanup.md`

## 2026-03-15
- Added deterministic vendor verification persona seeding to the actual backend data path:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - recurring vendor verification can now rely on seeded no-store and store-backed personas instead of accidental local data
  - the brain now records that migration state must be current before persona seeding is expected to work
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-seed-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-seed-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-seed-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-seed-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-seed-cleanup.md`

## 2026-03-15
- Added a backend Octane reload rule to the brain:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- Outcome:
  - future backend runtime verification should reload Octane workers after backend code changes instead of trusting stale local worker state
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-backend-octane-reload-note-implementation.md`

## 2026-03-15
- Added vendor verification persona strategy to the brain:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - the brain now defines the preferred seeded vendor persona set for recurring local verification
  - ephemeral test data is now explicitly treated as programmatic, scenario-specific, and cleanup-required
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-verification-personas-cleanup.md`

## 2026-03-15
- Added vendor browser-auth verification capability:
  - added `playwright` in `/Users/apache/techbizz/bazzarify-vendor/package.json`
  - added `/Users/apache/techbizz/bazzarify-vendor/scripts/vendor-browser-auth-check.ts`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - vendor verification now has both CLI-auth and browser-auth paths
  - the brain now explicitly distinguishes which class of issue each path should be used for
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-browser-auth-helper-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-browser-auth-helper-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-browser-auth-helper-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-browser-auth-helper-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-browser-auth-helper-cleanup.md`

## 2026-03-15
- Added a vendor CLI auth verification helper and documented when to use CLI vs browser session verification:
  - added `/Users/apache/techbizz/bazzarify-vendor/scripts/vendor-auth-session.ts`
  - updated `/Users/apache/techbizz/bazzarify-vendor/package.json`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - vendor tasks can now verify authenticated SSR/protected-route behavior from CLI without relying on browser login every time
  - the brain now explicitly separates CLI-auth verification from browser-auth verification by verification boundary
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-cli-auth-helper-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-cli-auth-helper-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-cli-auth-helper-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-cli-auth-helper-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-cli-auth-helper-cleanup.md`

## 2026-03-15
- Added vendor dev-login runbook guidance for authenticated local verification:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - future agents can rely on the development-only `Dev Login` button on `/login` when local vendor runtime verification requires an authenticated session
  - the brain now records that this path uses the real login/session flow rather than a fake token shortcut
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-dev-login-runbook-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-dev-login-runbook-implementation.md`

## 2026-03-15
- Implemented Chunk 3 of store onboarding rollout:
  - added a direct store-created success route for non-interrupted onboarding
  - preserved explicit interrupted-flow return intent after store creation
  - stopped collapsing no-`returnTo` store setup into a blind fallback redirect
- Outcome:
  - post-store-creation UX now distinguishes direct onboarding from interrupted protected flow recovery
  - vendors creating a store directly can see assigned categories and the next CTA instead of landing in a generic redirect
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk3-cleanup.md`

## 2026-03-15
- Corrected the store onboarding route contract after the initial chunk implementation left a doubled version segment in the backend vendor API route file:
  - updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/routes/v1/api.php`
  - updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/Tests/Feature/Store/StoreOnboardingCategorySetTest.php`
- Outcome:
  - vendor store type option loading now follows the canonical backend route-prefix contract
  - onboarding chunk verification now passes on the corrected route shape
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-route-followup-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-route-followup-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-route-followup-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-route-followup-verification.md`

## 2026-03-15
- Implemented store onboarding rollout Chunks 1 and 2:
  - backend now has `store_types`, onboarding-category-set models/migrations/seeders, and store creation snapshots onboarding categories into `store_categories`
  - vendor store setup now requires store type selection, previews starter categories, and uses the typed onboarding read endpoint
  - added backend feature coverage for typed store onboarding and store-category snapshot assignment
- Outcome:
  - new store creation can now bootstrap category entitlement instead of waiting for later manual sync
  - runtime product/category authority still remains `store_categories`
  - admin management surface is still deferred to later chunks
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-chunk1-2-cleanup.md`

## 2026-03-15
- Locked the store onboarding default-category questionnaire and defined a chunked rollout roadmap:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TEMPLATE-store-onboarding-default-category-set.md`
  - added `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-category-set-lock.md`
  - added `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-store-onboarding-category-set-roadmap.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/architecture-direction.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/product-purpose.md`
- Outcome:
  - onboarding-category decisions are now locked design input
  - rollout is split into explicit chunks with progress states
  - future work can advance incrementally while preserving the agreed onboarding policy

## 2026-03-15
- Added a discussion-style note for future agents:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md`
- Outcome:
  - when the user explicitly frames a turn as discussion, future agents should answer concisely for a senior-engineer audience
  - discussion turns should emphasize decisions, tradeoffs, and implementation consequences without layman-style exposition
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-discussion-style-note-implementation.md`

## 2026-03-13
- Tightened store-scoped product-authoring prerequisite and restored deterministic variant SKU payload generation:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
- Outcome:
  - store prerequisite now applies to store-scoped product authoring regardless of host
  - variant SKU is again derived deterministically from product SKU plus variant identity in the vendor payload path
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-store-guard-and-variant-sku-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-store-guard-and-variant-sku-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-store-guard-and-variant-sku-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-store-guard-and-variant-sku-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-store-guard-and-variant-sku-cleanup.md`

## 2026-03-13
- Added explicit commit discipline to the governed task lifecycle:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/CORE/TASK_LIFECYCLE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/CORE/CLEANUP_POLICY.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md`
- Outcome:
  - meaningful commits are now part of clean lifecycle completion when repository state supports a coherent slice
  - if commit is deferred, that deferral should be intentional and documented
  - git history is now treated explicitly as part of system evolution history
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-lifecycle-commit-discipline-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-lifecycle-commit-discipline-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-lifecycle-commit-discipline-cleanup.md`

## 2026-03-13
- Refactored vendor product authoring toward a shared orchestration controller:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useProductAuthoring.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productAuthoring.ts`
- Outcome:
  - create/update now share one vendor-side authoring controller surface
  - specification state is no longer split between create and edit-specific paths
  - UI composition now depends on a narrower authoring contract instead of broad hook internals
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-authoring-architecture-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-authoring-architecture-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-authoring-architecture-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-authoring-architecture-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-authoring-architecture-cleanup.md`

## 2026-03-13
- Clarified canonical remote-error classification rules after vendor feedback helper misuse treated envelope presence as potential failure:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/distilled/api-contracts-and-canonicalization.md`
- Outcome:
  - brain now explicitly distinguishes envelope presence from failure presence
  - future client helpers must classify remote failure by `metaData` values, not by `metaData` existence
  - vendor helper naming is now aligned with sad-path extraction intent
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-remote-error-contract-clarification-implementation.md`

## 2026-03-11
- Added vendor runtime recovery guidance for stale Next generated artifacts:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Outcome:
  - brain now explicitly treats `.next/` as disposable generated state when it blocks vendor verification
  - future agents should prefer regenerating route metadata with `bunx next typegen .` and may delete stale `.next/` output when needed
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-next-generated-cache-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-next-generated-cache-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-next-generated-cache-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-next-generated-cache-cleanup.md`

## 2026-03-10
- Strengthened brain standards around modularity and separation of concerns:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/CORE/ARCHITECTURE_CHECKLIST.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/architecture-direction.md`
- Outcome:
  - brain now explicitly prefers real module boundaries over folder-only modularity
  - brain now explicitly prefers framework-light core logic where practical
  - brain now explicitly guards against responsibility leakage across layers
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-modularity-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-modularity-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-modularity-cleanup.md`

## 2026-03-10
- Added explicit brain standards for code expression quality:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/product-purpose.md`
- Outcome:
  - brain now explicitly prefers strict typing, meaningful naming, and intention-revealing code
  - brain now explicitly rejects patch-only fixes that ignore long-term product direction
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-code-quality-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-code-quality-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-code-quality-cleanup.md`

## 2026-03-10
- Strengthened brain governance around engineering quality and documentation freshness:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/CORE/PLAN_POLICY.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/CORE/ARCHITECTURE_CHECKLIST.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md`
- Outcome:
  - brain now explicitly prefers battle-tested, industry-standard, minimal-effective solutions
  - brain now explicitly guards against over-engineering
  - brain now explicitly requires documentation refresh when tech behavior may have drifted
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-standards-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-standards-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-standards-cleanup.md`

## 2026-03-10
- Added living-direction memory notes for product purpose, architecture direction, engineering principles, and explicit brain self-update triggers:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/product-purpose.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/architecture-direction.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-direction-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-direction-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-brain-direction-cleanup.md`

## 2026-03-10
- Shifted mobile auth architecture toward a two-domain capability model (`public + private`) with auth-entry screens mounted inside the public shell:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/login.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/register.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/request-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/auth/verify-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/PublicAuthEntryBoundary.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/protectedNavigation.ts`
- Outcome:
  - auth-entry screens now live in the public shell under `/auth/*`
  - guest root no longer mounts the guest route group as primary capability ownership
  - authenticated users are redirected away from public auth-entry screens
  - protected intent handoff now lands on `/auth/login`
- Memory alignment:
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/route-domain-model.md`
  - updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-two-domain-auth-architecture-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-two-domain-auth-architecture-cleanup.md`

## 2026-03-10
- Normalized mobile auth-entry navigation to preserve public-shell back history:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/components/account/LoginFormHelperText.tsx`
- Outcome:
  - guest account landing now enters login/register with forward navigation (`push`) instead of destructive replacement
  - forgot-password helper now uses canonical current guest route path
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-entry-flow-cleanup.md`

## 2026-03-10
- Added route-domain clarification note to formalize the distinction between `public`, `guest`, and `private` mobile route ownership:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/route-domain-model.md`
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-route-domain-model-note-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-route-domain-model-note-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-route-domain-model-note-cleanup.md`

## 2026-03-10
- Re-owned mobile guest account tab entry under the public account route and tightened bootstrap/session cleanup behavior:
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/account.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/guestAccountIndex.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/GuestAccountLandingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/cartTask.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/boot/createAddressesTask.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/utils/hydrateCart.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/hydrateAddresses.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`
- Outcome:
  - guest account tab now stays inside the public tab domain instead of jumping into the guest stack
  - bootstrap resolves auth token once and only runs authenticated cart/address hydration when token is present
  - guest bootstrap explicitly clears user/cart/address state
  - session clear now also clears cart/address guest-sensitive atoms
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-guest-account-bootstrap-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-guest-account-bootstrap-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-guest-account-bootstrap-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-guest-account-bootstrap-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-guest-account-bootstrap-cleanup.md`

## 2026-03-09
- Implemented bounded mobile auth-domain ownership cleanup to reduce naive redirect behavior and align protected-entry flows with resolver-owned auth transitions:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/protectedNavigation.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/profile.tsx`
- Outcome:
  - auth redirect persistence now accepts protected destinations only
  - protected CTA escalation into guest login is centralized in one helper
  - logout uses canonical session clear authority
  - public account tab no longer relies on the public `/account` route as its primary navigation owner
- Task reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redirection-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redirection-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redirection-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redirection-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-mobile-auth-redirection-cleanup.md`

## 2026-02-22
- Added immutable documentation policy for diagnostic/architectural reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/INDEX/README.md`
  - Rule: never delete/overwrite existing reports in `MEMORY/behavioral-inconsistencies/`; evolve via versioned file or `Addendum`.
- Refreshed store-category-product ownership foundation diagnostic with full current-state evidence, single-authority policy design, migration-safe phased rollout, and runbook documentation (no implementation/code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-diagnostic-2026-02-22.md`
- Added store-category-product ownership foundation diagnostic report (no code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-diagnostic-2026-02-22.md`
- Added store ownership current-state diagnostic report (no code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-ownership-current-state-report-2026-02-22.md`
- Added store-category assignment current-state diagnostic (no code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-assignment-current-state-diagnostic-2026-02-22.md`
- Added implementation report documenting mobile account profile/header/settings navigation stabilization ownership and root-cause chain (documentation-only task, no code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-account-profile-settings-navigation-implementation-2026-02-22.md`

## 2026-02-18
- Removed dual-entry OAuth return semantics by aligning consumer OAuth return redirects to non-route AuthSession callback path:
  - `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/callback/route.ts`
  - `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/auth/redirect/route.ts`
  - Updated target URI from `bazzarify://guest/login` to `bazzarify://oauth-native-callback`.
- Verified mobile AuthSession callback URI remains aligned and non-route:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts`
- Runtime verification on Android shows OAuth return path observed as `/oauth-native-callback` and subsequent resolver-controlled transition to authenticated landing route.
- Updated memory invariants/anchors with cross-repo rule: OAuth return must be data-only transport and must not deep-link into expo-router auth screens.
- Implemented mobile OAuth callback redirect hardening to avoid expo-router screen-path ownership conflicts:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts`
  - Redirect URI now uses AuthSession `makeRedirectUri` with runtime app scheme and non-screen callback path.
  - OAuth token parsing now accepts either `result.params` or callback URL query params.
- Removed auth-status redirect authority from root index route:
  - `/Users/apache/techbizz/bazzarify-app/app/index.tsx`
- Updated legacy guest-prefix path classification to current split-tree route-group semantics:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- Added mobile dependency required for AuthSession redirect URI builder:
  - `/Users/apache/techbizz/bazzarify-app/package.json`
  - `/Users/apache/techbizz/bazzarify-app/bun.lock`
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-oauth-structural-auth-ownership-implementation-2026-02-18.md`

## 2026-02-17
- Implemented mobile AuthGuard route-scoped guest redirect to prevent profile preemption of account address-create navigation from cart/order flow:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Updated behavior anchors and auth invariants for guard segment-scoping rule.
- Added mobile auth-flow architecture report for profile flicker analysis and recommended migration target (root auth-resolution gate):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-auth-flow-architecture-profile-flicker.md`
- Updated memory anchors/invariants to classify current reactive guard model and record target direction.
- Implemented centralized mobile auth resolution gate (`unknown|authenticated|guest`) and refactored layout AuthGuard to use centralized status without per-focus storage reads/resets:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authStatusAtom.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Updated auth transitions to set centralized auth state before navigation on login/registration/logout flows:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/register.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- Added mobile navigation compatibility audit for route-name semantics:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-navigation-name-based-compatibility-audit.md`
- Moved post-login/profile navigation responsibility to root auth transition effect (after authenticated tree activation) and removed direct profile replace in auth handlers:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/guest/register.tsx`
- Added Expo Router routing structure compatibility report for auth-boundary ownership and race-risk analysis:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-routing-structure-compatibility-report.md`
- Added component-level auth dependency audit for split-tree readiness:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/component-auth-dependency-report.md`
- Replaced component-level auth storage checks with centralized runtime auth state in critical UI and protected action entry points:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/app/(tabs)/account/_layout.tsx`
- Restructured Expo Router into split guest/app root trees and removed auth-transition replace as primary control:
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/guest/**`
  - `/Users/apache/techbizz/bazzarify-app/app/(app)/(tabs)/**`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
- Replaced conditional `Stack.Screen` auth switching with conditional navigator trees (`AuthenticatedRoot` / `GuestRoot`) in app root layout:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`

## 2026-02-16
- Initialized workspace memory baseline in INIT MODE.
- Added behavior anchors for response envelope, auth authority, route namespaces, and communication paths.
- Added architecture invariants and drift-sensitive risk anchors.
- Added behavior map classification for auth, consumer, vendor, envelope, and communication graph scopes.
- Recorded baseline commits for consumer, vendor, api, mobile, infra, and local memory workspace status.
- Added behavioral inconsistency report for variant cart line duplication with root-cause trace and deterministic fix target:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/cart-line-identity-variant-duplication.md`
- Implemented canonical variant UUID extraction in cart merge lookup and added regression tests:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Cart.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CartMergeIdentityTest.php`
- Updated memory anchor for cart merge identity invariant across DTO shapes.
- Added container command runbook anchor for backend test/format execution via `docker compose ... exec frankenphp ...`.
- Added Bun command runbook anchor for `consumer` and `vendor` repositories.
- Extended Bun command runbook anchor to include `app` (`mobile`) repository.
- Added backend runtime note: core API runs on FrankenPHP Octane and requires containerized `php artisan octane:reload` after backend PHP/config changes.
- Documented delivery destination canonicalization gap and implementation-ready scope for follow-up fine-tuned task:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/delivery-destination-canonicalization-gap.md`
- Implemented canonical delivery destination normalization and dual persistence (operational relational + immutable snapshot):
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/DeliveryDestinationNormalizer.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Services/Order/Creator.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Models/OrderAddress.php`
- Added additive schema evolution for canonical destination fields:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/database/migrations/2026_02_17_001000_add_canonical_destination_columns_to_user_addresses_table.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/database/migrations/2026_02_17_001100_add_operational_destination_columns_to_order_addresses_table.php`
- Added delivery destination regression/unit tests:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/DeliveryDestinationNormalizerTest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/tests/Unit/Services/CreatorDeliveryDestinationPersistenceTest.php`
- Updated memory invariants for destination canonicalization and persistence-evolution policy.
- Documented mobile navigation inconsistency for address-create redirect to profile from cart/order flow with exact auth-guard branch trace:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/address-create-redirect-to-profile-from-cart-flow.md`
- Completed mobile structural auth ownership migration by removing non-root auth-domain redirects and enforcing auth-state-driven root tree transitions:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authGuard.tsx`
- Added completion report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-structural-auth-ownership-completion.md`
- Introduced centralized mobile auth-transition navigation authority via resolver component and mounted it globally after bootstrap readiness:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- Resolver now owns transition routes (`guest -> authenticated`, `authenticated -> guest`) with redirect-intent consumption fallback.
- Added authority report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/auth-transition-authority.md`
- Auth transition resolver made navigation lifecycle-safe by gating execution on root navigator readiness, queueing pending transitions, and suppressing same-path replaces:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- Added Android execution-trace diagnosis for auth bootstrap deadlock (instrumentation + timeline showing bootstrap not starting while authStatus remains unknown):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/auth-bootstrap-deadlock.md`
- Bootstrap deadlock resolved and routing ownership centralized in providers:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/components/AppLayout.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- Fixed guest tree nesting preventing root auth tree mount by flattening guest routes from `app/(guest)/guest/*` to `app/(guest)/*`.
- Separated bootstrap lifecycle from reactive providers to prevent repeated hydration by introducing a dedicated bootstrap provider and removing bootstrap execution from auth-reactive core providers.
- Added navigation lifecycle diagnosis for guest startup path oscillation after auth-tree split, including launch trace and resolver/root path ownership conflict:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/guest-root-path-oscillation-after-auth-tree-split.md`
- Restored canonical auth entry route contracts to stop guest startup path oscillation by adding explicit root index owner and updating resolver/guest literals to group-qualified paths.
- Fixed authenticated root stack mount target mismatch (`(app)` -> `(app)/(tabs)`) and forced root-stack header suppression to eliminate startup route warning and unexpected home header visibility:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- Added runtime verification report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/authenticated-root-mount-target-and-header-fix.md`
- Added formal root-cause report for mobile Google OAuth login instability covering callback path ownership, auth-vs-navigation divergence, and restart reconciliation behavior:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/google-oauth-login-instability-root-cause.md`

## 2026-02-18
- Added diagnostic report for OAuth callback route flicker showing router first-mount ownership vs delayed resolver transition ownership (no code changes):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/oauth-callback-router-mount-before-auth-ownership-2026-02-18.md`
- Implemented mobile auth transition route-hold to prevent first-paint router fallback before resolver ownership (no OAuth/resolver redirect logic changes):
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/atoms/authRouteHoldAtom.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/token.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/oauth-first-paint-neutralization-implementation-2026-02-18.md`
- Introduced Transport Boundary Rule to prevent raw transport-layer input (deep links/query params/headers/cookies/payloads) from directly mutating domain state; this targets recurrence of OAuth instability, TS2322-style transport-shape mismatches, and auth lifecycle race classes.
- Added transport normalization ownership anchor and behavioral inconsistency root-cause report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/transport-boundary-missing-root-cause.md`
- OAuth callback now passes through transport normalization adapter producing `AuthCompletionEvent` before mutating auth state.
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/oauth-transport-normalization-implementation-2026-02-18.md`
- Implemented capability-based route ownership in mobile: public routes always mounted, private routes authenticated-only, guest auth routes guest-only.
- Migrated route groups from `(app)` to `(public)` and introduced `(private)` ownership for account and checkout/payment-sensitive screens.
- Updated resolver guest landing to public home capability and kept resolver as sole auth-transition navigation authority.
- Locked vendor/admin host authority on vendor-shell admin capabilities:
  - `settings/store-onboarding` now rejects vendor-subdomain access at the page authority instead of relying on hidden navigation alone
  - recorded invariant that host-scoped admin capabilities must be enforced by the route/page, with nav visibility treated as advisory only
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/capability-based-access-implementation-2026-02-18.md`
- Added runtime stabilization addendum for post-capability migration regressions (bootstrap re-entry loop, profile hardware-back behavior, account header interaction semantics, settings route target correction, private cart child registration):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/mobile-navigation-stabilization-addendum-2026-02-18.md`
- Implemented Phase A store/category/product ownership foundation in backend (additive only, no enforcement):
  - Added migrations:
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/database/migrations/2026_02_22_120000_add_store_and_leaf_category_to_products_table.php`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2026_02_22_120100_create_store_categories_table.php`
  - Added and registered deterministic idempotent backfill command:
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Console/BackfillStoreCategoryProductFoundation.php`
    - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Providers/VendorServiceProvider.php`
  - Added implementation report:
    - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-implementation-2026-02-22.md`
  - Verification executed via containerized migrate/backfill/phpstan/pint and Octane reload; full test suite remains baseline-constrained by preset+memory failures.

## 2026-02-23
- Stabilized backend test execution and removed deterministic PHPUnit memory exhaustion:
  - Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/phpunit.xml` with test-only `memory_limit=1024M` and `XDEBUG_MODE=off`.
- Repaired additional real test regressions surfaced after memory stabilization (architecture/preset/controller contract/product update normalization/restore pipeline assertion) to achieve full green suite.
- Added runbook:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- Added diagnostic+implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/phpunit-memory-exhaustion-tests-2026-02-23.md`
- Verified final backend full suite command exits `0`:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp php artisan test -vvv`
  - Outcome: `80 passed, 3 skipped, 0 failed`.
- Implemented Store-Category-Product Phase 2 enforcement + vendor contract alignment (policy authority, vendor store scoping, assigned-category endpoint usage, admin category assignment endpoints, DTO ownership persistence fixes, auth-deny 403 envelope mapping).
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-2-enforcement-implementation-2026-02-23.md`
- Appended follow-up addendum to Phase 1 implementation record (history preserved, no overwrite):
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-foundation-implementation-2026-02-22.md`
- Updated memory anchors/invariants for enforced ownership behavior:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- Verification summary:
  - Backend tests PASS (`84 passed, 3 skipped`), phpstan PASS.
  - Backend pint has one pre-existing baseline issue (`Modules/OrderManagementServices/Order/Creator.php`).
  - Vendor build PASS; vendor lint command remains baseline-misconfigured (`next lint` resolves invalid project directory).
- Stabilized vendor lint pipeline and backend style gate after Phase 2:
  - Added follow-up report: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/vendor-lint-and-backend-pint-stabilization-2026-02-22.md`
  - Vendor updates: fixed lint command for Next 16 (`bunx eslint .`), aligned ESLint runtime/config compatibility, and resolved all blocking lint errors.
  - Backend update: fixed remaining Pint blocker in `Modules/OrderManagement/app/Services/Order/Creator.php`.
  - Verification: vendor (`lint`, `tsc`, `build`) PASS; backend (`pint --test`, `phpstan`, `artisan test -vvv`) PASS.
- Implemented Phase 3 SKU hard enforcement for store-owned products (deterministic allocator + store-scoped DB unique + request scoping + regression tests).
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-sku-hard-enforcement-implementation-2026-02-22.md`
- Updated memory anchors/invariants for product SKU ownership and allocation authority:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- Corrected Phase 3 SKU architecture from store-scoped to marketplace-global uniqueness.
- Added correction report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/store-category-product-ownership-phase-3-global-sku-correction-implementation-2026-02-22.md`
- Updated invariants/anchors to reflect global SKU ownership authority:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- Added diagnostic report for vendor no-store route guard gap and auth-layout hydration mismatch root cause:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/vendor-product-store-guard-and-auth-layout-hydration-diagnostic-2026-02-22.md`
- Scope: investigation only (no code changes).
- Implemented vendor frontend remediation for no-store route entry and cookie-banner hydration mismatch:
  - added server-only vendor store guard utility
  - applied guard to product create/edit route pages
  - converted cookie banner to mounted-gate render to avoid SSR/client divergence
- Added implementation report:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavioral-inconsistencies/vendor-store-guard-and-cookie-hydration-implementation-2026-02-22.md`
- Phase 3 SKU global uniqueness enforcement completed.
- Vendor no-store route-entry guard completed.
- Hydration-safe cookie banner behavior completed.

## 2026-03-11
- Implemented the next vendor product-flow stabilization slice across vendor and backend:
  - vendor no-store product-management entry now redirects into a dedicated store-required interruption flow with sanitized return intent
  - store setup submission path was separated from guest-registration-specific redirect assumptions
  - vendor variant create/update flow now uses stable draft keys for hydration, editing, and payload assembly instead of formatting-dependent string keys
  - edit flow now reloads category specifications during sub-child hydration
  - backend update request now validates `variants.*.sku` and update persistence rejects variant UUIDs that do not belong to the target product
- Added reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-plan.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-implementation.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-verification.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-vendor-product-flow-cleanup.md`
- Clarified backend PHP command execution rule in the brain:
  - canonical workspace-aware prefix is `dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp ...`
  - backend PHP verification should default to container execution, not host `php`
  - updated runbook: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- Resumed backend verification for vendor product-flow work via FrankenPHP container:
  - `ProductUpdateTest` PASS
  - `ProductUpdateValidationAdditionalTest` PASS
  - `ProductUpdateVariantContractTest` PASS
- Follow-up fixes from resumed verification:
  - corrected new backend test implementation detail in `ProductUpdateVariantContractTest`
  - fixed `ProductController` so strategy-thrown `ValidationException` returns HTTP 422 instead of HTTP 500
- Continued vendor product-flow refactor after the initial slice:
  - extracted shared product authoring utilities for category-context loading and multipart submission preparation
  - tightened frontend product validation schema with explicit variant shape
  - reduced duplicated orchestration between `useCreateProduct` and `useUpdateProduct`
- Added explicit vendor runtime verification guidance:
  - canonical vendor dev command is `bun dev --port 3001` from `/Users/apache/techbizz/bazzarify-vendor`
  - added runbook: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Implemented vendor product route-identity cleanup:
  - product route segment renamed from `[slug]` to `[uuid]`
  - shared vendor route typing and navigation now reflect UUID ownership for product routes
  - verification used `bun dev --port 3001`, `bunx next typegen .`, `bunx tsc --noEmit`, and targeted ESLint
- Completed Store Onboarding rollout Chunk 7:
  - added explicit admin bulk-apply preview/apply tooling for existing stores inside onboarding management
  - bulk apply is additive only and preserves existing store-specific category assignments
  - verified live backend preview/apply contracts and vendor admin runtime rendering
  - backend focused bulk-apply test still has an isolated bootstrap issue (`Target class [config] does not exist.`) and remains a separate follow-up
- Added deferred follow-up note for admin onboarding IA/UI cleanup:
  - onboarding management route should move out of `/vendors/onboarding` into a clearer admin/settings-owned space
  - onboarding category membership UI should become more compact and scanable rather than rendering long expanded lists
- Clarified UI component preference scope:
  - `shadcn` preference is vendor-repo specific and should not be treated as a global ecosystem rule
- Followed up on the onboarding bulk-apply backend test gap:
  - fixed Pest bootstrap path mismatch by including lowercase module `tests` globs
  - named vendor admin onboarding bulk-apply routes and aligned the focused test to `route(..., ['subdomain' => 'local-ne'])`
  - corrected the focused test to assert the actual POST success contract (`201`)
  - focused backend verification now passes:
    - `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T -e XDEBUG_MODE=off frankenphp php artisan test Modules/Vendor/tests/Feature/AdminStoreOnboardingBulkApplyTest.php --compact`
- Renamed the admin visibility surface from `/users` to `/consumers` in vendor:
  - updated route ownership, sidebar label, page title, and route-driven filter navigation
  - intentionally kept backend `auth/admin/users` fetch contract stable for this slice
- Added vendor-scoped `shadcn` MCP guidance:
  - future vendor/admin UI work can use the official `shadcn` MCP workflow when registry discovery or canonical component guidance is useful
  - Codex MCP configuration is recorded as a runbook note rather than a global governance rule
- Fixed an introduced onboarding IA/UI regression in vendor:
  - removed duplicate `Checkbox` import from `StoreOnboardingManagement.tsx`
  - vendor `next typegen`, `tsc`, and targeted ESLint returned to passing state apart from the existing baseline-browser-mapping warning
- Completed admin onboarding IA/UI cleanup in vendor:
  - moved onboarding management from `/vendors/onboarding` to `/settings/store-onboarding`
  - renamed the sidebar entry to `Store Onboarding`
  - replaced the long category checkbox wall with a compact searchable selector built from existing vendor `shadcn` primitives
  - browser verification passed for the new settings route under an authenticated session
- Completed deferred sidebar drawer behavior cleanup in vendor:
  - removed desktop sidebar width reservation from the shared sidebar primitive
  - kept the sidebar as an overlay/fixed container rather than a content-pushing layout participant
  - added desktop backdrop and collapsed edge trigger so the overlay remains discoverable and easy to reopen
  - verified the updated auth layout on a real authenticated vendor route after generated-state recovery
- Clarified backend/UI naming boundary for user actors:
  - backend keeps `users` as the canonical cross-role entity
  - vendor/admin UI can use narrower actor labels such as `Consumers` where the surface is intentionally scoped
- Completed admin user access roadmap Chunk 1:
  - locked access-matrix direction for `super-admin`, `admin`, and `vendor`
  - `super-admin` is the default global user-management authority
  - `vendor` is explicitly limited to transaction-scoped customer visibility
  - list surfaces should stay summary-first and load richer actor-specific detail on demand
- Added chunking-by-default policy to the brain:
  - large, cross-cutting, or hard-to-verify changes should be split into governed chunks by default
  - chunking is now explicitly tied to planning, verification, cleanup, and commit boundaries
- Strengthened commit-by-default discipline:
  - once a slice is lifecycle-complete and regression-clean, commit should happen by default unless there is an explicit reason to defer
- Added roadmap for admin user access redesign:
  - super-admin-scoped global user visibility
  - lightweight list surfaces
  - actor-specific detail pages
  - vendor should not have a global user directory
- Completed admin user access roadmap Chunk 2:
  - tightened backend global user-directory access to `super-admin`
  - added backend role-filter support on the summary list
  - constrained the vendor/admin `Consumers` surface to `consumer` rows
  - hid the `Consumers` navigation entry from lower actors and redirected non-`super-admin` actors away from the page
- Completed admin user access roadmap Chunk 3:
  - slimmed the backend admin user list to a summary-first contract
  - replaced store-onboarding-oriented consumer list columns with a search-first consumer review surface
  - kept the current empty `Consumers` state identified as a legacy role-data/backfill issue rather than a list-contract defect
- Completed admin user access roadmap Chunk 4:
  - added a dedicated super-admin-only backend user-detail contract
  - added read-only vendor detail routing from the summary list into a dedicated detail page
  - kept detail loading separate from the summary list payload and from the generic self-view user route
- Completed admin user access roadmap Chunk 5:
  - moved the platform-admin user surface from `consumers` to `users`
  - aligned sidebar naming and row navigation with canonical backend `users` ownership
  - kept vendor-facing navigation separate without reopening backend contracts
- Audited consumer-role data and assignment path:
  - current live dataset has `0` explicit consumer-role users and `51` roleless users
  - credential registration currently creates the user/token without assigning `consumer`
  - remediation will proceed as a chunked follow-up: forward assignment first, then legacy backfill
- Completed consumer-role remediation Chunk 2:
  - canonical credential registration now assigns the `consumer` role
  - focused backend coverage protects the forward registration path
  - historical roleless-user remediation remains deferred to backfill
- Completed consumer-role remediation Chunk 3:
  - added `auth:backfill-consumer-role` for eligible legacy roleless users
  - roleless users with stores are skipped as ambiguous instead of being auto-labeled
  - dry-run support and focused command tests now protect the historical remediation path
- Recorded deferred additive-role follow-up:
  - consumer-to-vendor upgrade should be analyzed as an additive capability path
  - likely friction exists today around vendor phone-based registration and existing-user conflict handling
- Completed consumer-role remediation Chunk 4:
  - dry-run preview confirmed `50` eligible legacy users and `1` skipped ambiguous store owner
  - live backfill assigned `consumer` to the eligible roleless users
  - post-backfill admin `users` API now returns explicit consumer-role rows
  - one roleless store owner remains as a separate targeted follow-up
- Analyzed additive consumer-to-vendor upgrade path:
  - current vendor signup/verify request validation rejects existing phone numbers
  - current vendor registration controller also rejects existing users by phone before additive role logic can run
  - a separate chunked roadmap is required for identity linking and additive `vendor` role upgrade
- Locked consumer-to-vendor upgrade entry policy:
  - authenticated consumer upgrade is the preferred path
  - guest vendor signup may upgrade an eligible existing user after phone OTP verification instead of failing as duplicate-account creation
  - user-facing messaging must explicitly describe vendor access as an upgrade of the existing account
- Completed consumer-to-vendor upgrade roadmap Chunk 3:
  - duplicate-phone rejection was moved out of vendor signup request validation and into backend eligibility logic
  - existing eligible consumers now upgrade to `consumer + vendor`
  - existing vendors and non-consumer identities are rejected explicitly for now
  - vendor success messaging now surfaces the backend upgrade-vs-create distinction
- Opened consumer-to-vendor upgrade roadmap Chunk 4:
  - backend behavior is proven by focused tests
  - full live browser verification is still constrained by the local verification provider binding used for vendor signup
- Closed the initial consumer-to-vendor upgrade roadmap:
  - backend additive upgrade flow is in place
  - existing-vendor rejection currently happens at verify-signup rather than before OTP
  - earlier duplicate-phone rejection for existing vendors is deferred as a UX follow-up, not a correctness blocker
- Opened unified server-driven data table work:
  - vendor currently has multiple divergent table paths (`DataTable`, `DynamicTable`, `CoreDataTable`, page-specific wrappers)
  - categories/products already have Spatie Query Builder-compatible paginated backend lists
  - orders are partially aligned in backend but still client-driven in vendor
  - users need backend pagination/query-builder normalization before they fully match the desired reusable server-driven pattern
- Completed unified server-driven data table Chunk 4:
  - orders now use the canonical server-driven table path with route-level skeleton feedback
  - shared table filters now support calendar-based date-range selection instead of raw text date inputs
  - order date filters are constrained to a maximum one-month range at the reusable UI layer
  - authenticated runtime checks passed for `/orders`
- Completed unified server-driven data table Chunk 5:
  - backend admin users list now uses paginated Query Builder filtering
  - `/users` now uses the canonical server-driven table path with backend-owned filters
  - users filtering is limited to real backend-supported dimensions: search, role, store presence, and store readiness
- Completed unified server-driven data table Chunk 6 cleanup:
  - removed truly unused legacy table artifacts and obsolete page-specific wrappers
  - removed the last legacy `DataTable` path after deleting the unused `/categories/create` route that was keeping it alive
  - kept `DynamicTable` because it still underpins the canonical server-driven shell and other live surfaces
  - shared button interaction feedback was strengthened as the final UI polish slice for the rollout
- Recorded vendor sidebar preference:
  - desktop sidebar default-open state is intentionally `false`
- Refined vendor design-token guidance:
  - shared vendor/admin surfaces should use brand treatment for primary CTAs
  - utility controls should remain visually secondary
- Opened the server-driven table filter-metadata follow-up:
  - backend should become the source of truth for reusable list filter metadata, not only allowed filter keys
  - categories, products, orders, and users should stop hardcoding page-local filter definitions in vendor
  - sliders are explicitly included in this follow-up because their list surface is still outside the canonical server-driven table path
- Completed the server-driven table filter-metadata and slider follow-up:
  - live list payloads for categories, products, orders, users, and sliders now expose backend-owned server-table metadata
  - vendor shared lists now consume backend-provided filter/search metadata instead of page-local filter definition arrays
  - list URL query params now use backend-aligned `filter[...]` keys directly
  - sliders were migrated onto the canonical server-driven table route and the old client-managed slider index stack was removed
  - follow-up verification later completed:
    - `next typegen` passed in vendor
    - focused backend tests for admin users and sliders passed
    - `octane:reload` completed
    - backend admin-user search was corrected to use `like` outside PostgreSQL-backed environments after focused verification exposed the `ilike` portability bug
- Closed a repeated server/client boundary regression:
  - server route components must not pass table column configs containing `render` functions into client `ServerDataTable`
  - when a table needs interactive/render-function columns, the table composition should live in a dedicated client wrapper component
  - slider list now follows that pattern through a client `SlidersServerTable` wrapper instead of constructing renderable columns in the server page
- Opened store-scoped product and order authority cleanup:
  - product authority is already partly store-scoped, but `user_uuid` still behaves like a pseudo-owner field
  - order item authority is still vendor-user based rather than store-snapshotted
  - direction is to make store the canonical business authority while preserving explicit user audit fields for creation/update history
- Recovered backend dev mode during store-scoped product/order authority work:
  - restored bind-mounted backend source in `docker-compose-dev.yaml` after the temporary image-only compose experiment blocked normal iteration
  - restored the original backend `Dockerfile` and `dev.Dockerfile` workflow shape, then kept only the runtime changes needed to stabilize the local service
  - restored `.dockerignore` and `tests/Pest.php` to their normal mount-based assumptions
  - final dev-service adjustments are:
    - `frankenphp` bind host `0.0.0.0`
    - array-form Octane entrypoint without `composer install`
    - service `mem_limit` raised to `1536m`
    - dev PHP `memory_limit` raised to `512M`
    - Xdebug disabled by default with trigger-based start
  - stable backend test fallback in this Desktop environment is `docker compose ... run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan ...'`
  - with that fallback, the blocked focused product/order tests resumed and passed after one real code fix (`ProductStatus` import in `ProductController`)
- Completed the product-side slice of store-scoped product/order authority cleanup:
  - products now use explicit audit fields instead of direct user pseudo-ownership
  - `store_uuid` remains the canonical product authority boundary
  - vendor product payloads/types now expose `createdBy` / `updatedBy`
  - order creation still uses a transitional bridge: vendor authority resolves from store owner first, then product creator fallback
  - full order-item store authority remains the next chunk, not part of this completed product-side slice
- Completed the order-item authority slice of store-scoped product/order authority cleanup:
  - `order_items.user_uuid` is being replaced by explicit `created_by_user_uuid` audit plus `store_uuid` authority snapshot
  - vendor order index/show/policy checks now resolve through store-owned items instead of direct vendor-user ownership
  - focused backend verification passed for:
    - product store ownership enforcement
    - creator destination persistence
    - mixed-store order visibility and item filtering
  - the long-lived FrankenPHP service is still unreliable for `octane:reload` in this Desktop environment, so final verification remained anchored on one-off `docker compose ... run --rm ... php artisan test ...` commands
- Refined order-management UX around the new authority model:
  - vendor whole-order status mutation is now forbidden; only super-admin may update platform order status
  - vendor order list now shows store-authorized item counts rather than platform-wide item counts
  - vendor order detail now labels and summarizes the vendor’s visible item slice instead of implying full-order control
  - super-admin retains the full-order status action surface and full-order totals
- Added the first item-scoped vendor processing workflow:
  - vendors can now ship or cancel only their own remaining order-item quantity
  - aggregate order status is projected from item fulfillment state (`partially_shipped`, `shipped`, `canceled`) instead of direct vendor whole-order mutation
  - vendor order detail exposes item-level actions while whole-order status remains platform-admin controlled
  - focused backend verification passed for:
    - item fulfillment authorization and aggregate status projection
    - vendor order store scoping
    - whole-order status history authorization
- Analyzed inventory foundations and locked the next direction:
  - stock data exists mainly on product variants (`stock`, `available`) but is not governed through a real reservation lifecycle
  - cart increment/decrement and order creation currently do not enforce or mutate inventory
  - no reservation ledger/hold exists yet, so oversell prevention is not systemic
  - the chosen next model is reservation first, then fulfillment/cancel reconciliation
- Extended the inventory direction with an explicit state-machine requirement:
  - reservation and fulfillment should be modeled as state charts, not inferred from scattered booleans and quantity heuristics
  - the inventory roadmap now calls for defining reservation and fulfillment states before implementation
  - this extension was informed by Jake Bennett's Laracon US 2023 `State Machines` talk and supporting summary material
- Implemented inventory Chunk 1 foundation:
  - added a dedicated `inventory_reservations` table/model with explicit reservation states
  - canonical reservation semantics now live alongside order/product domains instead of being implied by raw stock alone
  - variants now expose canonical reserved-quantity and available-to-sell calculations for future checkout/reservation enforcement
  - focused backend verification passed for the new reservation semantics and existing item-fulfillment behavior
- 2026-03-18: Added inventory reservation-at-order-creation behavior so order placement now reserves concrete variant stock atomically and rejects oversell before the order commits.
- 2026-03-18: Added inventory reservation reconciliation so vendor ship/cancel remaining actions now consume or release linked reservations atomically with order-item fulfillment updates.
- 2026-03-18: Added cart and checkout inventory availability prechecks so add/increment and place-order now return normalized stock errors that the consumer app proxy can surface without duplicating stock policy.
- 2026-03-18: Reflected inventory behavior into the Expo consumer app by exposing variant available-to-sell, disabling unsellable product actions, surfacing real stock failures in cart/checkout, and removing optimistic checkout success.
- 2026-03-18: Added cart-row inventory snapshot alignment across backend, consumer proxy, and Expo app so cart responses now carry `available_to_sell` / `max_quantity` / `can_increment`, and the app disables invalid increment actions before request.
- 2026-03-18: Added early inventory visibility on consumer product cards by projecting compact product-level stock summary (`available_to_sell`, `can_purchase`, `low_stock`) through backend summaries, the consumer proxy, and Expo card components.
- 2026-03-18: Aligned checkout and payment summaries with the existing backend cart inventory contract so unavailable cart lines now block continuation and low-stock warnings remain visible through the final pre-order surfaces.
- 2026-03-22: Fixed product edit hydration after the ownership cleanup by replacing the stale `Product::user` eager load with explicit `createdBy` and `updatedBy` relations in the edit controller.
- 2026-03-22: Closed the missing category creation gap after the category sellability/browse rollout. Backend now has an admin-only category `store()` contract with server-derived tree fields and focused tests; vendor now has a real `/categories/create` surface with parent selection, attribute/specification attachment, sellability feedback, and field-keyed validation.
- 2026-03-22: Fixed vendor order list schema parsing (`OrderListItemSchema`) and standardized explicit back-to-list navigation across the main non-list pages in categories, products, orders, and sliders using a shared back-link component.
- 2026-03-22: Corrected slider delete semantics to match soft-delete backend behavior. Vendor slider delete now says `Move to Trash`, returns deterministically to `/sliders`, and the brain now carries a global rule that soft-delete models should not be labeled as irreversible deletion.
- 2026-03-22: Fixed `/orders` list contract drift. Vendor order list schema no longer expects detail-only fields like `items`, backend order index now selects the summary fields the list UI actually renders, and the order-list rule is explicit: list payloads stay summary-shaped, detail payloads stay separate.
- 2026-03-22: Fixed consumer home/vendor category feeds after a backend copy/paste regression. `HomeService` and `VendorService` were querying `Category` while eager-loading product-only relations; both now use category images correctly, and focused tests cover both category-feed paths.
- 2026-03-22: Fixed root-category browse transport after the category browse rollout. Backend already returned `browse.child_categories` correctly, but the consumer proxy and Expo app shared recursive category schema rejected `parent: null` for root nodes. Making `CategoryRecursiveWithImageSchema.parent` nullable restored the `Men's Fashion` style root-category child rail on the app path.
- 2026-03-22: Fixed the remaining vendor `/orders` schema failure by removing `shipping_information` from the backend order index select. The bug was not missing data in vendor; it was a strict list schema being fed a detail-only field. The list/detail contract rule is reinforced: fix backend list selection before weakening the client summary schema.
- 2026-03-30: Added a global diagnostic-logging rule and runbook. User-facing errors may stay generic, but developer-facing logs must identify the boundary, contract/schema, failing path, expected vs received shape, and compact payload/request context. Production-grade open-source log aggregation remains a deferred backlog item.
- 2026-03-30: Fixed the remaining `/orders` schema failure for the `super-admin` path. The backend summary payload legitimately returned `visible_item_quantity: null`, but the vendor order list schema only allowed numbers. The order-list transport schema now reflects actor-dependent nullability instead of assuming the vendor-only shape.
- 2026-03-30: Closed the product CSV bulk import rollout. Runtime verification now covers the ready vendor import surface and the super-admin target-store surface on `/products/import`, queue-backed progress is part of the local dev stack, and a residual note is recorded that the seeded verification persona names have drifted from the current readiness semantics even though the feature behavior is correct.
- 2026-03-30: Wired the production queue path for CSV bulk import. Production compose now forces backend queue execution through Redis by default and runs a dedicated `queue-worker` service, so async import processing no longer depends on the baked backend `.env` fallback of `sync`.
- 2026-03-30: Reworked mobile search history to be backend-owned instead of app-owned. Consumer backend now persists recent searches in Redis, anonymous actor ids are minted by backend and only replayed by the app through the consumer proxy, authenticated users get separate user-scoped history, and the shared Expo product card was visually consolidated so search/category grids stop drifting between duplicate card implementations.
- 2026-03-30: Corrected a repeated mobile product-detail contract drift after the product ownership cleanup. `product.user_uuid` is no longer guaranteed in backend consumer payloads, so the consumer proxy and Expo product schemas were both relaxed to optional instead of repeatedly failing at the proxy parse boundary with the same stale field assumption.
- 2026-03-30: Corrected a hidden mobile product-detail failure mode at the shared app fetch boundary. The Expo app was allowing envelope-shaped consumer errors to bypass explicit failure classification and degrade into blank/loader states, so the shared fetch helper now fails fast on canonical envelope errors, unwraps successful consumer envelopes before payload parsing, and the generic fetch error surface is now visibly rendered instead of white text on a white background.
- 2026-03-30: Strengthened the shared mobile fetch boundary with structured developer diagnostics. Transport, envelope, and schema failures now log through one stable `[fetch-boundary]` marker with endpoint, failure stage, status, and detail context so generic user-facing fallback does not hide the real cause from app logs.
- 2026-03-30: Corrected another mobile product-detail contract drift after the new shared diagnostics exposed it. The Expo app had tightened variant detail parsing to require `available_to_sell`, but the actual consumer product-detail contract still omits that field on variants, so the app schema was relaxed back to the real consumer boundary instead of assuming backend inventory projection had already propagated there.
- 2026-03-30: Added a focused backlog note for mobile product-detail variant availability. The desired future slice is to project `variant.available_to_sell` through the consumer product-detail contract first, then tighten the mobile schema again and render backend-backed variant stock confidently on the detail screen.
- 2026-04-09: Added a focused backlog note for vendor product-import low-memory risk. The current `/products/import` page bootstrap is bounded, but the backend validator and processor still hold full CSV/import-row structures in memory and eagerly prepare ZIP archive indexes, so the likely future efficiency slice belongs in the backend import pipeline rather than the vendor page shell.
- 2026-04-09: Added a focused backlog note for admin per-store category management. Store onboarding now cleanly owns store-type defaults and additive bulk apply for existing stores, but there is still no dedicated admin flow for curating runtime `store_categories` on one specific store when that store should intentionally diverge from its type default.
- 2026-04-09: Completed mobile product-detail variant availability projection. Backend consumer product detail now projects variant `available_to_sell`, consumer and Expo schemas align to that canonical field, and Expo product detail no longer relies on optional-field fallback logic for selected variant availability.
