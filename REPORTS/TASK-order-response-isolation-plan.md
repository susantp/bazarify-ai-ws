# Tenant/vendor order response isolation — Luna implementation handoff

Original plan date: 2026-10-05. Current checkpoint: 2026-10-06, APPLY at approved Verification Gate. Original sections 4–8 and C1–C4/D1–D3 are independently accepted; bounded QA order/PAT cleanup is complete. The auditor changed Brain wording and approved QA data only, not application code. Section 2 retains historical planning evidence; current refs and acceptance evidence are in the paired analysis/implementation/verification reports.
Canonical Brain plan: REPORTS/TASK-order-response-isolation-plan.md. The earlier direct GitHub documentation approval was for the historical planning checkpoint. Current feature commit/push, each local feature-to-story merge and each release promotion retain their separate approvals; Gate approval does not authorize them.
Task stem for implementation and verification reports: order-response-isolation.

## 1. Problem and authorized outcome

A tenant/vendor can currently receive the parent order's original totals and item counts alongside filtered items and scoped summaries. Hiding those fields in the portal does not isolate the API or the serialized server-to-client props.

Implement explicit, allowlisted responses for actors operating within authorized stores. Their list and detail responses must contain only their authorized items, totals, payment allocations, delivery details, and transaction-required buyer/destination information. Preserve the buyer's own full-order view and the currently authorized platform super-admin view.

This authorization is for response isolation and the necessary backend/vendor contract work. It does not authorize changing accounting, payment collection, fulfillment/refund permissions, tenant ownership, database schema, online payment support, or release promotion.

## 2. Evidence and baseline

Confirmed from pinned GitHub snapshots, not from the implementer's local machine:

| Repository | Branch | SHA |
| --- | --- | --- |
| Brain: susantp/bazarify-ai-ws | main | fce83f25dd0087b173f334e4ac0f4bc2cc6a93c8 |
| Backend: susantp/ecommerce | release-next | 63932f6a6fb42a91a3114e030a921b2a87b36aa1 |
| Vendor: susantp/bazzarify-vendor | release-next | 145883157e4de78ae1d55e1e78de64e829df612b |
| Consumer: susantp/bazzarify-consumer | release-next | 06d058b3ecdc9b23a59bd2dec2b971437d465088 |
| Mobile: susantp/bazzarify-app | release-next | af7a97215777711080ff85a7485a61fffdeaabc6 |

Backend code evidence:
- Modules/OrderManagement/app/Http/Controllers/OrderController.php: index selects original grand_total, shipping_total, item_count and item_quantity, then adds visible_* aggregates. show filters items but spreads the parent model's toArray() and appends store_scoped_totals. Buyer and item.store are loaded as models.
- Modules/OrderManagement/app/Services/OrderAccess.php: visibleStoreUuids() returns null only for an authorized full-order scope, an array for tenant scope, and [] for unavailable authority. Keep this authority.
- Modules/OrderManagement/app/Services/Order/Creator.php: allocations and delivery units are created per store; COD fee is assigned to the first store after UUID sorting. Item totals and allocated collection amounts therefore differ legitimately.
- Modules/OrderManagement/app/Http/Controllers/ConfirmCashReceiptController.php: receipt response currently includes the parent order's aggregate payment_status and a raw allocation model.
- Modules/OrderManagement/tests/Feature/Http/Controllers/Order/OrderStoreAuthorityTest.php: existing tests assert filtered items and scoped values but do not assert exclusion of original totals/counts.

Vendor evidence:
- src/modules/order.management/components/client/order/OrdersServerTable.tsx uses visible_* values for scoped rendering while its row schema still accepts original totals.
- src/modules/order.management/components/client/order/Show.tsx displays scoped totals but receives the larger full-order object.
- src/modules/order.management/actions/actionGetOrder.ts uses a TypeScript cast instead of runtime safeParse.
- src/modules/order.management/schemas/orderSchema.ts mixes list/detail/cart contracts, uses a broad UserSchema, and assumes variant_attributes is string although the backend casts that field to array. Trace actual wire values rather than carrying these assumptions into the new contract.
- OrderShowPayloadSchema and OrderListPayloadSchema are the active response boundaries.

Evidence links:
- https://github.com/susantp/ecommerce/blob/63932f6a6fb42a91a3114e030a921b2a87b36aa1/Modules/OrderManagement/app/Http/Controllers/OrderController.php
- https://github.com/susantp/ecommerce/blob/63932f6a6fb42a91a3114e030a921b2a87b36aa1/Modules/OrderManagement/app/Services/OrderAccess.php
- https://github.com/susantp/bazzarify-vendor/blob/145883157e4de78ae1d55e1e78de64e829df612b/src/modules/order.management/actions/actionGetOrder.ts

## 3. Intake and reconciliation

Before editing:
1. Read Brain AGENTS.md, CORE/DIRECTIVES.md, CORE/TASK_LIFECYCLE.md, CORE/CONTEXT_ROUTER.md, SOURCE_OF_TRUTH.md, architecture checklist, and backend/vendor route maps. Read relevant invariants and the existing Tenant Store Commerce behavior-map entry.
2. Follow the contract skill, Laravel/Next.js skills, runtime/test/reload runbooks, and route-relevant DO_NOT_REPEAT entries. Canonical roots/remotes are in SOURCE_OF_TRUTH.md; do not invent or relocate roots.
3. Fetch each relevant local repository; inspect branch, status, worktrees, ahead/behind and ancestry. Compare to the above evidence. Local unpushed changes are possible. Preserve unrelated work and document any baseline difference before adapting the plan.
4. Read the existing plan and its C1–C4 closure, then preserve the dirty backend/vendor feature work. Section 11 defines the exact feature branches, bases, dedicated order-response-isolation/main story destination and approvals. Do not restart implementation, switch away from dirty work or force-move refs.
5. Inventory actual caller paths with rg: OrderController routes, visible_*, store_scoped_totals, OrderShowPayloadSchema, OrderListPayloadSchema, cash receipt, delivery mutation responses, and whole-order model serialization. Sample the current authenticated JSON using test fixtures, without printing tokens.
6. Audit Consumer/mobile callers too. They are expected to use their separate Consumer projections; record exact callsites before declaring no changes needed.

## 4. Response authority and scope

Select the projection from backend-resolved request scope and OrderAccess, never from a query flag, client role claim, or canManageWholeOrder prop.

| Actor/request context | Visible data |
| --- | --- |
| Vendor in tenant | Stores currently assigned to that vendor and authorized in that tenant |
| Tenant admin/sales manager | Authorized stores of the selected tenant only |
| Tenant operator | Explicitly assigned stores only |
| Buyer context | Full order owned by that buyer, under existing authorization |
| Authorized platform super-admin context | Full order, under existing authorization |
| Missing context or empty authorized-store set | Denial/empty list consistent with existing policies; never full fallback |

Use response_scope: "authorized_stores" or "full_order" on list rows and order details as a wire discriminator. Do not include the internal complete authorized-store list: a response should reveal only stores participating in its visible slice.

For tenant list filters, effectiveStoreUuids = authorized stores intersect an explicitly selected store. Apply that effective set BOTH to parent-order membership predicates and all nested/aggregate queries. A mixed order containing an authorized store and a foreign selected store must not slip through as a zero-visible-items row. Unauthorized store selection returns the existing empty-list behavior. For full-order platform requests, a store filter selects parent orders; it must not silently redefine the platform's full-order payload.

Detail lookup retains current policy authorization. Do not introduce a new detail-store query parameter in this slice; detail covers the actor's authorized stores for that order.

## 5. Proposed wire contract

Keep existing route URLs, shared envelope, payload.orders pagination/table metadata, and payload.order wrapper. Replace the authorized-store branch; do not duplicate sensitive fields under aliases.

### Scoped list row

Allowlist:
- response_scope = "authorized_stores"
- uuid, order_number, placed_at, status (shared platform-managed order status)
- buyer = { name, email } or null, from the transaction buyer only
- scoped_summary = { item_count, item_quantity, totals }

totals contains sub_total, discount_total, tax_total, shipping_total, grand_total, derived only from visible order items. All fields are required numbers in major units; item_count counts visible order lines and item_quantity sums visible qty_ordered. grand_total means sum of visible row_total, excluding the separately allocated COD payment fee.

Do NOT emit root grand_total, shipping_total, item_count, item_quantity, items_count, visible_* aliases, buyer UUID/type, parent payment_status/payment_fee, full buyer model, or nested whole-order data in this branch.

### Scoped detail

Allowlist:
- response_scope, uuid, order_number, placed_at, status
- buyer = { name, email, phone } or null
- shipping_information: explicit operational destination snapshot fields used for this transaction; inspect DeliveryDestinationNormalizer and actual runtime keys before defining the exact leaf schema. No customer address book/profile object.
- scoped_summary with the same semantics as the list
- items: explicit line projection for authorized stores
- payment_allocations: explicit projections for authorized stores only
- delivery_units: explicit projections for authorized stores only

Item fields:
uuid, order_uuid, orderable_uuid, sku, name, variant_attributes, store_uuid, store { uuid, name, slug }, qty_ordered, qty_canceled/qty_shipped when genuinely produced, qty_refunded, unit_price, row_discount, row_tax, row_shipping, row_total, refund_policy_enabled, refund_cases, payment_allocation_uuid/status/method when needed by existing actions.
Normalize variant_attributes from actual stored/wire structures to the producer's documented type; do not stringify it solely to satisfy the old schema. Render it safely without assuming JSON.parse accepts an object. Do not emit vendor, created_by_user_uuid, raw commerce_snapshot, meta, internal staff relations or arbitrary model attributes. Product authorship remains immutable audit provenance in storage; this task does not rewrite it.

Payment allocation fields:
uuid, store_uuid, method, amount_minor, status.
These are the store's original allocated collection amount/status, not a provider settlement or net balance. Do not serialize tenant/profile UUID/version, raw payee collection configuration, collected_by_user_uuid, transaction/idempotency evidence, or the raw model. Add other display fields only if an existing verified workflow demonstrably requires them and document the allowlist decision.

Delivery fields:
retain the current explicit operational subset: uuid, store_uuid, store_name, mode, status, tracking_reference, items { order_item_uuid, name, quantity, prepared, handed_off, delivered, canceled }, events { uuid, type, occurred_at }.
Every nested item must belong to an authorized order line; do not assume unit ownership alone makes a corrupted cross-store link safe. Do not expose delivery-run siblings, staff data, event notes, or full order relations.

Refund projection:
retain current quantities/amount/status/reason/timestamps. Preserve decision_note and return_receipt_reference gating by existing canDecideItemRefund authority; vendors/operators must not gain internal evidence. Do not re-author refund business rules.

Full-order branch:
add response_scope = "full_order" to the shared list/detail routes and retain the existing authorized full financial view and operational capabilities. Buyer-specific Consumer responses remain unchanged unless the caller inventory proves a shared dependency. Do not globally hide Eloquent fields or mutate persisted order totals.

## 6. Implementation architecture

- Introduce one cohesive backend order response projector under the existing OrderManagement services/response namespace (for example Services/Order/OrderResponseProjector.php), with explicit summary/detail construction. Reuse existing authorized scope service; no new generic authorization framework or duplicate role resolver.
- Derive/store the effective scoped context once per request. Query items, allocations, delivery units and nested relations with that scope before materialization; apply a final allowlist on serialization. No raw toArray() spread in the scoped branch.
- Scoped summary money uses integer minor-unit accumulation with MoneyMath, then converts once to the wire major-unit representation. Eloquent casts already expose major units; SQL sums operate on stored minor units. Test both to avoid a 100x mismatch.
- List aggregation remains database-side/batched. Avoid one projector query per row; preserve simple pagination, sort/search/date filters and table metadata.
- Reuse existing snapshots and persisted allocation amounts. Do not invent a new fee apportionment, recalculate financial allocation history, or subtract refunds from original sale totals. Visible refund progress remains separate.
- Scoped grand_total excludes the COD fee. Show the actual amount_minor on the corresponding allocation separately with an unambiguous "Allocated collection amount" label. A visible store that holds the fee may therefore have a collection amount higher than its item total.
- Keep shared order status visible as an operational identifier/status; label it platform-managed. Do not copy whole-order payment_status to a tenant view or synthesize "paid" from incomplete store information.
- Close the known adjacent cash-receipt response leak in the same contract slice: full-authority/buyer responses may retain their existing aggregate status, but a tenant response returns only the allowlisted confirmed allocation and a scope discriminator. Audit all callers, including Consumer/mobile, before adjusting their parser; do not return the parent aggregate payment_status to scoped actors.
- Inspect fulfillment/delivery mutation responses for loaded parent/foreign relations. Apply the same explicit scoped projection wherever the same exposure occurs; leave mutation permission and side effects unchanged. Do not expand into an unrelated delivery-queue performance refactor.

## 7. Vendor contract and presentation

1. Separate the operational scoped-order schemas from the existing broad cart schema. Do not break cart types as a side effect of rewriting OrderSchema.
2. Define discriminated list/detail schemas keyed by response_scope. Scoped variants must reject forbidden root fields (strict object schemas), not merely strip them. Define explicit nested buyer/store/item/allocation/delivery/refund schemas from the producer and actual wire samples.
3. Model full-order variant from observed runtime output, not from existing unverified declarations. Preserve required legacy consumers through precise observed types, not any/unknown casts.
4. Update actionGetOrder to parse ApiResponseSchema(OrderShowPayloadSchema), inspect error/null payload, and report one stable schema-failure diagnostic. actionGetOrders uses the corresponding row union. Do not log entire private payloads.
5. OrdersServerTable consumes scoped_summary for scoped rows; Show consumes scoped_summary, authorized items, payment allocations and delivery details. Stop shipping whole-order fields to client props. Never fall back to original totals or zero when a required scoped summary is absent.
6. Distinguish count from quantity in labels; no count-to-quantity fallback. Use "Visible items" / "Visible stores" language for actors with multiple stores rather than always "Your Store".
7. Wire response_scope for data rendering, retaining existing backend-owned/session capabilities for action eligibility. Read scope is not mutation permission. Tenant admins must not gain whole-order status updates.
8. Update ItemCell and any active references to historical vendor/creator fields. Use the store identity, not product authorship, to describe operational ownership. Audit the older orderIndexColumns.tsx before changing it; if unused, do not turn it into a second live rendering path.
9. If more than one TSX component changes, run the applicable React quality/identity review. Stable UUID keys for all lists and unique table-column keys are required.

## 8. Proof and acceptance tests

Use a mixed order with store A (tenant A/vendor A), store A2 (tenant A/vendor A2), and store B (tenant B/vendor B). Seed distinguishable amounts, multi-quantity lines, discounts, tax, shipping, allocation states and delivery units. Seed a COD fee once on its actual allocated store and a refund where the current fixture supports it.

Required backend tests:
- Vendor A list/detail includes only A lines and A totals/counts/allocations/delivery units; Vendor B reciprocally sees only B.
- Tenant A admin/sales manager can see A+A2 and never B; operator assigned A cannot see A2/B.
- A user with memberships in two tenants gets different responses according to selected request tenant. No role/permission scope leak after sequential requests.
- Exact key assertions and recursive forbidden-path/foreign-UUID checks cover list/detail nested data. Lack of a root grand_total alone is insufficient.
- Metamorphic test: change only hidden B item price/quantity, hidden allocation state and hidden delivery/refund data, preserving shared order identity/status. Vendor A's response business payload remains identical (ignore executionTime/pagination URL noise). Repeat with A2 hidden from an operator. This is the central noninterference proof.
- Selected store filter changes both parent eligibility and summary; mixed authorized+foreign order does not leak via unauthorized filter. No authorized stores returns no rows; foreign detail stays forbidden.
- Scoped list and detail totals agree for the same unfiltered authorized slice. Decimal sums and minor/major conversions are exact at wire precision.
- COD allocation amount remains correct even when the visible store holds the fee; another store's fee/state is absent. Missing historical allocation yields a documented empty list/null item reference, never synthesized full-order financial data.
- No internal customer/staff/profile fields or unknown nested model relations escape.
- Buyer can still read only their own full order; foreign buyer denied. Platform super-admin full-order data and permitted mutations remain intact; generic tenant "admin" is not a platform bypass.
- Cash-receipt tenant reply contains only its allowed allocation and no aggregate payment_status. Existing cash/refund/fulfillment authority and idempotency tests continue to pass.
- Full order histories/customer projections and Consumer buyer isolation tests continue to pass.

Required vendor tests:
- Realistic scoped list/detail fixtures parse; full-order fixture parses. Scoped payload with forbidden global totals/counts, extra nested model data or missing scoped_summary fails parsing.
- ActionGetOrder error/null branches and malformed success response are handled; no type assertion substitutes for validation.
- Scoped UI renders visible totals/counts and allocation amounts; cannot read a full-order fallback. Full platform UI retains full totals and status controls. Tenant capability denial remains unchanged.
- Variant attributes match the real producer structure; buyer shipping nullable/optional branches match live samples.

Runtime proof on Luna's host:
- Run focused OrderStoreAuthorityTest plus new isolation/projector tests and relevant cash/refund/delivery, Consumer order and BuyerTenantPayloadIsolationTest suites through FrankenPHP using the declared backend runbook.
- Run vendor declared Bun tests, TypeScript, touched-file lint/format and diff checks. Use containerized Pint on exact changed PHP paths.
- Reload Octane before sampling changed responses. Inspect actual authenticated JSON for vendor A/B, tenant admin/operator, buyer and platform super-admin. Save sanitized fixtures without tokens.
- Verify the vendor list/detail in the browser with a mixed-store fixture; inspect HTTP response and serialized props, not only rendered text. Check console/schema errors and status-action boundaries.
- If Consumer/mobile source/contracts changed after caller audit, run their affected declared checks and Android/iOS native verification for changed buyer behavior. If unchanged, document caller isolation rather than claiming native runs.
- No live customer orders/payments or production mutation required. Use existing supported verification fixtures/test accounts.

## 9. Rollout, risks and limits

This is an intentionally breaking tenant response contract. Publish coordinated backend/vendor versions; do not loosen the new scoped schema to accept the old leaking producer. Prepare both artifacts, verify paired staging, then switch/reload with the existing deployment process after explicit release authorization. If atomic switching is unavailable, arrange a short maintenance window for the affected portal. A rollback that restores the leaking producer is a security regression; disable affected tenant order reads temporarily if the fixed pair cannot serve them safely.

Risks: unpushed local changes; old buyer/schema assumptions; model relationship expansion; monetary unit conversion; legacy orders without allocations; mixed platform/tenant accounts; cached/SSR serialized old payloads. Invalidate/revalidate any discovered order caches at the authorized deployment boundary so old responses do not persist.

No DB migration, new microservice, generic serializer framework, accounting rewrite or vendor-organization redesign is needed.

## 10. Completion and handoff instructions

Luna executes this plan in cohesive steps:
A. Read the committed plan, reconcile baseline and caller inventory, and persist implementation intake.
B. Write meaningful mixed-order regression tests, scoped projector and filtered queries.
C. Update vendor schemas/actions/UI and the known cash receipt response boundary.
D. Run focused regression, contract, runtime and browser verification; report exact outcomes.

Produce paired Brain implementation/verification reports with files, branch/SHAs, per-field contract samples, tests, browser proof, scope/caller inventory and residual risk. At the Verification Gate, stop for user sign-off before commit/push, story merge, release promotion or final Brain reconciliation/cleanup under CORE/TASK_LIFECYCLE.md. Do not claim tests were run in this planning session.

## 11. Implementation audit closure — Luna handoff (2026-10-05)

This completes the existing response-isolation task. Sol owns the audit/plan; Luna implements the corrections. Preserve implemented scope queries, batched sums, explicit response discrimination, receipt isolation, delivery-link filtering and existing buyer/cart behavior. Do not redesign tenancy, accounting or authorization. The independently verified findings are in REPORTS/TASK-order-response-isolation-analysis.md.

### Reconcile and preserve current work

| Repository | Existing feature / HEAD | Verified parent story | Local and tracking release-next |
| --- | --- | --- | --- |
| Backend | codex/order-response-isolation-backend / d943f42f74423cd4642da26a22dab43e197ce230 | tenant-store-commerce-operations/main at the same SHA | 63932f6a6fb42a91a3114e030a921b2a87b36aa1 |
| Vendor | codex/order-response-isolation-vendor / 28e143d943c635520908422bd8e251ad4061e5e5 | tenant-store-commerce-operations/main at the same SHA | 145883157e4de78ae1d55e1e78de64e829df612b |

Both feature worktrees have task-owned tracked edits and one untracked projector/test artifact. No feature commit or delivery exists. Preserve them. Re-fetch/reconcile before working; these are checkpoints, not authority to overwrite newer state.

A dedicated order-response-isolation/main story does not exist yet. Its base is the corresponding verified parent-story SHA above. Backend parent story is already an ancestor of release and has the same tree. Vendor parent story is eight commits ahead of release and changes 34 files, including store assignment, refund and delivery prerequisites (fd6f682, 34da222, c1711ad, de7ef4b and their merges). Do not base vendor correction on its older release or discard those prerequisites. A later vendor release request must disclose them.

Consumer at 06d058b3ecdc9b23a59bd2dec2b971437d465088 and mobile at af7a97215777711080ff85a7485a61fffdeaabc6 were clean and unchanged. Their separate Consumer order callers were audited. Infra source is outside this correction.

### C1 — close the reproduced output and action gaps

Affected paths:
- Backend Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php.
- Vendor src/modules/order.management/schemas/orderSchema.ts and actions/actionGetOrder.ts / actionGetOrders.ts.
- Existing module-owned PHP tests and tests/order-management Bun tests; ItemCell.tsx only for the explicit display shape.

1. Replace variantAttributes() scalar-key passthrough with a finite named allowlist. Trace current producers: Data/Order/Item/ItemsSnapshotData.php emits uuid/name/sku; database/factories/OrderItemFactory.php emits uuid/color/size or an empty snapshot. Preserve these supported values through explicitly typed named fields, with documented null/empty handling. Decode the supported stored JSON representation once. Do not accept an open record, arbitrary scalar list or compatibility catch-all; do not change persisted provenance. Backend omits unknown scalar/nested keys; the strict client schema rejects them. Use real variant UUIDs in fixtures. Render meaningful variant/name/SKU/color/size labels instead of enumerating raw identifiers as options.
2. Handle latitude/longitude normalization before the general string-field branch. Numeric strings become finite numbers; null/absent/malformed coordinates follow one documented nullable/omitted shape accepted by the strict schema. Preserve other destination fields and business rules; add no new geographic policy. Test both full/scoped output.
3. For actionGetOrder null payload/null order and analogous list fallback, empty/whitespace metadata errors must produce nonempty user feedback. Preserve real error information. Add Bun action-level tests for full/scoped success, null payload/order, backend error branches and malformed success; assert stable diagnostics and absence of private payload logging. Schema-only fixtures do not test the actions.

Acceptance: an unknown scalar AUDIT_PRIVATE_SCALAR is omitted by the producer and rejected by the consumer, numeric-string coordinate output parses, and null order responses return usable errors. Reproduce the current failures in focused tests before fixing them.

### C2 — complete the original acceptance matrix

Extend existing tests/helpers, keeping their current scope, denial, idempotency and mutation coverage. No parallel authorization/test framework.

1. Exercise one coherent A/A2/B mixed order: A+A2 belong to tenant A, B belongs to tenant B. Verify vendor A/B, tenant admin/sales manager, assigned operator, buyer and platform list/detail views. Tenant A detail must contain A+A2 and exclude B; operator must exclude A2/B. Keep foreign-buyer and missing-store/context denials.
2. Use multi-quantity lines and decimal amounts with consistent discounts/tax/shipping, parent totals and allocations. Include a real COD fee exactly once on the store chosen by existing UUID-sorted allocation behavior. Prove visible totals exclude the fee, the fee-bearing allocation includes it, other store fees/states are absent, and unfiltered list/detail summaries agree at wire precision. Reuse Creator/coordinator behavior or its exact fixture arithmetic; do not change accounting. Current zero parent fee and inconsistent parent/line/allocation values are not this proof.
3. Complete noninterference for hidden B and, separately, A2 hidden from an operator. Change hidden prices/quantities, allocation state, delivery items/events and refund data while shared order identity/status stay fixed. Compare both list/detail business payloads before/after. Current hidden tracking-only and operator item-only checks are partial.
4. Assert nested key allowlists and recursively exclude foreign UUIDs/private markers through buyer/destination/store/variant/allocation/delivery item/event/refund leaves. Add explicit missing-historical-allocation null/empty assertions. Verify nonempty refund decision/return evidence is visible to authorized tenant admin and hidden from vendor/operator; retain existing refund regressions.
5. Cover the full-authority receipt response discriminator and retained aggregate payment status alongside existing scoped omission. Preserve idempotent ledger/inventory effects and mutation authority.
6. Expand Bun negative fixtures so each forbidden root/nested field fails independently. A payload containing both a forbidden root total and a forbidden nested field proves neither branch independently. Retain cart contract checks.

Acceptance: every section 8 requirement has a named test/assertion or explicit runtime proof reference. Assertion totals alone do not close the matrix.

### C3 — multi-store presentation and touched-path residue

1. Replace single-store scoped descriptions in Show.tsx and OrdersServerTable.tsx with visible/authorized-store language suitable for tenant staff. Retain distinct count/quantity labels and platform-managed status.
2. Associate each allocated collection amount with its visible store identity using the authorized item/store summaries already present. Do not introduce profile/staff fields or foreign-store queries.
3. Review React boundaries and identities; retain UUID keys and unique structural table-column keys.
4. Apply SKILLS/residue-cleanup/SKILL.md on touched paths. Newly exported OrderBuyerSummarySchema / StoreOrderAllocationSchema have only same-file consumers: make them local unless a real external caller needs them. TOrderShowPayloadSchema lost its actual import and remains only in declarations/comments; remove the orphan export and stale cast comment on the affected order path. Audit unconsumed TOrderListPayloadSchema in its touched wrapper and other touched exports. Do not invent consumers. Preserve consumed cart/totals contracts; avoid unrelated editor/marketing cleanup.
5. Run normal TypeScript and the touched-path unused scan. The audit found existing whole-project unused diagnostics only on untouched editor/core/marketing/order-hook paths; disclose that boundary rather than reporting the stricter project-wide scan green.

Acceptance: multi-store amounts are attributable, active external exports have consumers, and touched-path TODO/stub/alias residue is closed.

### C4 — runtime proof, evidence and correct delivery

1. Use current runtime/auth runbooks, declared Bun scripts and the in-app Browser. Reuse running services and reload Octane after PHP edits. Run section 8 checks, including Consumer order/history/isolation suites and exact changed-path containerized Pint.
2. Sample actual authenticated HTTP output for vendor A/B, tenant admin/operator, buyer and platform. Record sanitized synthetic scope/field evidence without credentials. Identify controller/in-process tests separately from live persistent-worker HTTP proof.
3. Use the same mixed-store fixture in Browser list/detail. Inspect HTTP/serialized client props plus rendered totals, store filters, allocation labels, schema/console errors and platform-versus-tenant status actions. The reported single-store QA order does not satisfy this requirement.
4. Reuse a supported fixture if it satisfies the matrix. If not, create a dedicated disposable local-development QA fixture using existing module factories/coordinators and synthetic accounts as necessary verification. Do not reset/reseed the database, run destructive global/persona seeders, change the accepted prior single-store commerce QA order, use live customer/payment data or add verification-only app routes. Record fixture IDs and bounded teardown. Keep the isolated fixture until gate approval; remove only its records during approved cleanup.
5. Persist paired TASK-order-response-isolation-implementation.md and TASK-order-response-isolation-verification.md as Phase 5 evidence, then present the Verification Gate. Required evidence persistence is part of verification; the gate is not a reason to omit it. Include exact changed files/refs, field contract, actor/test matrix, live/Browser proof, caller isolation, residue result and remaining limitations. Keep earlier worker-reported checks separate from freshly executed checks.
6. Stop at the gate. This audit request approves no app commit/push/merge. After explicit feature commit/push approval, commit task files from each repository root and push that feature. After separate approval for each feature merge, create/use its dedicated local order-response-isolation/main from the corresponding verified base above, switch to it and run the real local git merge --no-ff of the feature. Verify/push that local destination and compare local/tracking/live SHA plus source ancestry. Do not merge into the completed parent commerce story or push a source refspec directly to a destination.
7. Backend and vendor story-to-release-next promotions each require later separate approval, coordinated contract deployment and vendor prerequisite disclosure. Follow RUNBOOKS/git-branch-promotion.md. No release promotion is part of this closure.

Acceptance: original proof complete, paired evidence present, honest gate delivered; any subsequently approved feature/story delivery is locally merged and reconciled. Consumer/mobile remain unchanged unless a real shared caller dependency appears; no native proof is claimed for unchanged buyer code.

### Execution status — worker Gate superseded by independent audit (2026-10-06)

Luna completed the main C1–C4 implementation and reported its Gate in the paired implementation/verification reports. The independent audit below supersedes the blanket acceptance claim while retaining its passing tests and prior mixed-store HTTP/Browser evidence. Backend and Vendor feature edits remain uncommitted on their existing branches. No app commit, push, story merge, or release promotion was performed.

Post-Gate only: after explicit sign-off, remove the isolated synthetic local order and temporary buyer PAT recorded in the implementation report; then request/observe separate approval for each feature commit/push, each local feature-to-`order-response-isolation/main` no-ff merge, and each eventual `release-next` promotion. Do not promote Vendor without the commerce prerequisite disclosure recorded in the implementation/verification reports.

### Post-handoff audit closure — Luna (2026-10-06)

Status: D1–D3 implemented, verified and independently accepted against the original plan on 2026-10-06; see the final acceptance matrix in `TASK-order-response-isolation-verification.md`. The user approved the Verification Gate, wording corrections, feature delivery, story merges and release promotions. Bounded QA order/PAT cleanup completed with zero residue and other audited records unchanged. Backend and Vendor features are committed/pushed, each locally merged into its new story branch, and each story locally merged/promoted into `release-next`; refs are reconciled. See the paired verification report for full SHAs and checks.

This is a bounded completion of C1/C2/C4 inside this task, not a new story or architecture. Keep existing dirty feature branches and their verified commerce bases. Preserve the implemented scope, accounting, mutation, buyer, UI and vendor prerequisite boundaries. The auditor changed Brain only; independent findings/probes are in the analysis report's 2026-10-06 addendum.

#### D1 — finish explicit leaf normalization (C1)

Paths: backend `Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php`; existing OrderStoreAuthority/OrderResponseIsolation tests; existing Vendor order action/contract tests. Do not weaken the client schema or alter persisted snapshots.

1. Reproduce before fixing: `shippingInformation(['latitude' => 'north', 'longitude' => 'east'])` emits strings and `['latitude' => '1e999']` emits `INF`. Both conflict with the client's finite number/null/optional shape; non-finite values can also fail JSON encoding.
2. Handle latitude/longitude as their own complete branch. For a present coordinate, numeric input converting to a finite float is emitted as a number; null or malformed/non-finite input is emitted as null. Absent coordinates remain omitted. Other allowlisted destination fields stay unchanged; add no geographic range policy.
3. `variantAttributes()` currently uses `is_scalar()` for all named fields. It can emit `{uuid:'invalid-uuid', name:false, sku:123, size:42}`, which the strict consumer rejects. Keep the finite five-field allowlist. Emit name/sku/color/size only as string or null; emit uuid only as a valid UUID string or null. Omit invalid typed values rather than stringifying arbitrary data; retain null for an empty projected snapshot. Decode supported stored JSON once, preserving supported producer/factory values. Document the method's finite array-or-null return shape without a generic normalization framework.
4. Test valid numbers/numeric strings, null/absent/empty/malformed/overflow coordinates and valid/null/malformed variant leaves. Exercise full/scoped detail serialization and prove its JSON is encodable and parses with the actual strict client schema. Preserve supported uuid/name/sku and uuid/color/size producer shapes, empty snapshots and unknown-field omission/rejection.

#### D2 — finish named proof without changing commerce logic (C2)

Paths: existing `OrderResponseIsolationTest.php`, `OrderStoreAuthorityTest.php` as needed, `tests/order-management/orderResponseActions.test.ts` and `orderResponseContract.test.ts`. Extend current helpers/tests; no parallel fixture/test framework.

1. The current three-store fixture attaches refund B to collection A, creates returned refunds against pending allocations, omits the returned quantities/refund transaction effects, and lacks item-level refund policy snapshots. Repair the test-only fixture using existing coordinators/helpers where practical, or explicit state assembly that matches `OrderPaymentCoordinator`/`ItemRefundCoordinator` invariants. Each refund's collection/order/allocation/store must agree; returned quantities, status and ledger rows must match its lifecycle. Assert these fixture preconditions. Preserve original item totals/allocation amount arithmetic and one COD fee; refunds remain separate from original-sale totals. Do not redesign accounting, touch accepted prior commerce orders or generate additional runtime QA orders.
2. Extend the same three-store actor matrix with buyer and platform list assertions; current test has their detail branches only. Retain foreign-buyer/context/store denials already proved by existing tests.
3. Mutate hidden A2 and B delivery-item quantities/progress as well as their events/refunds/allocation/item values. Compare vendor A and operator list/detail business payloads before/after. Prefer separately named mutation stages so a hidden B case and an A2-hidden-from-operator case can be mapped to assertions; shared order identity/status remain fixed.
4. Complete exact key/negative fixtures at the named buyer, destination, store, variant, allocation, delivery-item/event and refund leaves. Independently inject forbidden root totals/counts/payment state and nested private fields into otherwise-valid detail/list fixtures. Cover full/scoped list action success, backend errors, malformed success, null payload/orders and stable diagnostic/no-private-value logging, alongside existing detail action tests. Retain cart checks and tests using Bun only. If any permitted empty list branch needs action handling, return its explicit fallback; never loosen strict isolation contracts.

#### D3 — evidence and original delivery gates (C4)

1. Run the existing relevant backend suite, complete Vendor `bun test`, normal TypeScript and touched lint/format/diff/unused audits after changes; apply changed-path containerized Pint. PHPStan's default `phpstan.neon.dist` paths are only `config` and `database`: also pass the five changed application paths explicitly to `vendor/bin/phpstan analyse --memory-limit=512M --no-progress`. The independent audit's explicit five-file run passes already; keep that coverage in subsequent verification.
2. Reload Octane after D1 changes and inspect real authenticated output for the affected leaf on the existing synthetic fixture. Use only that isolated fixture for any necessary reversible sample variations, restore its accepted values, and preserve its order UUID. Accepted earlier mixed-store Browser/actor proof is retained; repeat only the affected detail contract/rendering and status/scope boundaries needed after the fix. Never substitute a single-store screen. No native rerun is required for unchanged Consumer/mobile callers.
3. **Completed 2026-10-06:** paired reports separate earlier worker evidence from fresh checks, state PHPStan's configured-path limitation, correct the Browser list to one mixed-order row with two visible lines (42.35) and one visible line after store filtering (24.95), and include exact commands, refs, leaf/null rules and acceptance mapping.
4. **Completed through the Verification Gate:** present outcomes before cleanup/app commits. After explicit approval, follow the separately approved feature commit/push, each actual local no-ff feature-to-`order-response-isolation/main` merge, and each later coordinated `release-next` promotion. No new approval is implied by this audit; preserve vendor prerequisite disclosure and bounded fixture/PAT cleanup.

### Copy/paste continuation prompt for GPT Luna

Continue order-response isolation from Brain Active Context and section 11's **Post-handoff audit closure — Luna (2026-10-06)** in `REPORTS/TASK-order-response-isolation-plan.md`. Reconcile refs and preserve existing dirty backend/vendor feature work and accepted C1–C4 results. Implement only D1–D3 in order: finite/typed coordinate and variant output with strict producer/client proof; coherent three-store refund fixture plus missing list/delivery-item/negative/action assertions; then targeted actual HTTP/Browser revalidation and corrected paired evidence. Reuse existing helpers, scripts and the recorded synthetic order; do not restart tenancy, rewrite accounting, repeat completed slices or create another QA order. Include explicit PHPStan paths because its default config excludes Modules. Present the Verification Gate before fixture cleanup or app commits. Feature commit/push, each actual local feature-to-`order-response-isolation/main` merge and each later `release-next` promotion keep their separate approvals.
