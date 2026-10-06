# Order response isolation — implementation audit

Date: 2026-10-05. Mode: ANALYZE_ONLY → PLAN_ONLY. Author role: Sol audit/planning.
Outcome: intended architecture is largely implemented; reproduced output/action defects and incomplete proof/delivery closure remain. No application source was edited. Corrections are C1–C4 in section 11 of the existing plan; no parallel plan was created.

## Problem statement and authority

The user requested inspection of Luna's implementation and a Brain correction handoff, explicitly excluding application edits by Sol. Read the kernel, mode templates, source of truth, architecture/backend/vendor maps, contract skill, residue checklist, backend runtime/test and Git promotion runbooks. Expanded to Consumer/mobile callers for parity. Current fetched refs and dirty work resolve task authority; the memory baseline is historical.

## Confirmed facts and current refs

Brain was clean at fce83f25dd0087b173f334e4ac0f4bc2cc6a93c8, one commit behind origin/main. Ordinary fast-forward to the canonical plan commit 887eb8a46726a30cf41e862545dce21f7125e8ae completed before Brain edits; no new commit was made.

Backend feature codex/order-response-isolation-backend is based at d943f42f74423cd4642da26a22dab43e197ce230, equal to local/tracking tenant-store-commerce-operations/main. Seven tracked files are modified; OrderResponseProjector.php is untracked. Local/tracking release remains 63932f6a6fb42a91a3114e030a921b2a87b36aa1; its tree equals the story base.

Vendor feature codex/order-response-isolation-vendor is based at 28e143d943c635520908422bd8e251ad4061e5e5, equal to local/tracking commerce story. Eight tracked files are modified; tests/order-management/orderResponseContract.test.ts is untracked. Local/tracking release remains 145883157e4de78ae1d55e1e78de64e829df612b. Its story base is eight commits ahead of release, changing 34 files with store-assignment/refund/delivery prerequisites. This is a delivery dependency, not permission to promote them. No response-isolation story exists yet.

Consumer and mobile are clean at matching release/tracking refs 06d058b3ecdc9b23a59bd2dec2b971437d465088 and af7a97215777711080ff85a7485a61fffdeaabc6. Infra source is untouched. Runtime commands used infra's declared development Compose and both env files.

## Accepted implementation and preservation boundaries

OrderAccess remains authoritative. Scoped list/detail use an explicit projector/discriminator and effective store intersection, with batched list sums and minor-unit detail accumulation. Allocation/receipt responses omit scoped aggregate payment state. Delivery projections reject corrupt foreign-store links. Vendor actions validate envelopes; operational schemas are strict and distinct from consumed cart contracts. Current tests preserve scoped reads, several denial cases, tenant switching, refund/receipt/delivery idempotency and platform status behavior.

No new authorization framework, migration, accounting rewrite or payment-provider integration was found. Store authority, immutable product-author provenance, original allocation history, buyer privacy and COD-only operation must remain unchanged.

## Findings and root causes

### F1 — arbitrary scalar snapshot keys still escape the nested allowlist

OrderResponseProjector.php:278 copies every scalar/null variant key; orderSchema.ts:136 accepts an open scalar record/list. ItemsSnapshotData currently emits uuid/name/sku; the current OrderItemFactory additionally emits explicit uuid/color/size fixture data.

A read-only reflection probe of the actual PHP method retained internal_reference = AUDIT_PRIVATE_SCALAR. A Bun probe of the actual nested schema accepted it. This proves a gap for expanded/contaminated stored snapshots; it does not claim normal checkout currently writes that private field. C1 requires a finite producer-grounded named allowlist and negative test.

### F2 — coordinate strings break producer/consumer parity

shippingInformation() returns general string values before its numeric-coordinate branch. Actual reflection output for latitude "27.7" and longitude "85.3" remained strings. ShippingInformationSchema rejected that object and accepted its numeric counterpart. Current normalized checkout produces floats, but the projector's supported stored snapshot branch can emit the mismatch. C1 normalizes output without changing destination business rules.

### F3 — null success responses produce blank feedback

A Bun probe with mocked transport called actual actionGetOrder with an otherwise valid shared envelope, metadata error "" and payload null. Result: {"error":""}. A payload {"order":null} produced the same result. The branch recognizes emptiness but returns the empty metadata string. Current contract tests do not exercise actions. C1 requires usable fallback and direct failure-path tests.

### F4 — original acceptance proof remains incomplete

The main A/B fixture uses visible quantity one, integer money and zero parent fee; parent/line/allocation arithmetic is inconsistent. No one fixture proves A+A2+B together. Added tenant-admin/sales-manager assertions primarily cover list; operator noninterference changes hidden item data only. A/B noninterference changes an allocation and tracking reference, without hidden refunds/events. Nested exact-key proof covers only some leaves.

Existing refund tests already cover several decisions and buyer evidence omissions and must be reused. Still missing are the explicit fee/decimal/list-detail proof, full hidden refund/delivery noninterference, recursive forbidden fields, full-authority receipt branch and the complete actor detail matrix in C2. Passing totals do not close these named requirements.

### F5 — multi-store wording, attribution and residue remain

Show.tsx/OrdersServerTable.tsx describe scoped data as “your store” despite multiple authorized stores. Allocation amounts lack visible store labels. ItemCell enumerates snapshot identifiers as generic options.

New OrderBuyerSummarySchema and StoreOrderAllocationSchema exports have no external callers. TOrderShowPayloadSchema lost its active import and remains in declarations/comments; the touched list wrapper also exports an unconsumed payload type. C3 requires bounded cleanup and meaningful presentation, preserving consumed cart contracts and avoiding unrelated baseline files.

### F6 — required runtime evidence and delivery are incomplete

Earlier worker-reported Browser observations used a single-store QA order. Task implementation/verification reports and a persisted sanitized live actor matrix were not found in Brain. This audit did not repeat Browser or substitute conversation claims for mixed-store proof. C4 requires the actual mixed fixture/response/client-props check and paired Phase 5 evidence.

Feature edits remain uncommitted; no unauthorized new app delivery was found. The dedicated story destination and vendor prerequisites needed explicit execution guidance; section 11 provides it.

## Independently rerun verification

- FrankenPHP: php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/BuyerTenantPayloadIsolationTest.php --compact: **35 passed / 455 assertions**. Includes refund/receipt/delivery/status/history, Consumer checkout/order/tracking and buyer isolation.
- FrankenPHP: vendor/bin/phpstan analyse --memory-limit=512M --no-progress: **no errors**.
- Vendor bun test: **35 passed / 112 expectations**.
- Vendor bunx tsc --noEmit --incremental false --pretty false: **passed**.
- Stricter unused-local/parameter scan: exited 2 on untouched editor/core/marketing/order-hook baseline paths; no diagnostics on implementation-touched paths. Not a globally passing check.
- Backend/vendor git diff --check: **passed**.
- Read-only PHP/Bun probes reproduced F1/F2; a Bun mocked-transport action probe reproduced F3.

This audit did not rerun Pint, touched lint/format, worker reload, Browser or native checks. Keep prior worker claims separate; the correction worker must finish final checks. Probes created no source files and changed no development/customer records. Regression tests used the configured test environment.

## Caller/side-effect audit

Consumer src/app/api/v1/consumers/orders/route.ts and orders/[order]/tracking/route.ts use the Consumer Axios base and separate payload schemas. Mobile modules/order/actions/actionGetOrders.ts and actionGetOrderTracking.ts request module "consumers" routes and use their own schemas. No scoped order-management receipt/delivery caller was found in these buyer sources. Fresh backend Consumer suites pass. No native run is claimed for unchanged buyer code.

## Assumptions, strategy and Brain delivery

Do not classify untouched unused diagnostics as implementation defects. Do not infer a normal production disclosure from the synthetic F1 probe or live HTTP proof from controller tests. Execute the bounded C1–C4 closure in the existing plan and preserve already-correct work.

Brain-only deliverables: this analysis, corrected existing plan/worker prompt and Active Context. No app edits, fixture creation/cleanup, app commits, story creation/merge or release promotion occurred in this audit. Brain changes are uncommitted pending user sign-off. Paired implementation/verification reports are Luna's required Phase 5 evidence; final cleanup/commits/reconciliation remain gated.

## Independent post-handoff audit — 2026-10-06

Mode: ANALYZE_ONLY → PLAN_ONLY; application edits prohibited by the user's established auditor/worker split. This audit inspects Luna's existing dirty C1–C4 implementation and corrects the existing Brain handoff only. The earlier “C1–C4 complete” claim is superseded by the remaining bounded closure below. The original dated findings above describe the pre-correction state, not the current implementation.

### Accepted work and current refs

The core plan is followed: existing `OrderAccess` is reused, list aggregates remain database-side, scoped detail children are queried/allowlisted, original allocations/fees are preserved, cash/delivery responses are narrowed, client detail/list schemas are strict/discriminated, and multi-store attribution/action boundaries are implemented. No replacement tenancy framework, database migration or buyer contract rewrite was found.

Fresh status/HEAD and live `git ls-remote origin` reconcile backend `codex/order-response-isolation-backend`/commerce story at `d943f42f74423cd4642da26a22dab43e197ce230`, release `63932f6a6fb42a91a3114e030a921b2a87b36aa1`; Vendor feature/story at `28e143d943c635520908422bd8e251ad4061e5e5`, release `145883157e4de78ae1d55e1e78de64e829df612b`. Both task features remain dirty/uncommitted; no response-isolation story exists remotely. Existing application edits are preserved. No commit/push/merge/promotion occurred.

### A1 [P2] — malformed destination and variant leaves still violate strict parity (C1)

`OrderResponseProjector.php:264–270` converts numeric coordinate strings before the string branch, closing the original valid-numeric-string finding. However, malformed coordinate strings fall through into the general string branch, and numeric overflow is not checked for finiteness. Read-only FrankenPHP reflection probes of the actual projector returned:

```text
valid_coordinates: {latitude: 27.7172, longitude: 85.324}
malformed_coordinates: {latitude: 'north', longitude: 'east'}
overflow_coordinate: {latitude: INF}
```

Actual Vendor `ShippingInformationSchema.safeParse` rejects the latter two. `INF` also cannot be encoded as an ordinary JSON number. This is a reproducible output/consumer mismatch in the explicitly planned malformed coordinate branch, not a claim that normal checkout writes those values.

`variantAttributes():295–304` now has a finite key allowlist, closing original arbitrary-key passthrough. Its `is_scalar()` value branch still emits false/numeric values for string fields and unvalidated UUID strings. Actual projector output `{uuid:'invalid-uuid', name:false, sku:123, size:42}` was rejected by `OrderResponseSchema` at each corresponding nested path. The current normal producer/factory emit strings; the explicit typed projection boundary should emit only those supported string/null types and omit malformed leaves. D1 in the existing plan defines exact finite/null/omitted output without weakening schemas or mutating snapshots.

### A2 [P2] — fixture consistency and named proof gaps remain (C2)

The new test has valid decimal/quantity/original-allocation arithmetic and proves A/A2/B reads, tenant admin/sales-manager details, refund evidence gating and hidden event/refund/allocation/item noninterference. It is meaningful progress, not a discarded implementation.

However `OrderResponseIsolationTest.php:274–276` passes collection A to refund B, so refund B's collection points to a different allocation/store. The fixture creates returned refunds while allocations remain pending, omits item refund-policy snapshots and leaves returned quantity/ledger effects unset. `OrderPaymentCoordinator` marks successfully collected allocations collected; `ItemRefundCoordinator::assertRequestable()` requires collected COD plus the policy snapshot, and returned refunds require the same allocation's succeeded collection plus corresponding refunded quantities/ledger rows. These initial conditions are not currently asserted. Fix the fixture, not domain/accounting code.

The same three-store test invokes buyer/platform detail but not their list. It changes hidden delivery tracking/events but never mutates `DeliveryUnitItem` quantities/progress. Exact nested keys/negative schema fixtures are incomplete at buyer/destination/store/delivery-item/refund leaves; action tests exercise only detail success/errors/malformed response and a null list payload. D2 enumerates the remaining named list/negative/action/delivery-item assertions and reuses the existing test files/helpers.

### A3 — evidence claims need bounded correction (C4)

`phpstan.neon.dist` contains only `config` and `database` under `paths`. The worker's default 20-file success does not demonstrate application `Modules` coverage. This audit ran PHPStan with all five changed application files explicitly and it passes; no application repair or global configuration expansion is required. Keep those explicit paths in worker revalidation/evidence.

The paired reports existed and documented worker-reported mixed-store authenticated HTTP/Browser proof. At audit time those browser sessions had not been repeated. The follow-on D1–D3 closure later refreshed the platform mixed-order leaf/detail path and corrected the Browser report's “two scoped rows” wording to one order row with two visible lines. The current acceptance/Gate status is recorded in the paired verification report; this analysis finding is historical.

### Fresh independent verification

- Infra-root declared Compose command with both env files: `php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/BuyerTenantPayloadIsolationTest.php`: **37 passed / 554 assertions**.
- Vendor complete `bun test`: **39 passed / 122 expectations** across 13 files; focused order action/schema tests **8/17**. Existing mocks did not break the complete suite.
- Vendor `bunx tsc --noEmit --incremental false`: passed.
- FrankenPHP `vendor/bin/phpstan analyse --memory-limit=512M --no-progress` with explicit paths to `OrderResponseProjector.php` and the four changed controllers: **no errors**.
- Backend `git diff --check`: passed. Prior changed-path Pint, touched lint/format and strict-unused results remain worker evidence; final worker reruns affected checks after corrections.
- Read-only reflection and Bun `safeParse` probes reproduce A1. Probes changed no source files or QA records. Tests ran inside the existing test runtime.

### Handoff and limits

The existing plan section 11 has **Post-handoff audit closure — Luna (2026-10-06)**, D1–D3 and its historical worker prompt. D1–D3 are independently accepted. The final audit below records subsequent Gate approval and bounded cleanup; do not repeat C1–C4/D1–D3, create another QA order or promote releases. Preserve accepted scope/accounting/mutation/buyer/multi-store work and dirty feature sources. Brain changes remain uncommitted; feature/story/release delivery retains its separate approval gates.

## Final audit against the original plan — 2026-10-06

The user requested a full original-plan audit, authorized report wording corrections, and approved the Verification Gate. Sections 4–8 and C1–C4/D1–D3 are covered by the named implementation and evidence matrix in the verification report. No blocking application defect or further worker correction slice was found. Backend/vendor refs were reconciled from their own roots; feature sources remain dirty on their recorded bases and release refs remain unchanged.

The independent checks on this unchanged application source passed: backend 37 tests / 635 assertions, Vendor 43 tests / 161 expectations, TypeScript, six explicit Module application PHPStan paths, touched lint/format/residue, and mixed-store platform Browser replay without warning/error logs. Exact ten-file containerized Pint `--test` also passed during the final audit. Whole-project strict unused checks retain their untouched baseline failure boundary; prior tenant actor HTTP/Browser proof is accepted historical evidence, not claimed as freshly rerun.

Report corrections include the actual combined B/A2 mutation phase (not independently named stages), nine Vendor application paths plus two tests, the omitted `OrderAccess` inventory entry, shared buyer-list ownership correction versus unchanged Consumer/mobile callers, and current approved Gate status. Application code was not edited during this audit.

After approval, one guarded local DB transaction physically removed the recorded synthetic order and its dependent rows plus the exact temporary buyer PAT. All fixture/dependent/token residue was zero; before/after hashes and counts for other rows across fifteen audited tables matched. QA personas/stores/tenants and other commerce orders were preserved. Detailed counts and the initial rolled-back address-primary-key preflight are in the verification report.

Next: separately approved feature commit/push and each actual local feature-to-`order-response-isolation/main` merge. Backend and Vendor release promotions remain separately gated, including disclosure of Vendor's eight parent-story commerce prerequisites. No app commit/push/merge was performed by this audit.
