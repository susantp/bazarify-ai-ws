# Product-authoring P7 commerce contract gate implementation

## Problem statement

P7 needed a provider-neutral payment/refund boundary for the existing
item-level cancellation flow without integrating an external gateway or
activating wholesale consumer purchasing.

## Confirmed facts

- Backend phase branch: `product-authoring-pluggable-families/p7-commerce-contract-gate`.
- Backend implementation commit: `469dd37`, pushed to its upstream branch.
- `PaymentCollector` and the existing `PaymentRefundProcessor` are the
  provider-neutral boundaries.
- `CashInHandPaymentAdapter` is the only concrete provider and implements both
  collection and refund behavior without calling an external service.
- `OrderPaymentCoordinator` records idempotent collection transactions and
  marks cash orders paid only after successful collection.
- Item refunds remain guarded by payment state and increment refunded quantity
  only after provider success.
- Future payment methods fail closed because no concrete adapter is registered.
- No migration, public payment route, or client response DTO was added in this
  slice; the existing payment transaction migration remains the persistence
  authority.
- Wholesale consumer purchasing remains disabled.

## Assumptions

- Cash-in-hand collection is the only approved payment behavior for the
  current local commerce contract.
- External payment integration will later implement the same interfaces rather
  than bypassing the order coordinator.
- Existing client order schemas remain valid because this slice adds no public
  response shape.

## Root cause analysis

The previous P7 slice introduced item-level refund coordination and payment
transaction persistence but left the provider boundary unavailable. That made
successful cash settlement impossible and could not distinguish a safe future
provider from an unsupported payment method.

## Affected modules

- `Modules/OrderManagement`: collection/refund contracts, DTOs, coordinator,
  cash adapter, service bindings, and contract tests.
- `Modules/ProductManagement`: controller return-type declarations and secure
  temporary-file materialization required by the backend architecture gate.
- `Modules/OrderManagement` inventory test fixture: explicit variant price and
  zero client shipping input so the test reflects backend-authoritative
  checkout totals.

## Solution strategy

Keep transport and domain orchestration provider-neutral. The order coordinator
owns payment-method eligibility, idempotency, transaction persistence, and
order-state mutation. The adapter owns provider behavior. Cash-in-hand returns
deterministic internal transaction identifiers and no external side effect.

The existing item refund coordinator remains the single item-level refund
authority. It accepts a refund only for a paid order, delegates to the injected
refund processor, and mutates refunded quantity only after success.

## Side effects

- COD/cash orders can now be collected and refunded internally through the
  tested boundary.
- CARD, wallet, bank-transfer, and other future methods remain unavailable
  rather than being falsely treated as payable.
- Product-import download actions now declare their legitimate streamed/binary
  response unions, and import file materialization uses UUID paths with atomic
  creation and failure cleanup.
- No consumer, vendor, or mobile schema changes are required for this internal
  boundary.

## Verification steps

See the paired report:
`REPORTS/TASK-product-authoring-p7-commerce-contract-gate-verification.md`.
