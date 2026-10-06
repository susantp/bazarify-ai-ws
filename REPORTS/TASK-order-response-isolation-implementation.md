# Order response isolation — implementation

Date: 2026-10-06  
Mode: APPLY — original-plan audit accepted and app Verification Gate approved on 2026-10-06; bounded QA cleanup complete. No app delivery performed.

Audit history (2026-10-06): the initial Gate/completion claim was superseded by independent audit, then D1–D3 were completed as recorded below. The paired verification report distinguishes fresh closure evidence from original worker evidence.

## Problem statement

Close the C1–C4 audit findings in section 11 of `TASK-order-response-isolation-plan.md` while preserving existing scope authorization, accounting, mutations, buyer responses, and vendor commerce prerequisites.

## Confirmed refs and preserved state

| Repository | Feature branch / HEAD and parent story | Live parent story | Live release-next |
| --- | --- | --- | --- |
| Backend | `codex/order-response-isolation-backend` / `d943f42f74423cd4642da26a22dab43e197ce230` | `d943f42f74423cd4642da26a22dab43e197ce230` | `63932f6a6fb42a91a3114e030a921b2a87b36aa1` |
| Vendor | `codex/order-response-isolation-vendor` / `28e143d943c635520908422bd8e251ad4061e5e5` | `28e143d943c635520908422bd8e251ad4061e5e5` | `145883157e4de78ae1d55e1e78de64e829df612b` |

The working branches descend from their verified story bases. `git ls-remote` confirmed the live story/release refs match these values. Neither repository has an `order-response-isolation/main` story ref. No app commit, push, merge, fetch-based ref mutation, or release promotion was performed. Backend and vendor release refs are unchanged. Vendor story history contains eight commerce prerequisites absent from its release branch; preserve/disclose those for a later separately approved promotion.

Consumer (`06d058b3ecdc9b23a59bd2dec2b971437d465088`) and mobile (`af7a97215777711080ff85a7485a61fffdeaabc6`) were clean and unchanged. Infra was not touched.

## Implementation

### C1 — explicit output/action contracts

- Added `Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php` as the explicit response projection boundary, with allowlisted variants, destination fields, scoped/full response contracts, and safe coordinate normalization.
- Updated order, cash-receipt and delivery response call sites to use the projector without changing their existing authorization or mutation decisions.
- Updated `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php` and `.../StoreCashReceiptTest.php` for named variant fields, unknown scalar/nested value exclusion, numeric-string coordinates, null/missing allocation handling, and full/scoped receipt output.
- Updated vendor `src/modules/order.management/schemas/orderSchema.ts`, `.../responsePayloads/OrderListPayloadSchema.ts`, `.../OrderShowPayloadSchema.ts`, and `actionGetOrder.ts`, `actionGetOrders.ts`, `actionUpdateOrderStatus.ts`. Scoped payloads are discriminated/strict; variants accept only named supported values. Null/malformed payload and empty metadata branches return usable errors without private payload logging.
- Added vendor action/schema tests under `tests/order-management/` for scoped/full success and independent invalid-payload cases.

### C2 — mixed-order proof

- Added `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderResponseIsolationTest.php` with a coherent tenant A stores A/A2 and tenant B store B fixture. It covers vendor A/B, tenant admin/sales manager, store-assigned operator, buyer and platform actors, list/detail scope, exact nested allowlists, decimal totals, quantities, fee-once allocation, refund evidence gating, deliveries, and hidden-data metamorphic checks.
- Extended `OrderStoreAuthorityTest.php`, `StoreCashReceiptTest.php`, and `DeliveryOperationsTest.php` to preserve existing denial/idempotency/mutation coverage and close the remaining response proof gaps.
- Test fixture arithmetic: visible A total 24.95; A2 total 17.40; B total 9.30; order total 54.00. COD fee 2.35 appears exactly once in its actual allocation; scoped item totals exclude it. Hidden B changes leave vendor A responses unchanged; hidden A2 changes leave operator responses unchanged.

### C3 — presentation and residue

- Updated `src/modules/order.management/components/client/order/OrdersServerTable.tsx`, `Show.tsx`, and `orderItem/ItemCell.tsx` to identify visible stores, distinguish visible item count/quantity and associate each collection allocation with its store. Platform-managed status/mutation controls remain platform-only.
- Removed touched-path orphan exports and stale order-path casts/comments. Kept unrelated historical marketing/editor residue outside scope. Stable UUID keys remain on rendered order/item/allocation/status collections; table column keys remain unique.

### C4 — runtime evidence

- Reused running local FrankenPHP/Octane and vendor services, reloaded Octane after PHP edits, then verified actual authenticated API responses for tenant admin, vendor A, operator, vendor B, buyer and platform super-admin.
- Reused the same synthetic three-store order in the in-app Browser. Tenant admin list/filter/detail showed A+A2 only; platform showed all three stores and platform status controls. Browser rendered visible totals, per-store allocation amount, deliveries, and status boundaries.
- Synthetic local QA fixture to remove after Gate approval: order UUID `01a10d3b-b1cf-72e6-b574-3484c326ed2d`, order number `ORD-ISOLATION-BROWSER-BFKHBAOH`; temporary buyer Sanctum PAT database ID `01a10d3e-6f57-739c-b235-d0c69051766e`. No token value or credentials are persisted here. No existing accepted commerce order was altered.

## Affected application files

Backend:

- `Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php` — new explicit projection service.
- `Modules/OrderManagement/app/Services/OrderAccess.php` — authorized-store selection and existing buyer type/UUID list ownership correction.
- `Modules/OrderManagement/app/Http/Controllers/OrderController.php` — list/detail projection integration.
- `Modules/OrderManagement/app/Http/Controllers/ConfirmCashReceiptController.php` — scoped receipt projection.
- `Modules/OrderManagement/app/Http/Controllers/DeliveryRunController.php` and `DeliveryUnitController.php` — mutation response projection.
- `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderResponseIsolationTest.php` — new mixed-order proof.
- `Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php`, `StoreCashReceiptTest.php`, `DeliveryOperationsTest.php` — targeted regression coverage.

Vendor:

- `src/modules/order.management/schemas/orderSchema.ts`, `schemas/responsePayloads/OrderListPayloadSchema.ts`, `OrderShowPayloadSchema.ts` — strict discriminator/contracts.
- `src/modules/order.management/actions/actionGetOrder.ts`, `actionGetOrders.ts`, `actionUpdateOrderStatus.ts` — validated action output/error handling.
- `src/modules/order.management/components/client/order/OrdersServerTable.tsx`, `Show.tsx`, `components/client/orderItem/ItemCell.tsx` — scoped multi-store presentation.
- `tests/order-management/orderResponseActions.test.ts`, `orderResponseContract.test.ts` — new action/contract tests.

## Scope and side effects

No schema migration, new route, new authorization framework, accounting rewrite, provider integration, Consumer/mobile source change, or production mutation. COD remains the only operational payment method. Consumer/mobile callers and contracts are unchanged; shared OrderManagement `OrderAccess` corrects buyer list ownership using the existing buyer type/UUID fields. The recorded synthetic order and temporary buyer PAT were removed after Gate approval, with zero residue and other audited records unchanged.

## Verification pointer

Exact test outcomes, authenticated actor-by-actor response evidence, in-app Browser evidence, strict-unused baseline boundary, and residue results are in `TASK-order-response-isolation-verification.md`.

## Post-handoff audit closure — D1–D3 (2026-10-06)

The independent audit findings were closed in-place on the same dirty feature branches. C1–C4 scope and accepted earlier results were retained; no new QA order was created and no accounting or tenancy redesign was introduced.

- **D1 producer/client leaf parity:** `OrderResponseProjector::shippingInformation()` handles coordinates separately: missing keys remain omitted, explicit null/malformed/non-finite values become null, and finite numeric values (including numeric strings) become floats. Other allowlisted address values retain their prior behavior. The finite variant projection retains only UUID-shaped `uuid` or null and string/null `name`, `sku`, `color`, and `size`; malformed typed leaves and unknown keys are omitted. Tests exercise serialized full/scoped responses and strict vendor Zod acceptance/rejection.
- **D2 named matrix completion:** the same three-store fixture now models each returned refund against its matching collection/order/allocation/store, includes returned quantity, item-level policy, and a successful linked refund transaction, and asserts those preconditions. It covers buyer/platform list and detail, exact nested allowlists and independent negative/action branches, plus hidden delivery-item quantity/progress mutations. A buyer-list scope defect discovered by the required list assertion was corrected in `OrderAccess::scopeVisibleOrders()` using the existing buyer UUID and morph-type ownership fields; existing scope and mutation boundaries remain unchanged.
- **D3 targeted runtime proof:** after Octane reload, the existing authenticated in-app Browser loaded the same recorded synthetic order through the platform order list/detail. The fresh detail rendered all three store allocations and timelines, 54.00 total, finite numeric coordinate fields, and the platform-only status action; no private-marker value was used as Brain evidence. Vendor server log recorded HTTP 200 for list/detail; Browser error/warning log was empty. The earlier tenant actor HTTP/Browser matrix remains accepted historical evidence and is not represented as freshly replayed. No order or PAT was mutated for this check.

Fresh full backend and Vendor suites, focused mixed-order API test, explicit-path PHPStan, containerized Pint, Vendor TypeScript, lint/format, and diff checks are recorded in the paired verification report. The user subsequently approved the Gate and report corrections; bounded fixture/PAT cleanup is complete. The final original-plan acceptance matrix and cleanup counters are in the verification report. No application source was edited during this audit; no app commit, push, story merge, or release promotion was performed.

## Approved delivery

On 2026-10-06, the user approved commit/push, local story merges and both `release-next` promotions. Backend feature/story/release commits: `fd16f6317eb5647856b94fb80cc59e8e8db7fec9` / `b8134c63df7b11e7da5990aa19a87db2a8e3de1c` / `44530875f6664ece6a4cea3c119f7734a630c098`. Vendor commits: `eb09c108a200a58ee172d305ec55bbedfa9b8318` / `c38b34ffe202951b4623ff5a6fa457fbb2a762a5` / `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`. Ref reconciliation and post-merge tests are recorded in the paired verification report.
