# Product Authoring — Cross-Repository Retail Contract Verification

Date: 2026-08-24
Status: static and live-boundary contract audit passed; release verification remains open

## Problem statement

Resume the product-authoring checkpoint by checking that the retail-only
authoring-profile rollout did not widen consumer or mobile commerce contracts,
leak vendor authoring metadata into public payloads, or change product/cart/
order/SKU semantics.

## Confirmed facts

- Backend category authoring context is vendor-facing and category-authorized.
  Backend product create/update resolves the category profile and strategy;
  client-supplied type/profile values do not select persistence authority.
- Backend focused authoring, import, and product regression tests passed: 39
  tests and 213 assertions.
- Vendor schemas and bootstrap types consume the category-owned retail profile
  and capability metadata. Product SKU remains distinct from variant SKU.
- Consumer product/category schemas do not consume `authoring_profile` or
  authoring capabilities. Consumer cart/order schemas preserve product SKU and
  variant SKU identity.
- Mobile product, cart, and order types remain retail-shaped and do not consume
  authoring-profile metadata. No mobile source changes were made.
- A repository-wide search of the current backend story producer, vendor P5
  consumer, consumer BFF, and mobile source found `product-authoring.v1`,
  `ProductAuthoringSchema`, `authoringSchema`, and `authoring_profile` only in
  the backend producer/tests and vendor authoring boundary. Consumer and mobile
  returned no matches and therefore require no schema update for this
  vendor-only contract.
- The live vendor boundary was exercised with the independent multi-category
  persona against the authorized category context: the vendor page reached
  `/products/create` and rendered both assigned verification categories. This
  confirms the producer-backed category authority is consumed by vendor only;
  it does not widen consumer/mobile public catalog contracts.
- Existing `retail | wholesale` client type unions are compatibility residue;
  the backend still rejects unsupported `wholesale`, and no new family is
  activated by this rollout. Do not treat those enum members as activation.

## Verification evidence

- Backend focused suite: 39 passed, 213 assertions (existing checkpoint
  evidence), plus the independent persona seeder test passed with 15
  assertions on the P5 support branch.
- Consumer Biome formatting: passed.
- Consumer ESLint: passed.
- Consumer TypeScript with incremental output disabled: passed.
- Vendor P5 browser checks passed for no-store, incomplete, ready, and the
  independent multi-category persona through the Playwright API. No consumer or
  mobile contract edits were needed.

## Residual risk

- Mobile dependencies are now installed successfully from `bun.lock` with
  `bun install --frozen-lockfile`; Expo, Prettier, and
  `prettier-plugin-tailwindcss` are available and no tracked files changed.
- Mobile executable verification still has separate pre-existing failures:
  Prettier reports 35 files with formatting drift; ESLint 10 crashes because
  `eslint-plugin-react@7.37.5` supports ESLint only through 9.7; TypeScript
  reports existing app/test typing errors; and Expo Doctor reports four SDK
  patch mismatches plus package metadata warnings. Full findings and the
  deferred remediation sequence are recorded in
  `REPORTS/TASK-mobile-expo-health-remediation.md`.
- The canonical retail import browser walkthrough is complete under
  `TD-PA-001`; its backend fix and evidence are recorded in
  `REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`.
- A clean vendor production-build rerun remains deferred as `TD-PA-002`, and
  the current ProductManagement PHPStan baseline is separately tracked as
  `TD-PA-004` with 363 findings on the current backend story baseline.
- The bundled Playwright Chromium cache is incomplete on this machine; the
  relevant browser checks passed through Playwright using the complete local
  Chrome executable via `PLAYWRIGHT_EXECUTABLE_PATH`. This is tracked as
  browser-runtime debt, not a product-contract failure.
- Final release verification remains open until the mobile checks are repaired
  or formally accepted. These remediations should be handled as a separate
  mobile dependency/type/formatting slice, not silently folded into the
  product-authoring phase.

## Decision

The following decision reflects the report-time topology; the 2026-08-25
reconciliation addendum records the later story merges.

No backend, vendor, consumer, or mobile contract code changes were required
from this audit. The pluggable-family story remains retail-only. The accepted
retail vendor P3/3A phase was merged into the backend story as `e64189c` and
the vendor story as `7dfba44`; `release-next` remains untouched. Deferred
import/build/mobile remediation remains separately documented.

## Git/Brain reconciliation addendum (2026-08-25)

The current refs supersede the earlier checkpoint wording: vendor P5
`d070117` is merged into vendor story `e9096f8`, and backend multi-category
support `815c343` is merged into backend story `ef48eb5`. The evidence in this
report covers those merged commits. Vendor `release-next` (`ba17fba`) and
backend `release-next` (`df7fa7f`) remain untouched.
