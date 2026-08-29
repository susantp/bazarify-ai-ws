# P7 Verification Debt Checkpoint

Date: 2026-08-29
Status: documented for a dedicated cleanup slice; no further remediation is
included in the P7 cache or mobile dependency commits

## Purpose

This checkpoint records verification findings discovered after the focused P7
runtime work. The findings are persisted separately so a future continuation
does not lose them or incorrectly attribute baseline quality failures to the
P7 commerce contract implementation.

## Confirmed successful work

- Backend P7 cache/runtime fix is pushed as `ce3e687` on
  `product-authoring-pluggable-families/p7-commerce-contract-gate`.
- The focused cache regression passed with 2 tests and 9 assertions; affected
  backend regression tests passed with 35 tests and 163 assertions. Pint and
  targeted PHPStan passed. Repeated backend and consumer-BFF home-route checks
  returned HTTP 200.
- Mobile NativeWind is pushed as `e87a90e` on
  `product-authoring-pluggable-families/p7-commerce-contract-gate`. The lockfile
  resolves `nativewind` 4.2.6 and `react-native-css-interop` 0.2.6.
- The existing `react-native-safe-area-context` application code was preserved.
  Fresh iOS and Android native bundles no longer showed the SafeAreaView
  deprecation warning. No NativeWind-specific regression was observed.

## Backend full-suite residuals

The post-fix full backend suite completed with 272 passed, 3 skipped, 3
failed, and 1,528 assertions. The failures are separate baseline debt:

1. `Tests\\Architecture\\ArchTest`: `ProductImportController` returns a
   `StreamedResponse` while the architecture rule expects a `JsonResponse` or
   `ResponseDTO`.
2. `Tests\\Architecture\\PresetTest`: `tempnam` is forbidden in
   `ProductImportPreflightValidator`.
3. `Modules\\OrderManagement\\Tests\\Unit\\Services\\CreatorInventoryReservationTest`:
   the expected grand total is `1535.0`, while the test received `888.82`.

These failures must be triaged independently. Do not loosen architecture rules,
silence preset findings, or alter order totals merely to make the P7 gate green.

## Mobile residuals

The NativeWind/SafeAreaView change is complete, but repository-wide mobile
health remains a separate remediation item:

- `bun run lint` reports the missing `@testing-library/react-native` import in
  `components/__tests__/UnitTest/Header-test.tsx`, existing formatting drift in
  `components/home/cards/FlashDealCard.tsx`, and existing unused-variable
  findings.
- `bun run format:check` reports existing drift in
  `components/home/cards/FlashDealCard.tsx` and
  `modules/product/schemas/responsePayloads/HomeCategoriesPayloadSchema.ts`.
- `bunx tsc --noEmit` reports the missing `@testing-library/react-native`
  package, missing `specialSale`/`price` fields in the product type used by
  `components/product/SpecialSaleBanner.tsx`, and the `TAttributeValue` versus
  `IAttributeValue` export mismatch in `modules/product/types/attribute.ts`.
- `bunx jest --runInBand --watchAll=false` cannot start because
  `@testing-library/react-native` is missing.

These findings are covered by the broader
`REPORTS/TASK-mobile-expo-health-remediation.md` and are not caused by the
NativeWind version update based on the dependency-only diff and clean native
bundle checks.

## Cleanup policy and resume order

Treat this as a dedicated verification-debt cleanup slice. Keep it separate
from P7 product behavior, the cache serialization boundary, and the NativeWind
dependency commit. On resumption:

1. Triage and fix the three backend full-suite failures in bounded commits,
   preserving the existing architecture and contract rules.
2. Create a separate mobile remediation branch, restore the missing test
   dependency/types, then fix strict TypeScript and formatting/lint findings in
   bounded changes.
3. Rerun the relevant focused checks and the broader backend/native gate after
   each bounded slice; update this checkpoint with commit-mapped evidence.

No release-next merge, wholesale branch merge, or wholesale dependency cleanup
is authorized by this checkpoint. The next work session must explicitly choose
which cleanup slice to begin.
