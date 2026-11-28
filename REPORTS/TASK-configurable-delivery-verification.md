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


## Slice B — product delivery authoring verification (2026-10-07)

### Problem statement and acceptance

Verify B1–B6 for the resumable delivery authoring step, policy-bounded overrides, versioned workflow migration, and preservation of direct/import/restore inheritance.

### Verification outcomes

- Backend focused suites, run through FrankenPHP from infra with `.env` and `env/.infra/.env`: **52 passed / 351 assertions** across `ProductDraftWorkflowTest`, `ProductDraftControllerTest`, `ProductManagementTest`, and `ProductImportControllerTest`.
- Explicit PHPStan analysis on all nine changed production Module paths: **no errors**. Module paths were passed explicitly because the default config excludes them.
- Changed-path Pint check across all touched PHP source, migration and test files: **passed**.
- Vendor `bun test tests/unit/ProductDraftSchema.bun.test.ts`: **2 passed / 3 expectations**.
- Vendor `bunx tsc --noEmit --incremental false`: **passed**.
- Touched-file ESLint and Prettier: **passed**.
- Backend and Vendor `git diff --check`: **passed**.
- In-app Browser reload of `/products/create`: six-step shell rendered human labels (`Category details`, `Options and inventory`, `Delivery settings`, `Images and media`, `Review`) and `Step 1 of 6 · 0 completed · 6 remaining`. Session actor was Platform Administrator; no product/draft mutation was performed, so this is shell evidence only, not vendor-authenticated save/resume proof.
- After the GitHub import-alias cleanup and final Backend story merge, the six focused backend files passed again: **55 passed / 401 assertions**. Explicit PHPStan on the changed controller path reported no errors, and changed-path Pint passed.

### Residue review

New backend model/service/migrations are referenced by Product, draft workflow, controller and tests; Vendor step/review components are imported by the existing draft form, and the schema is consumed by actions/hooks. No new TODO/FIXME or placeholder stub was found on touched paths. No temporary fixture was created. Implementation and verification evidence remain paired in the existing task reports.

### Residual risk and scope boundary

- Delivery progression intentionally requires an active tenant delivery policy. No Vendor tenant settings UI exists until Slice C; no policy-guard bypass was introduced.
- Browser did not exercise an authorized Vendor save/resume session.
- Quotes, public product delivery claims, checkout fees, snapshots, tracking estimates and non-COD collection remain later slices.

### Verification Gate and delivery

The user approved the Slice B Verification Gate, feature pushes and local feature-to-story merges. Initial feature push attempts returned GitHub `Internal Server Error`, but subsequent approved retries succeeded. Backend feature `61829f476184b0fe2532e41b1b1179e3e88803de` and Vendor feature `70887158219f5a66770e3b5aa285b96437a5e1c0` are pushed. Backend story `configurable-delivery/main` is `4ed272b8e2e6f0f6a637a78f07d74cf240914195`; Vendor story is `d411799c7821c945a19907c9094a94001151afc6`. Both story merges were performed locally with `--no-ff`, pushed from their destination branches, and reconciled: local, tracking and live feature/story SHAs match, the current feature tips are story ancestors, and worktrees are clean. Backend received an identical one-line import-alias cleanup on the feature and story via GitHub after initial push; the exact current feature tip was merged into story to preserve ancestry. After that edit, six focused Backend test files passed (55/401), explicit PHPStan on the changed controller path reported no errors, and changed-path Pint passed. Backend `release-next` remains `44530875f6664ece6a4cea3c119f7734a630c098`; Vendor `release-next` remains `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`. No release promotion was performed.

## Slice C — quote engine and native product estimate verification (2026-11-25)

### Acceptance results

- **C1 — coverage:** backend quote feature tests prove postal > city > region > country resolution, case/whitespace normalization, explicit missing-destination and out-of-coverage statuses, and no guessing. Policy validation checks equally-specific selectors; an added tenant-policy API regression submits a duplicate rule, receives **422**, and confirms no tenant policy row was persisted.
- **C2 — estimate windows:** deterministic clock tests prove local-time cutoff at Kathmandu 17:00, seconds-bearing database cutoff handling, next-working-day processing, weekend skip, and zero-preparation window behavior.
- **C3 — fee arithmetic:** feature tests prove the service resolves one base fee, waives the base at the configured merchandise threshold, applies the per-unit product surcharge, ignores a forged client amount, and returns explicit unavailable status at stock/quantity boundaries. Calculator tests cover multiplication and addition overflow before unsafe output.
- **C4 — public projection and product families:** one feature dataset for each supported product family (retail and wholesale) exercises the strict finite payload; an exact key assertion excludes private policy fields. A single auto-resolved/default variant supports optionless preview; selected variants and unavailable options are separately exercised. Consumer and Mobile use strict discriminated Zod quote payloads.
- **C5 — user flow:** prior in-app Browser evidence shows the signed-in tenant admin saved tenant policy and a store override (`Delivery settings saved`; persisted store policy version 1 and max preparation 1). Prior Android evidence shows NP quote dates **2026-11-26–2026-11-27**, fee **NPR 2.50**, US destination unavailable, and after tenant policy deactivation the estimate becomes unknown with stale fee/date removed. The quote control uses the owned mobile design-system components and resets its estimate when product, variant, or destination changes.

### Verification outcomes

- Existing FrankenPHP/PostgreSQL/PgBouncer/Redis Compose services were reused and healthy; no stack recreation. Host probes after requesting elevated host access returned backend **200**, Consumer **200**, Vendor sign-in redirect **307**, and Metro status **200**. The initial ordinary-shell localhost probe was sandbox-blocked; the elevated host probe confirmed the live services.
- Backend focused suite, including quote, policy, and product availability tests: **9 passed / 110 assertions**. Explicit PHPStan passed on all six changed production Module paths (Modules are excluded from default config). Containerized Pint passed on all **8** changed backend PHP files. Backend tracked and new-file whitespace checks passed.
- Vendor `bun test`: **47 passed / 169 expectations**; `bunx tsc --noEmit --incremental false`, touched-path ESLint, corrected touched-path Prettier check, and diff checks passed.
- Consumer declared `bun run test`: **37 passed / 69 expectations**; `bunx tsc --noEmit --incremental false`, touched-path ESLint, Prettier and diff checks passed.
- Mobile declared `bun run test:bun`: **39 passed / 82 expectations**; `bunx tsc --noEmit --incremental false`, touched-path ESLint, Prettier and diff checks passed.
- Current live Consumer BFF POST for the existing QA product/variant/destination returned a valid enveloped `requires_configuration` status with `amount_minor`, estimate dates and timezone all null, matching the intentionally inactive tenant policy. A live `quantity: 0` request returned HTTP/envelope error code **422**, `payload: null`, and the field-keyed quantity validation message. Earlier paired live HTTP evidence also records the configured NPR 250-minor quote and unavailable US response.

### Residue and fixture state

- The residue audit passed: every new backend service/controller/schema/action/UI component has an external consumer or route registration. The old `PolygonFreeDelivery` component and its test were removed after caller tracing; `FREE_DELIVERY` remains only as the separate search filter enum. No touched-path TODO/FIXME or placeholder was found.
- The existing `slice-c-delivery-qa` fixture was retained through Browser, HTTP, and Android evidence capture with its policy inactive at version 2; it was removed only after the approved Verification Gate. No extra QA order was created.

### Verification Gate and story delivery — complete

The user approved the verified result on 2026-11-25 and then approved all four feature-to-story merges on 2026-11-26. Each merge was performed locally with `--no-ff`, verified, then pushed from its destination branch. Local, tracking, and live story refs match; each feature is an ancestor and all worktrees are clean.

- Backend feature `d8edb6bfba9f00bc1d9f53ca7af8d5918b03cdbb`; story merge `2d5bdab08fc9e0e2fd93f1e54c7f12f0a161b7f4`.
- Vendor feature `ee945f32db4c58631a074b1cabc0b5df974f54f2`; story merge `e5b99571fd890811dd2ce1384ae4d9f914a2f4e5`.
- Consumer feature `8b3c40ac107b5fe35f2c11cebf656a39a4700a29`; story merge `16be00075070706c649b92767a7f44ea6aea2bcc`.
- Mobile feature `ad3eef89e9ce3f709bde0febe31d0e9d002a4336`; story merge `8845280c026474eeea29822f89e276af731726db`.

Post-merge checks passed: Backend 9 tests / 110 assertions and 8-file Pint; Vendor 47 Bun tests / 169 expectations and TypeScript; Consumer 37 Bun tests / 69 expectations and TypeScript; Mobile 39 Bun tests / 82 expectations and TypeScript. Feature lint/format checks and merge diff checks passed. The first backend post-merge test invocation used an incorrect ProductManagement path and ran no tests; the exact Consumer module test path was located and the full intended 9-test suite then passed.

No `release-next` promotion occurred. Backend live/local release remains `44530875f6664ece6a4cea3c119f7734a630c098`; Vendor `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca`; Mobile `af7a97215777711080ff85a7485a61fffdeaabc6`. Consumer live `origin/release-next` remains `86f26ebf5db488018bba64e6bdcb178da108308c`, while its local `release-next` remains `06d058b3ecdc9b23a59bd2dec2b971437d465088`; the local/live discrepancy was left unchanged. Stop before Slice D and any release promotion.
## Slice D saved-address closure checkpoint (2026-11-28)

- Focused Backend Pest across `ProductDeliveryQuoteTest.php` and `CartDeliveryQuoteCheckoutTest.php` passed 8 tests / 108 assertions. Touched Pint passed on three PHP files. Explicit PHPStan passed for the production matcher. Direct analysis of the two Pest files also reported 32 test bootstrap/dynamic-model diagnostics and is not counted as green.
- After reloading Octane, Sol replayed Android checkout through the existing headless ADB and Metro session with a natively saved address showing `Nepal`. The confirmed preview showed NPR 2.50 delivery, NPR 9.29 before COD, and a December 1–3 arrival window. The earlier payment preview showed NPR 19.29 after the NPR 10.00 COD fee. The stale per-item zero charge was absent after reloading Mobile.
- The isolated preview buyer `01a22229-88ac-7347-b215-85916bc413e7` has zero orders. The original QA buyer has exactly one order, `01a218f5-7f86-7367-b958-64b1a8c8abf6`. Keep both fixtures through the Verification Gate. No second live order was placed.

## Slice D review corrections — Verification Gate

- Luna and Sol each ran the focused cart quote and checkout suite: 9 tests / 82 assertions. A 9.99 price retains the base fee at a 10.00 threshold, while 10.00 waives the base; the saved revision uses actual minor units. Tests cover proportional allocation, zero and unequal weights, overflow, stale quotes, saved Nepal, and field-specific 422 errors with no order creation.
- The same-store multi-line test asserts that all product and variant query events precede shared store reads. Sol reviewed the matching `lockForUpdate()` calls in production code. The suite uses SQLite and does not reproduce a concurrent PostgreSQL deadlock.
- The related delivery, inventory, refunds, and cash receipt suite passed 26 tests / 242 assertions. Touched Pint and explicit PHPStan on four production services passed. Octane reloaded after the final Backend patch.
- Mobile expiry and 409 recovery passed 6 focused Bun-wrapped Jest tests, TypeScript, formatting and lint. Lint reported 14 warnings in untouched files. Consumer's existing placement proxy preserves 409.
- Sol reloaded the Android app against the final backend and observed the saved Nepal address, confirmed NPR 2.50 delivery, and NPR 9.29 checkout total before COD. Earlier payment preview showed NPR 19.29 with COD. No second live order was submitted. Native expiry and conflict behavior use the focused automated proof.
- The user approved local commits, followed by feature pushes and story merges. Backend feature `125000a` merged into `4f1f37b`, Consumer `8789fb6` into `3de310b`, and Mobile `09ae62d` into `d8d665c`. Each story was merged locally with `--no-ff`, checked against its verified feature tree and pushed from the story. Local/tracking/live refs matched. No release branch was promoted.

## Slice E — saved delivery promises

- E1–E4: Backend Pest 39 tests / 483 assertions covered promise preservation after isolated product settings edits, buyer ownership, scoped order detail, legacy and malformed snapshots, and delivery, inventory, cancellation, refund and receipt regressions. PHPStan on four production paths and touched Pint passed. Octane was reloaded.
- Consumer Bun 43/82, Mobile declared Bun 39/82 plus tracking/date 7/9, Vendor Bun 49/173. Client typechecks and touched lint/format passed. Whole-project unused diagnostics remain outside touched paths.
- The Vendor in-app Browser displayed the original order's persisted Nov 30–Dec 2 estimate in Asia/Kathmandu and NPR 19.29 pending COD allocation. The tenant run UI excluded the vendor-managed preparing unit. Carry live authenticated buyer tracking into F. No QA order was added or changed.
- Pushed after local no-ff merges and matching tree checks: Backend `14655b0` → `cfb3ba7`, Consumer `04af52a` → `4ddad14`, Mobile `19708ed` → `182a1a5`, Vendor `cb138fc` → `98f5a9a`. Local, tracking and live story refs match.
