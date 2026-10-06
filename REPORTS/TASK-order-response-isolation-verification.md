# Order response isolation — verification

Date: 2026-10-06  
Mode: APPLY — original plan and C1–C4/D1–D3 independently accepted; Verification Gate approved by the user on 2026-10-06. Bounded fixture/PAT cleanup completed. No app commit/push/merge/release promotion. Earlier sections preserve historical evidence; the final acceptance and cleanup section records current state.

## Problem statement

Demonstrate the C1–C4 response isolation contract with focused/regression checks plus actual authenticated HTTP and mixed-store in-app Browser evidence, without changing buyer behavior or existing commerce authorities.

## Confirmed facts and test results

### Backend

- Focused `OrderResponseIsolationTest`: **8 passed / 247 assertions**.
- Relevant order/refund/delivery/receipt and buyer regression suites: **37 passed / 554 assertions**.
- Default PHPStan: **20/20 files, no errors**, covering configured `config`/`database` paths only. Explicit changed-application-path audit coverage is recorded below.
- Containerized Pint on the exact nine changed PHP paths: passed.
- Octane reloaded after edits. Health endpoint returned 200; actual HTTP samples were taken after the changed worker was loaded.
- `git diff --check`: passed.

### Vendor

- Focused Bun action/schema tests: **8 passed / 17 expectations**.
- `bunx tsc --noEmit --incremental false`: passed.
- Touched-path ESLint: zero errors/warnings; touched Prettier check passed.
- `git diff --check`: passed.
- Strict unused diagnostic scan completed. Findings are on untouched baseline files only, including editor, marketing, `src/modules/core/lib/dynamicTable/orderIndexColumns.tsx`, and `src/modules/order.management/hooks/order/useOrderShow.tsx`. No changed order action/schema/component/test path was reported. This stricter repository-wide scan is therefore recorded as baseline-failing, not green.
- Touched-path residue audit found no TODO/FIXME, `path: "#"`, or orphan order schema alias in touched paths. The old `TOrderShowPayloadSchema` text remains only in an unrelated historical marketing slider action; it was not edited. Existing cart/totals contracts are consumed and retained.
- React identity review found stable UUID keys for rendered item/allocation lists, stable status codes for status lists, and distinct table column keys.

## Authenticated local HTTP proof

The same synthetic order was read through the actual local HTTP API with sanitized credentials held only in the verification process. Each listed request returned HTTP 200 with no API-envelope error. Values below are visible-scope values, not full-order fallback values.

| Actor / request context | Scope and observed data |
| --- | --- |
| Tenant A admin, selected Tenant A | `authorized_stores`; A+A2; 2 visible lines, quantity 5, visible total 42.35; detail contains two allocations and two delivery units. Authorized admin refund decision/return evidence remains available. |
| Vendor A | `authorized_stores`; A only; quantity 2, total 24.95; one allocation 27.30 (includes the one COD fee) and one delivery unit. |
| Assigned operator | `authorized_stores`; A only; same 24.95 visible total; A2/B and private refund/delivery evidence excluded. |
| Vendor B, selected Tenant B | `authorized_stores`; B only; total 9.30; allocation 9.30 and one delivery unit. |
| Buyer | `full_order`; own order contains all three lines/stores. Buyer authorization remains order-owner scoped. |
| Platform super-admin | `full_order`; all three stores/lines, allocations, deliveries, and full 54.00 total. Platform operational status capability remains present. |

Tenant A admin list/detail totals agree at wire precision for its A+A2 view (42.35). Vendor A and operator only receive A. Scoped `grand_total` excludes the COD fee; the store holding that fee reports the actual 27.30 allocation separately. Platform view includes subtotal 50.32, discount 1.87, tax 1.45, shipping 1.75, COD fee 2.35, and total 54.00. Private custom buyer/delivery marker fields were absent; admin/platform-only refund decision evidence was intentionally present only for authorized roles.

## In-app Browser proof — same mixed-store order

- Tenant A QA admin opened `/orders`. The mixed-order row showed “Authorized Store Orders,” two visible order lines and total 42.35. Selecting QA Alpha Store One and applying the filter reduced that order's visible line count to one and total to 24.95.
- The same order detail rendered stores A and A2, visible subtotal 41.33, discount 1.38, tax 1.15, shipping 1.25, visible total 42.35; allocation labels attributed 27.30 to Store One and 17.40 to Store Two. Both delivery timelines appeared. No whole-order status action appeared for tenant staff. Buyer-private markers and custom delivery event fields were not rendered.
- Platform super-admin opened the same order in the Browser: all three store timelines and allocations were visible; full 54.00 financial summary and the `Update Status` action appeared.
- This is mixed-store Browser verification against the same synthetic fixture, not the earlier single-store QA order. Browser/API contract behavior agreed.
- Browser dev logs included a non-fatal Next.js `Performance.measure` negative-timestamp warning during initial auth-layout navigation. It did not block authentication, data rendering, or API calls; no order schema/runtime error was observed.

## Noninterference and mutation boundaries

The backend mixed-order test mutates hidden B and A2 data in one combined phase and verifies vendor A and assigned-operator list/detail business payload stability while shared order identity/status remain fixed. It covers hidden item amounts/quantities, allocation state, delivery-item quantity/progress, events and refund details. The plan prefers separately named stages; the implemented combined phase covers both hidden stores and both observers, without claiming separate stages. Existing cash receipt, refund, delivery authorization, denial, idempotency, inventory, and buyer-isolation regressions remain passing. No live customer/payment record or production mutation was used.

## Consumer/mobile caller boundary

Caller inventory confirmed Consumer buyer order/history serializers and mobile callers use the separate buyer projection. No Consumer/mobile source or response contract changed. Their unchanged buyer contract is covered by the backend Consumer order/history/isolation regression suites; no native mobile run is claimed or needed for this tenant-only UI/response change.

## Residual risk / follow-up

- Strict repository-wide unused diagnostics remain on the untouched baseline paths listed above; touched paths are clean.
- One benign Next.js development `Performance.measure` timing warning occurred on initial auth navigation; rendered mixed-store results and HTTP were valid.
- The isolated synthetic order and temporary buyer PAT were removed after the user approved the Verification Gate; exact zero-residue and unchanged-record evidence is in the final section. No secret token value was persisted.
- Vendor release promotion must disclose the eight prerequisite commerce commits already present on its verified parent story and absent from vendor `release-next`.
- Feature commit/push, each local feature-to-`order-response-isolation/main` merge, and each later release promotion remain separate approval gates. No delivery was performed.

## Independent audit — 2026-10-06

Fresh backend regression **37/554**, Vendor complete Bun suite **39/122**, focused **8/17**, normal TypeScript and explicitly scoped five-application-file PHPStan pass. Read-only projector/client probes expose malformed coordinate strings, overflow `INF`, and invalid scalar/UUID variant leaves rejected by the strict client. The three-store refund fixture/proof matrix needs the D2 corrections in the existing plan. Original worker Browser/HTTP evidence remains recorded above and was not freshly replayed in this audit. No app source or QA fixture was edited by the auditor.

## Earlier verification gate — superseded by the bounded audit closure below

At this point the blanket C1–C4 acceptance claim was superseded. D1–D3 were still open. The later fresh section below records their completion. The existing synthetic fixture remains until its later sign-off. Feature commit/push, each local story merge, and each release promotion retain their separate approvals.

## Post-handoff audit closure — fresh verification (2026-10-06)

This section supersedes the pending statement above. D1–D3 are complete and the application Verification Gate is now presented. Earlier C1–C4 results remain historical evidence; only results explicitly labeled fresh below were rerun in this closure.

### Fresh automated results

| Check | Result |
| --- | --- |
| Backend relevant OrderManagement + Consumer order/history/isolation suites | **37 passed / 635 assertions** |
| Backend focused mixed-store `OrderResponseIsolationTest` after final `OrderAccess` change | **1 passed / 166 assertions** |
| PHPStan on explicit changed application paths | **6 paths, no errors**; includes `OrderAccess.php`, projector, and four response controllers. Default config covers `config`/`database` only and is not treated as Modules coverage. |
| Containerized Pint, exact changed PHP paths | Passed |
| Vendor complete `bun test` | **43 passed / 161 expectations** |
| Vendor focused order action/contract tests | **12 passed / 56 expectations** |
| `bunx tsc --noEmit --incremental false` | Passed |
| Touched Vendor ESLint and Prettier | Passed; zero lint findings and all touched files formatted |
| `git diff --check` | Passed in backend and Vendor |

Commands were run from each repository/runtime root using declared project scripts. Backend test/PHPStan/Pint commands used the infra Compose FrankenPHP service with both `--env-file .env --env-file env/.infra/.env` and `-f docker-compose-dev.yaml`; PHPStan received six explicit `Modules/...` paths because configured default paths exclude them. Vendor JavaScript checks used Bun only. Octane was reloaded after PHP changes. The strict repository-wide unused diagnostic remains baseline-failing only on previously identified untouched editor/core/marketing/order-hook files; no changed order path was reported. Final touched Vendor residue scan found no TODO/FIXME/path-placeholder markers or orphan aliases.

Exact commands:

```sh
# From /Users/apache/techbizz/bazzarify/infra
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp php artisan test Modules/OrderManagement/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/Controllers/Order Modules/Consumer/tests/Feature/Http/BuyerTenantPayloadIsolationTest.php
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp vendor/bin/phpstan analyse --memory-limit=512M --no-progress Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php Modules/OrderManagement/app/Services/OrderAccess.php Modules/OrderManagement/app/Http/Controllers/OrderController.php Modules/OrderManagement/app/Http/Controllers/ConfirmCashReceiptController.php Modules/OrderManagement/app/Http/Controllers/DeliveryUnitController.php Modules/OrderManagement/app/Http/Controllers/DeliveryRunController.php
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec -T frankenphp vendor/bin/pint Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php Modules/OrderManagement/app/Services/OrderAccess.php Modules/OrderManagement/app/Http/Controllers/OrderController.php Modules/OrderManagement/app/Http/Controllers/ConfirmCashReceiptController.php Modules/OrderManagement/app/Http/Controllers/DeliveryUnitController.php Modules/OrderManagement/app/Http/Controllers/DeliveryRunController.php Modules/OrderManagement/tests/Feature/Http/Controllers/Order/DeliveryOperationsTest.php Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php Modules/OrderManagement/tests/Feature/Http/Controllers/Order/StoreCashReceiptTest.php Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderResponseIsolationTest.php --format agent

# From /Users/apache/techbizz/bazzarify/src/vendor
bun test
bunx tsc --noEmit --incremental false
```

The touched Vendor ESLint/Prettier checks covered nine application paths plus two test files (eleven paths) listed in the implementation report; `git diff --check` and the six-step touched-path residue checklist were also run from each relevant repository root.

### D1 producer/client acceptance mapping

- Finite coordinate number and numeric-string inputs serialize as numbers; explicit null, malformed and non-finite inputs serialize as null; absent coordinates remain absent. Other allowlisted destination field behavior is unchanged.
- Variant projection permits only UUID-or-null `uuid` and string-or-null `name`, `sku`, `color`, and `size`; invalid-typed values and unsupported keys are omitted. Empty snapshots remain null.
- Backend serialization tests cover full and scoped detail output and JSON encoding. Vendor Bun/Zod tests accept valid finite/null/optional shapes and reject overflow/NaN, invalid UUIDs and non-string leaves. The fresh authenticated Browser detail also parsed and rendered projected coordinates and variants through the real vendor action/schema path.

### D2 actor, fixture, negative and noninterference mapping

- Existing same-order A/A2/B fixture now asserts collection, refund, order, allocation and store relationship consistency; returned quantity/status, policy snapshot and successful linked refund ledger; original sale arithmetic remains 54.00 with the COD fee allocated once.
- Same fixture asserts buyer and platform list as well as detail, alongside vendor A/B, tenant admin and assigned operator scope. The buyer list assertion found and fixed the buyer UUID/morph ownership query described in the implementation report.
- One combined hidden-data mutation phase changes B and A2 items, allocations, delivery-item quantity/progress, events and refund evidence while preserving shared order identity/status; vendor A and operator list/detail payloads remain stable. These are not separately named stages.
- Named exact allowlists cover buyer, destination, store, variant, delivery item/event, allocation and refund leaves. Vendor contract tests independently reject restricted list/detail root totals/counts/payment state and nested private leaves. Action tests cover full/scoped success, backend error, malformed success, null payload/null orders handling and stable diagnostic markers without private-value logging. Existing cart checks remain passing.

### Fresh actual authenticated HTTP and Browser proof

After Octane reload, the existing Vendor development runtime was started through its declared `bun run dev` script on port 3001 because no listener existed. A fresh in-app Browser tab reused the existing authenticated platform QA session and opened `/orders`, then the existing detail for synthetic order `01a10d3b-b1cf-72e6-b574-3484c326ed2d` (`ORD-ISOLATION-BROWSER-BFKHBAOH`). The list showed exactly one mixed order with three items and total 54.00. Detail returned/rendered HTTP 200 and showed all three stores, matching allocations and delivery timelines, numeric coordinates, and the platform `Update Status` action. Vendor server logs recorded successful list/detail requests; Browser error and warning logs were empty. No order submit/mutation occurred.

This fresh Browser pass verifies the affected projected leaf and the full-authority rendering/action boundary on the existing mixed-store synthetic order. The previously accepted tenant-admin/vendor/operator/buyer HTTP and tenant A Browser matrix remains historical accepted evidence from the earlier C4 run; it was not freshly replayed in this closure. Fresh scoped behavior is covered by the backend actor/API matrix and strict Vendor Bun contracts. No new fixture/order was created. The isolated existing order and temporary buyer PAT remain unchanged for the separately approved cleanup step.

### Reconciled state and residual boundary

- Backend: `codex/order-response-isolation-backend` at `d943f42f74423cd4642da26a22dab43e197ce230`; parent story live at the same SHA; backend `release-next` remains `63932f6a6fb42a91a3114e030a921b2a87b36aa1`.
- Vendor: `codex/order-response-isolation-vendor` at `28e143d943c635520908422bd8e251ad4061e5e5`; parent story live at the same SHA; Vendor `release-next` remains `145883157e4de78ae1d55e1e78de64e829df612b`.
- Neither repository has an `order-response-isolation/main` ref. Existing dirty feature changes are preserved; no app commit, push, feature-to-story merge, fixture cleanup or release promotion was performed. Vendor release promotion must disclose its eight commerce prerequisite commits absent from Vendor `release-next`.
- Browser development server is left running on port 3001. The synthetic QA order and temporary buyer PAT remain intentionally untouched until cleanup approval.

### Verification Gate

Touched application paths are the backend response projector, `OrderAccess`, four response controllers, four backend feature tests, the existing Vendor order actions/table/detail/item components, three Vendor schemas, and the two Vendor order-management test files. D1 normalizes only malformed projected leaves; D2 repairs the test fixture and buyer-owned list scope while proving noninterference; D3 supplies the targeted live evidence described above.

Automated suites, explicit Modules PHPStan, Pint, Bun TypeScript/lint/format, diff and touched residue checks passed. Fresh authenticated Browser rendering of the recorded mixed-store order and status boundary passed. Existing tenant-specific HTTP/Browser evidence is retained, not newly replayed. No accounting/tenancy redesign, Consumer/mobile code, new QA order, fixture cleanup or delivery mutation occurred.

Current follow-up: approved bounded QA cleanup is complete as recorded below. App commit/push, each actual local feature-to-`order-response-isolation/main` merge, and backend/vendor `release-next` promotions remain separate explicit approval gates. The app work is not committed or merged, and no release ref changed.

## Final original-plan audit and approved cleanup — 2026-10-06

The independent audit accepted the original sections 4–8 and their C1–C4/D1–D3 closures. No blocking application defect or additional implementation slice was found. This review used the unchanged source verified above, reconciled repository refs, and the existing authenticated mixed-store Browser replay. Changed-path containerized Pint was rerun with `--test` across all ten PHP paths and passed. No application source was edited by this audit.

| Original requirement | Implementation and proof |
| --- | --- |
| Server-selected scope, selected-store intersection, denial and tenant switching | `OrderAccess`, order controller; `OrderStoreAuthorityTest` and mixed-order actor matrix cover authorized stores, empty unauthorized filters, foreign detail denial, multi-membership tenant switching and buyer/platform full authority. |
| Explicit list/detail fields and scoped financial totals | `OrderResponseProjector` and scoped eager loading; minor-unit accumulation, exact nested allowlists, A/A2/B decimal arithmetic, quantity/count distinctions and fee-once persisted allocations are asserted in `OrderResponseIsolationTest`. |
| Buyer/destination/variant leaf isolation | Named projection and strict client schema; serialization/JSON tests plus independent Bun rejection fixtures cover private fields, invalid typed variants and finite/null/omitted coordinates. |
| Delivery, refund and receipt response boundaries | Projector checks order/store ownership for nested delivery links; mixed-order test includes matching collection/refund ledger preconditions and decision visibility; `DeliveryOperationsTest`, `StoreCashReceiptTest` and refund regressions preserve denials, idempotency, inventory and mutation authority. |
| Hidden-store noninterference | Combined B/A2 mutation phase checks vendor A and operator list/detail payload equality, including item/amount, allocation, refund, event and delivery-item progress changes. Separately named stages were preferred, not mandatory. |
| Strict client actions and multi-store presentation | Discriminated list/detail Zod contracts, usable action fallbacks, stable diagnostics without private logs; Bun tests cover full/scoped success and independent malformed/error/null branches. Table/detail identify stores and allocated collection amounts with stable UUID keys; tenant/platform Browser evidence covers filters, totals and status controls. |
| Buyer caller preservation and residue | Consumer/mobile source and contracts unchanged; shared `OrderAccess` buyer list correction uses existing buyer type/UUID ownership. Consumer regression suites pass. Touched exports/aliases/placeholders are clean; stricter whole-project unused checks remain baseline-failing only outside touched paths. |

The user approved the Verification Gate and report wording corrections. Cleanup used the existing local FrankenPHP runtime, both infra env files, and one guarded DB transaction. Identity checks matched the recorded order UUID/number and PAT owner. Foreign delivery/refund/payment links and inventory reservations were checked before deletion. Physical deletion removed only the recorded order's dependent records and exact temporary PAT; no QA user, store, tenant, shared delivery run or other commerce order was removed.

| Record | Before | After |
| --- | ---: | ---: |
| Recorded order | 1 | 0 |
| Order items | 3 | 0 |
| Order address | 1 | 0 |
| Store allocations | 3 | 0 |
| Store refunds | 2 | 0 |
| Payment transactions | 1 | 0 |
| Delivery units / items / events | 3 / 3 / 3 | 0 / 0 / 0 |
| Order status histories / inventory reservations | 0 / 0 | 0 / 0 |
| Exact temporary buyer PAT | 1 | 0 |

Raw-table checks include soft-deleted rows. Before/after hashes and counts of all other rows across fifteen audited tables (order/dependent tables, tokens, users, stores and tenants) matched. The initial preflight encountered the address model's `id` primary key before any deletion; the transaction rolled back, and the completed teardown used each model's declared primary key. No credential values were output or persisted.

Verification is accepted and cleanup is complete.

## Approved delivery and release promotion — 2026-10-06

The user approved feature commit/push, each local feature-to-story merge, and promotion of both stories to `release-next`.

| Repository | Feature commit | Local story merge (`order-response-isolation/main`) | Local release merge (`release-next`) |
| --- | --- | --- | --- |
| Backend | `fd16f6317eb5647856b94fb80cc59e8e8db7fec9` | `b8134c63df7b11e7da5990aa19a87db2a8e3de1c` | `44530875f6664ece6a4cea3c119f7734a630c098` |
| Vendor | `eb09c108a200a58ee172d305ec55bbedfa9b8318` | `c38b34ffe202951b4623ff5a6fa457fbb2a762a5` | `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca` |

Each feature was committed on its existing branch and pushed. Each story branch was created from the verified tenant commerce parent, then locally merged with `--no-ff`; the Vendor story retains its eight commerce prerequisites. Each release branch was switched to locally, confirmed current with origin, then locally merged with `--no-ff` and pushed from that destination branch.

Post-story and post-release checks: backend order/refund/delivery/receipt plus Consumer order suites passed **37 / 635** on each resulting tree. Vendor Bun suite passed **43 / 161** on story and release; `bunx tsc --noEmit --incremental false` passed on both. Earlier PHPStan, Pint, lint, format and Browser checks remain recorded above.

Final reconciliation confirmed for both repositories: local feature, story and release SHA equals the tracking ref and live `git ls-remote` SHA; feature and story are ancestors of release; both worktrees are clean on `release-next`. Backend release is `44530875f6664ece6a4cea3c119f7734a630c098`; Vendor release is `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`. Consumer, mobile and infra were not changed.

No remaining implementation, cleanup, commit, push, merge or promotion step is open for this task.
