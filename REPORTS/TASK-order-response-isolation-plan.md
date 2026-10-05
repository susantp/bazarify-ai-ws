# Tenant/vendor order response isolation — Luna implementation handoff

Date: 2026-10-05. Mode: PLAN_ONLY. Status: ready for Luna; no application implementation or runtime verification performed by the planning worker.
Canonical Brain plan: REPORTS/TASK-order-response-isolation-plan.md. The user explicitly authorized a direct GitHub documentation commit because the local machine is unavailable. This approval does not authorize application implementation by the planning worker or release promotion.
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
4. Read this committed plan from the Brain REPORTS path and track the implementation task in ACTIVE_CONTEXT under the existing lifecycle. Use dedicated backend/vendor feature branches rooted in verified appropriate story/release refs; inspect before reusing branches. Suggested story stem: order-response-isolation/main. Do not force-move existing refs.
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

### Copy/paste prompt for GPT Luna

Implement the attached PLAN_ONLY handoff "Tenant/vendor order response isolation" using the Bazarify Brain lifecycle. Read REPORTS/TASK-order-response-isolation-plan.md first, then reconcile local/upstream sibling refs and unrelated work before application edits. Fix the API response boundary in backend and its vendor contracts/UI: tenant actors receive only authorized-store summaries, items, allocation amounts and delivery details. Use backend-resolved scope, explicit allowlists, strict scope-discriminated schemas and mixed-order noninterference tests. Preserve buyer/platform full-order authority and existing accounting/mutation rules. Audit and remove aggregate payment-status leakage from scoped cash-receipt replies. Follow the exact acceptance matrix, container/runtime and browser checks in the plan. Report implementation and verification, then stop at the Verification Gate; do not commit, push, merge or promote release-next without the required explicit sign-off. Do not spawn additional workers.
