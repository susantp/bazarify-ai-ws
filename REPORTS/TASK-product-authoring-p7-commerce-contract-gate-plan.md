# Product-authoring P7 commerce contract gate plan

## Problem statement

P6 added the first non-retail authoring family, `wholesale`, with a backend-owned
minimum-order-quantity (MOQ) extension and a vendor create/edit flow. P7 must
decide and verify whether that family can be exposed to consumers without
letting retail assumptions, client-supplied money, or incomplete order
snapshots become a second business authority.

This report began as a `PLAN_ONLY` checkpoint. It is now the active P7
implementation record: the approved backend contract slice is being built on
the dedicated phase branch, while wholesale consumer purchasing remains
inactive until the complete verification gate.

## Approved P7 baseline (2026-08-29)

The following defaults are approved as the first configurable P7 policy. They
are baseline policy values, not hardcoded wholesale-only behavior:

- MOQ is enforced per product/variant order line during cart actions and
  checkout.
- Pricing and totals are always resolved and validated by the backend.
- Mixed carts are allowed when family/category compatibility policies permit;
  fulfillment is grouped internally without making the client own grouping.
- Orders preserve immutable product, family, profile, variant, seller, price,
  and applied-policy snapshots.
- Cancellation and refund behavior is item-level and expressed through
  policy-driven state transitions.
- Fulfillment reuses the existing inventory and shipping lifecycle by default.

Family/category policy resolution must supply these values at the backend
boundary. The initial wholesale implementation may use the approved defaults,
but must not scatter `ProductType::WHOLESALE` conditionals through cart/order
code or make a future family repeat the implementation. Policy changes must be
explicit, versionable, and represented in the immutable order snapshot used for
later fulfillment, cancellation, refund, and display decisions.

## Confirmed facts

## P7 implementation checkpoint (2026-08-29)

Phase branch: `product-authoring-pluggable-families/p7-commerce-contract-gate`,
created from backend story commit `1a2c115`. The pushed backend checkpoint is
`8b1c0cf`. The slice adds a typed family/category commerce policy, server-side product and
variant purchase-line resolution, cart add/increment/decrement MOQ enforcement,
backend-authoritative product identity and price, policy-driven mixed-cart
compatibility, an additive immutable `order_items.commerce_snapshot` JSONB
column, checkout revalidation, and a tested consumer product-detail commerce
projection. The consumer BFF schema has intentionally not been changed yet:
consumer parity is now isolated on
`product-authoring-pluggable-families/p7-commerce-contract-gate` from consumer
`main`, committed at `a2337ac`, and pushed. It adds the tested product commerce
projection, backend runtime family values, and the shared envelope's observed
structured validation-error branches. Wholesale purchasing remains disabled.

Evidence completed so far:

- P7 commerce contract tests: 8 tests / 43 assertions.
- Product detail and affected regression tests: 35 tests / 163 assertions.
- Containerized Pint: 587 files pass.
- PHPStan: no errors.
- `git diff --check`: pass.
- Local additive migration
  `2026_08_29_120000_add_commerce_snapshot_to_order_items_table` applied
  successfully; FrankenPHP/Octane workers reloaded afterward.

The real local FrankenPHP response sample for a temporary wholesale product
returned the standard envelope metadata
`{ "error": "", "executionTime": 0, "errorCode": 20000 }` and this exact
commerce payload:

```json
{
  "product_type": "wholesale",
  "minimum_order_quantity": 10,
  "enforce_minimum_order_quantity_on_cart": true,
  "enforce_minimum_order_quantity_on_checkout": true,
  "mixed_cart_mode": "compatible",
  "fulfillment_mode": "inventory_shipping",
  "cancellation_mode": "item_level_policy",
  "refund_mode": "item_level_policy",
  "can_purchase": true
}
```

The temporary product, variant, wholesale detail, and test user were removed
after capture.

## Runtime and cross-repository gate checkpoint (2026-08-29)

The local consumer app was started on `http://localhost:3001` only to confirm
its role. Its root renders `Under Construction`, which is expected for this
repository because it is the consumer proxy/schema boundary, not the buyer
UI. No buyer product, cart, checkout, order-history, or fulfillment UI is
expected there, and the browser captured no warning or error diagnostics.
Wholesale consumer purchasing remains disabled.

The actual buyer UI target is `bazzarify-app`. Its Expo web server reached
`http://localhost:8082` after restoring the already-declared dependencies from
`bun.lock`, but Metro then failed on the existing native-only
`react-native-pager-view` import used by the home image slider. The failure is
outside the P7 schema slice and prevents browser-based web verification of the
native buyer product/cart/checkout/order routes. Native simulator/device
verification remains pending; no purchase activation is inferred from the
web build failure.

Native runtime verification was then attempted on both supported local
targets. Android found the `Pixel_3a_API_34_extension_level_7_arm64-v8a`
emulator. `bun run android` launched the development client, but the JS bundle
failed on `react-native-reanimated` resolving
`semver/functions/satisfies`; `bunx expo run:android --no-build-cache` then
stopped in Gradle settings because Expo autolinking returned a non-zero Node
process. The direct autolinking command exposes the underlying
`commander_1.default.version is not a function` mismatch. iOS found the
`iPhone 15 Pro` simulator and launched its development client, but the same
Reanimated `semver` failure blocked the JS bundle; `bunx expo run:ios
--no-build-cache` could not complete CocoaPods because the autolinking JSON
was empty after that same command mismatch. `bun install --frozen-lockfile`
restored the declared packages without tracked manifest changes, but did not
resolve this local toolchain/dependency-layout issue. Neither platform has
completed a native buyer-flow run yet.

The vendor audit found no consumer-commerce or order-refund projection that
needs a P7 change in this slice. Vendor remains an authoring/order-operator
consumer. The consumer proxy and mobile app are the buyer contract consumers;
the mobile app owns the buyer product/cart/order UI and consumes the consumer
proxy. The consumer and mobile P7 schema changes are already isolated on their
dedicated phase branches and do not activate purchase behavior. Runtime
verification remains pending until the native app can run on a supported
simulator/device or its web-only native modules have an approved adapter.

The remaining implementation boundary is refund authority. The backend has
item quantity/status placeholders but no payment transaction persistence,
processor interface, refund endpoint, or approved actor/timing policy. A
future refund slice must add a typed processor boundary and idempotent
transaction record, authorize item-level policy transitions, and increment
`qty_refunded` only after the processor confirms success. Until then, refund
must remain unavailable/closed rather than producing a false financial state.

The wholesale fulfillment test at `8b1c0cf` confirms that the approved default
reuses `ItemFulfillmentUpdater`: canceling the remaining quantity at item level
releases the existing inventory reservation and projects the aggregate order to
`canceled`. No parallel wholesale fulfillment lifecycle was introduced.

Refund remains an explicit implementation boundary. The backend currently has
`qty_refunded`, `PaymentStatus::REFUNDED` / `PARTIALLY_REFUNDED`, and a refund
transaction enum, but no payment-transaction model, gateway/processor
interface, refund endpoint, or actor/timing policy. P7 must add that contract
before marking an item refunded; changing `qty_refunded` without a payment
authority would create false financial state.

Known remaining P7 work is not silently closed: the backend still has no
consumer refund/payment-transaction contract, and the broader cross-repository
consumer/vendor/mobile response audit, browser verification, and activation
gate remain. Consumer source typecheck passes after temporarily excluding and
restoring stale ignored `.next` route-validator output; the generated output
references routes absent from the checked-out source and must be regenerated by
the normal Next development/build flow.

### Backend

- `ProductType` declares `retail`, `wholesale`, and `virtual`. Wholesale has a
  persistence strategy and a one-to-one `wholesale_product_details` extension
  containing `minimum_order_quantity`; P6 verification confirmed the extension
  persists and hydrates on vendor edit.
- The product model already owns `type`, SKU, store/category/profile identity,
  variants, inventory projection, and `can_purchase`. The active authoring
  profile remains the backend authority for family selection.
- Consumer product detail currently loads images, variants, and brand through
  `Modules/Consumer/app/Services/ProductService.php`, but does not load the
  wholesale detail. Its product projection therefore cannot currently explain
  MOQ to a buyer.
- Cart add and increment routes validate identifiers and check variant stock,
  but `StoreCartItemRequest` accepts `name`, `sku`, `unit_price`, discounts,
  taxes, shipping, and `row_total` from the request. The cart stores those
  values and recalculates arithmetic from them. The backend does not yet
  resolve the authoritative product price/family/MOQ for the cart line.
- Inventory checks require a concrete variant on add, increment, and order
  creation. The checkout creator locks the variant and reserves stock, but it
  does not apply a family-specific MOQ rule or persist a family/profile/MOQ
  purchase snapshot on `OrderItem`.
- The order creator creates a draft order, snapshots common item data and
  variant attributes, and reserves inventory. Fulfillment currently supports
  item-level `ship_remaining` and `cancel_remaining` actions and projects
  aggregate order status from item quantities.
- Existing order/payment status models and inventory reservation states are
  present. No backend consumer cancellation/refund/dispute contract was found
  in the current Consumer or OrderManagement routes; the existing return UI is
  not evidence of a persisted backend workflow.

### Consumer BFF

- The consumer BFF proxies product, cart, order placement, order history, and
  tracking endpoints through `src/app/api/v1/consumers/**` and validates the
  shared envelope before returning it.
- Consumer product schemas already accept `retail` and `wholesale`, but the
  product detail shape has no wholesale purchase terms such as MOQ.
- Consumer cart and order schemas mirror generic line quantities, variant
  attributes, inventory availability, and money totals. They have no explicit
  family purchase contract or order-line family snapshot.
- The BFF is a transport/schema boundary only; pricing, MOQ, availability,
  order transitions, and fulfillment must remain backend-owned.

### Vendor and mobile

- Vendor P6 authoring is complete and does not yet own consumer purchase rules.
  Vendor order schemas and order screens will need an audit if order payloads
  gain an explicit family snapshot or new fulfillment semantics.
- Mobile consumer flows use the required `mobile → consumer → api` graph. Cart,
  product detail, checkout, order history, and tracking screens consume the
  consumer contract; mobile must not call the backend directly or reimplement
  MOQ/pricing rules.

## Root cause / contract gap

P6 established a family-aware authoring boundary, but P7 has not yet extended
that boundary into the purchase lifecycle. The current flow can technically
carry a `wholesale` product type while still behaving as if every product is a
retail, variant-backed line and while accepting client-provided money fields.
An enum value and a successful authoring response therefore do not establish
consumer sellability.

## Decisions already approved for implementation

1. **MOQ feedback:** implement one consistent backend-owned response for
   below-MOQ add, increment, and checkout while keeping the per-line policy
   configurable.
2. **Canonical price:** define the request shape around stable product/variant
   identity and make the backend resolve price, SKU, product name, family, and
   purchase terms. Client money fields must not become authoritative.
3. **Product projection:** define the buyer-facing purchase contract for each
   sellable product, including family/type, minimum quantity, variant
   selection, availability, price, and the reason a product cannot be bought.
4. **Mixed-cart compatibility:** implement a policy decision that allows
   compatible retail/wholesale and multi-store lines and rejects incompatible
   combinations with an envelope error; preserve existing multi-store order
   behavior unless a policy requires a split.
5. **Order snapshot:** implement the minimum immutable product, family, profile,
   variant, seller, price, and applied-policy snapshot needed for later display,
   fulfillment, cancellation, and refund decisions.
6. **Cancellation/refund:** define allowed actors, timing, quantity semantics,
   payment/refund state transitions, and the item-level policy-driven endpoint
   behavior. Do not imply support from a UI-only return screen.
7. **Fulfillment:** verify that wholesale reuses the existing item-level
   reservation, ship, and cancel lifecycle by default; add a family-specific
   adapter only if the approved policy requires it.

## Affected modules

- Backend ProductManagement: product projection, wholesale extension/profile
  resolution, sellability and family purchase contract.
- Backend Consumer: product detail projection, cart add/increment/decrement,
  checkout validation, cancellation/refund boundary if approved.
- Backend OrderManagement: canonical cart line, order-line snapshot,
  reservation, status, and fulfillment behavior.
- Consumer BFF: product/cart/order response schemas and proxy tests.
- Vendor: order/detail schemas and fulfillment UI only if the backend contract
  changes those payloads.
- Mobile: product detail, cart/checkout, order history, and tracking schemas or
  UI only through the consumer contract.
- Brain: this report, roadmap status, active context, change log, and relevant
  behavior-map evidence after verification.

## Solution strategy

Use a chunked vertical sequence on the current story branches. The backend
remains the sole owner of family purchase rules and money/availability
resolution; clients consume a typed projection.

1. **P7 contract freeze:** resolve the eight decisions above and record the
   approved wholesale purchase, cart, order, cancellation/refund, and
   fulfillment semantics in Brain before code changes.
2. **Backend purchase boundary:** add the smallest family purchase contract at
   the existing ProductManagement/Consumer/OrderManagement seams. Resolve
   product and variant identity server-side, enforce authorization/sellability,
   compute money server-side, enforce MOQ consistently, and preserve retail
   behavior. Add only the order snapshot fields required by the approved
   semantics; do not create a nullable family mega-table.
3. **Backend tests and live contract evidence:** cover wholesale and retail
   product projections, cart mutations, below/at/above-MOQ behavior, price
   authority, mixed-cart decisions, order snapshots, inventory reservation,
   cancellation/refund decisions, and fulfillment transitions.
4. **Consumer BFF parity:** update only the schemas required by real backend
   responses. Keep the shared envelope and payload-leaf parity; do not widen a
   union just because `wholesale` exists in an enum.
5. **Vendor/mobile projections:** update order and product/cart consumers only
   where the approved backend contract changes. Preserve `mobile → consumer →
   api`, stable React/native keys, and server-first backend authority.
6. **Browser and cross-repository gate:** exercise a seeded wholesale category
   and ready vendor through product detail, cart, checkout, order history, and
   fulfillment. Keep wholesale profile activation controlled until all
   required contract evidence passes.

Recommended phase branch: `product-authoring-pluggable-families/p7-commerce-contract-gate`.
No phase merge into the story branch or merge into `release-next` is automatic.

## Verification requirements

### Backend

- Focused tests for product detail, authoritative price/SKU/name resolution,
  cart add/increment/decrement, MOQ boundaries, checkout revalidation,
  inventory reservation, immutable order snapshots, and approved status/
  cancellation/refund/fulfillment semantics.
- Retail regression tests remain green; unsupported families continue to fail
  closed; inactive profiles cannot become sellable through an enum alone.
- PHPStan/Larastan, containerized Pint, `git diff --check`, migration status,
  and Octane reload after PHP changes.

### Consumer, vendor, and mobile

- Real backend responses parse through the consumer BFF and every affected
  vendor/mobile schema using the shared envelope contract.
- Type-check, lint, focused tests, and builds for every touched TypeScript
  sibling; audit stable keys for every changed list/table/collection.
- Verify no client computes authoritative price, MOQ, inventory, order status,
  cancellation, refund, or fulfillment decisions.

### Browser/runtime

- Seed or create one explicitly wholesale-configured category/profile and use
  the deterministic ready-vendor/consumer personas.
- Verify product detail communicates MOQ and sellability; below-MOQ, exact-MOQ,
  increment, refresh, checkout, order history, customer tracking, vendor order
  visibility, and item fulfillment.
- If cancellation/refund is approved for P7, verify its complete happy and
  rejected paths. If deferred, verify the API and UI make that capability
  unavailable rather than pretending it works.
- Inspect browser/device console output, duplicate React/native keys, network
  envelopes, and exact temporary data cleanup.

## Side effects and risks

- Tightening cart authority may expose existing clients that send client-side
  money fields; preserve a deliberate compatibility window only if it can be
  validated and remains backend-authoritative.
- Adding a required response field can break older consumers; use the existing
  explicit nullable/optional rollout rule only when an older producer is still
  served.
- Wholesale activation can change product search and product-detail results;
  keep normal seed profiles inactive until the complete gate passes.
- Family-specific logic scattered through cart/order controllers would recreate
  the enum-only architecture defect. Keep the contract behind the existing
  registry/profile and domain service boundaries.
- Changing order-line snapshots or status semantics affects vendor and mobile
  displays; the cross-repository contract audit is mandatory before activation.

## Documentation impact

- Update `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md` with the
  P7 planning checkpoint and, later, verified implementation evidence.
- Update `MEMORY/ACTIVE_CONTEXT.md` with the approved decisions and current
  branch/phase checkpoint.
- Update `MEMORY/change-log.md` only after an approved durable architecture
  decision or verified implementation.
- Update `MAP/behavior-map.md` only for verified preserved or changed behavior;
  do not record unresolved design questions as behavior.
- Update backend, consumer, vendor, and mobile runbooks/fixtures when their
  operating or contract boundaries change.

## Exact next safe action

Continue the backend-only P7 contract slice by adding evidence for reuse of the
existing item-level inventory/shipping fulfillment lifecycle and by defining
the missing refund/payment-transaction boundary. Then audit and update the
consumer, vendor, and mobile schemas against real backend responses, run the
cross-repository verification gate, and only after explicit approval consider
wholesale consumer activation. Do not merge phase work or touch `release-next`
before the P7 Verification Gate.

## P7 implementation and verification checkpoint (2026-09-02)

The provider-neutral payment/refund boundary is implemented and pushed on
`product-authoring-pluggable-families/p7-commerce-contract-gate` at backend
commit `469dd37`. `PaymentCollector` and `PaymentRefundProcessor` are the
stable interfaces; `CashInHandPaymentAdapter` is the only concrete provider.
`OrderPaymentCoordinator` records idempotent cash collection transactions,
marks cash orders paid after successful collection, and fails closed for
future payment methods without an adapter. `ItemRefundCoordinator` now has
verified cash refund behavior and refuses refunds before cash collection.

The same verified slice corrected the existing architecture gate for streamed
and binary product-import responses and replaced production `tempnam` usage
with UUID-named atomically-created temporary files with failure cleanup. No
new migration or public API response shape was introduced.

Verification passed: 47 focused tests / 392 assertions; full backend suite
279 passed / 3 skipped / 1,456 assertions; PHPStan; containerized Pint; and
`git diff --check`. Vendor typecheck, lint, and production build passed. The
canonical consumer-BFF checkout is unavailable on this machine, and native
TypeScript retains five pre-existing errors; both remain separate cleanup
items. No wholesale consumer purchasing is enabled, and no merge into the
story or `release-next` was performed.

Detailed evidence is paired in
`REPORTS/TASK-product-authoring-p7-commerce-contract-gate-implementation.md`
and `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-verification.md`.

### Next safe action

Keep wholesale consumer purchasing disabled. Restore the canonical consumer
BFF checkout and resolve native TypeScript debt in separate slices, then run
the cross-repository contract gate. Any later payment provider must implement
the existing interfaces and remain behind the order/payment coordinators.
