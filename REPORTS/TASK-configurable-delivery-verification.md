# Configurable delivery — Slice A verification

Date: 2026-10-06  
Mode: APPLY / Verification Gate passed with user approval  
Plan: `REPORTS/TASK-configurable-delivery-plan.md`  
Implementation: `REPORTS/TASK-configurable-delivery-implementation.md`

## Problem statement

Verify Slice A's tenant/store policy persistence, authorization, permission registration, Vendor contract parity, and regression boundaries before cleanup and feature commits.

## Confirmed facts

- Backend feature commit `15d5e95268ad4218d12745dce8f1fb34a8368307` and Vendor feature commit `571a50c76f75a488da95b3c01035dfec273304f9` are on their dedicated feature branches and based on the locally reconciled story tips.
- Both application worktrees are clean after those commits.
- Backend story and `release-next` refs remain at `44530875f6664ece6a4cea3c119f7734a630c098`; Vendor story and `release-next` refs remain at `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`.

## Assumptions

- Browser verification is not required for the Slice A backend/API foundation. Vendor management toggles are type-checked and schema-tested; full configuration UI proof belongs to later planned slices.
- Consumer, mobile, and infra are unchanged in Slice A.

## Root cause analysis

The pre-slice application had no tenant/store policy records or product/fee grant capabilities. The verification therefore focuses on the new authoritative API boundary and ensures existing tenant selection, team-scoped permission cache behavior, membership management, and delivery execution remain correct.

## Affected modules and acceptance evidence

- **A1 — tenant isolation and denial:** the new feature test verifies forged tenant selection, foreign store access, vendor write denial, and no foreign policy-row mutation.
- **A2 — defaults, inheritance, versions, and validation:** tests cover unconfigured state, tenant save, stale-version conflict, unknown keys, tenant and effective inherited preparation bounds, tenant surcharge caps, store override, and inherited projection.
- **A3 — permission cache isolation and revocation:** tests grant and revoke the two named capabilities, switch one multi-tenant vendor's membership view across tenant teams, verify the foreign tenant remains ungranted, and verify the registrar resets to platform scope.
- **A4 — permission registration and schema:** enum discovery test confirms both delivery permission names; fresh feature-test migrations and HTTP routes exercise the records and controllers. Vendor strict schema tests verify the membership grant fields and both store-policy update response variants.

## Verification outcomes

- Backend focused and regression command: **19 passed / 165 assertions**, including the new API tests, permission discovery, tenant membership, tenant context, and existing delivery operations.
- Explicit PHPStan analysis over **all touched production Module paths**: **no errors**. The initial broad invocation also included Pest tests and produced test-helper typing diagnostics; the final production-path analysis is green, and no test-file PHPStan result is claimed.
- Changed-path backend Pint: **passed**.
- Vendor `bun test tests/unit/TenantDeliveryPolicySchema.bun.test.ts`: **2 passed / 5 expectations**.
- Vendor `bunx tsc --noEmit`: **passed**.
- Touched-path Vendor ESLint: **passed**.
- Touched-path Prettier: **passed**.
- Backend and Vendor `git diff --check`: **passed** before commit.
- Residue scan: no unconsumed new production actions, missing route/migration registration, session TODO/FIXME, placeholder route, alias, or stray test artifact found.

## Residual risk / follow-up

- No Browser verification of tenant/store configuration forms: Slice A has not implemented those forms. Continue with Slice B's resumable vendor product-delivery authoring step; do not claim this foundation exposes a complete delivery setup UX.
- Backend and Vendor feature commits are not pushed. Do not merge to either `configurable-delivery/main` until separately approved; do not change either `release-next` without separate approval.
- No consumer quote, checkout fee, promise snapshot, or payment-provider behavior is implemented in this slice. COD remains the only operational payment method.

## Verification Gate record

The user approved the verified Slice A outcome in-session. Cleanup, evidence updates, and local backend/Vendor feature commits are complete. The approval does not authorize the separate story merges or a release promotion.
