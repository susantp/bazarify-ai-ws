# Product-authoring P8.3 — family-aware import processing implementation

## Problem statement

P8.2 defined retail and wholesale import contracts, but the import path still
hard-coded retail preflight and persistence. P8.3 needed to connect the
contract registry to profile-aware grouping and processing while preserving
retail behavior and making wholesale MOQ persistence atomic with its product
group.

## Confirmed facts

- Backend phase baseline was P8.2 commit `e1bad7f`.
- The canonical backend is `/Users/apache/techbizz/bazzarify/src/backend`.
- Retail import already owns grouping, media, SKU, idempotency, and row-error
  behavior that must remain compatible.
- Wholesale import capability and activation remain disabled by the profile
  gate until the guarded activation slice.

## Assumptions

- Family adapters may add family-owned row validation, grouping fingerprints,
  and payload mapping without changing the public normalized-row shape.
- Wholesale MOQ is persisted through the existing wholesale strategy and the
  processor's group transaction; no new migration or client payload is needed.

## Root cause analysis

The registry was descriptive only. Preflight did not resolve a family adapter,
and processing always constructed a retail payload and called the retail
strategy. That left the family seam disconnected and made enabling wholesale
unsafe.

## Affected modules

- Product import family adapter contract, registry, retail and wholesale
  adapters.
- Family-aware preflight and processor orchestration.
- Product persistence strategy contract and wholesale strategy extension write.
- Product authoring profile resolver and registry tests.

## Solution strategy

Resolve the registered contract and adapter once for each grouped import,
resolve the category profile once for that group, validate family-owned fields,
map the normalized payload, and dispatch through the strategy registry. Keep
the existing transaction around product and extension persistence and retain
retail as the default compatibility path.

## Side effects and safeguards

- Retail headers remain order-independent and retail grouping/media/SKU/
  idempotency behavior remains unchanged.
- Invalid or mixed wholesale MOQ values fail before persistence.
- No wholesale capability flag, category activation, release merge, or client
  surface was enabled.
- Existing products and profile authority remain backend-owned.

## Verification steps

See the paired verification report for automated and in-app browser evidence.
