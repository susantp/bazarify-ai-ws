# TD-PA-001 — Retail import browser verification

Date: 2026-08-21  
Status: completed on the isolated backend verification branch

## Problem statement

The product-authoring rollout required a browser-level retail import check for
the canonical ready-vendor persona. The first valid fixture was rejected even
though the selected category was authorized and sellable. The walkthrough also
needed to prove the invalid-row feedback, queue processing, image/variant
persistence, idempotency, and cleanup behavior.

## Confirmed facts

- The browser used `vendor.larashops.local:3001` and the seeded ready vendor
  `vendor.store.categories@bazarify.local`.
- The vendor store was `Verification Store With Categories`, with two
  authorized sellable categories and a ready onboarding state.
- Both canonical verification categories have no linked specifications.
- The live import guide correctly emits `{}` for a category with no linked
  specifications, but the preflight parser treated an empty JSON object as a
  list and the validation rule required a non-empty array.
- The invalid browser fixture used the known unsupported `Green` value for the
  `Verification Color` attribute and was rejected before processing.

## Root cause analysis

`decodeJsonObject()` used associative JSON decoding. PHP represents both an
empty JSON object (`{}`) and an empty JSON array as an empty PHP array, and
`array_is_list([])` therefore rejected the valid object. The unconditional
`min:1` rule also did not reflect categories whose authoring profile has no
linked specifications.

## Affected modules

- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/ProductImport/ProductImportControllerTest.php`

## Solution strategy

- Decode JSON objects as `stdClass`, preserving the distinction between `{}`
  and `[]`.
- Keep a blank `specifications_json` field invalid.
- Allow `{}` when the selected category has no linked specifications.
- Continue requiring at least one linked specification when the category
  declares specification options.
- Add a regression test for an authorized sellable category without linked
  specifications.

No authorization, readiness, product-family activation, consumer, mobile, or
`release-next` behavior was changed.

## Verification evidence

- Focused empty-specification regression: 1 test, 6 assertions passed.
- Product import idempotency regression: 1 test, 11 assertions passed.
- Complete `ProductImportControllerTest`: 33 tests, 181 assertions passed.
- Browser valid flow: upload → ready validation → queued processing →
  completed, 1 row succeeded and 0 failed.
- Browser invalid flow: 1 row rejected with the expected unsupported attribute
  value and allowed-value suggestion; processing remained unavailable.
- PostgreSQL verification found exactly one temporary draft product, one
  variant with stock 7, one product image, and one variant image after the
  valid flow.
- Repeated-process idempotency is covered by the automated regression; no
  duplicate product or variant was created.
- Completed import artifacts were removed by the processor. The temporary
  product, import rows, import records, image links, generated image directory,
  and fixture directory were then removed by exact-target cleanup.
- Explicit-file containerized Pint passed. The standard `--dirty` form could
  not run because the serving container does not mount Git metadata.
- `git diff --check` passed.
- Backend commit `9319fec` was pushed to
  `product-authoring-pluggable-families/td-pa-001-retail-import-verification`.

## Residual risk and follow-up

- `TD-PA-002`: rerun a clean vendor production build when it is safe to stop
  the active development server.
- `TD-PA-004`: establish and burn down the ProductManagement PHPStan/Larastan
  baseline. The full analysis currently reports 368 existing findings; the
  touched validator reports 7 existing findings at unrelated lines. This
  phase introduced no new static-analysis finding in the changed lines.
- The browser walkthrough covered the canonical one-row valid and invalid
  packages. Grouped multi-row processing and replay behavior remain covered
  by backend tests, not by this manual browser session.
- `REPORTS/TASK-product-authoring-cross-repo-contract-verification.md` remains
  the authority for the final vendor/consumer/mobile release contract audit.
- Mobile health remediation remains separately tracked in
  `REPORTS/TASK-mobile-expo-health-remediation.md`.

## Continuation

Resume from this report and
`REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md`. Do not
merge this phase into the story branch or `release-next` without a separate
explicit approval after reviewing the phase merge gate.
