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

## Slice F — integrated verification (2026-11-28)

- F1 fresh Browser: Vendor authorized workspace `Verification Store With Categories` showed active defaults, Kathmandu time zone, `NP`/Kathmandu rule and 250-minor fee. Changing the synthetic tenant cutoff from 17:00 to 17:01 saved and the original 17:00 was restored. Both delivery permission definitions were missing in the existing DB. The standard additive PermissionSeeder restored both `sanctum` definitions. After Octane reload and green service health, the fixture's preparation grant changed Disabled → Enabled → Disabled through the Members UI; fee grant stayed Disabled. The synthetic `SLICE-F-QA-DRAFT` create flow advanced through setup, category, options and step 4 delivery save. Reopening Create initially showed blank setup. With the resume guard surfacing the failure, Vendor reported an invalid array at `drafts[0].workflow.steps[3].payload`, where the contract expects a record.
- F2 fresh Android via existing ADB/Metro: Kathmandu product preview returned NPR 2.50 with Dec 1–3. Changing the unsaved preview city to Pokhara returned unavailable. Existing preview cart's expired quote refreshed to NPR 6.79 merchandise, NPR 2.50 shipping, and NPR 9.29 pre-COD. Opening the original order's tracking route with the preview buyer rendered Forbidden without showing order details. The accepted earlier D placement and COD fee preview are historical proof on the original fixture. Auto-review rejected tapping the visible Place Order control again because it could create a second durable order. No new order was submitted.
- F3 fresh Vendor SSR and DB comparison: authorized `vendor_ready` detail returned HTTP 200 and rendered the original order number, promise date and NPR 19.29. The same route under the foreign `tenant_admin_multi_store` and `tenant_vendor_single_store` personas rendered the scoped error without order number, promise or total. These are SSR responses, and foreign SSR transport was also HTTP 200. The persisted original order still has one preparing delivery unit with Nov 30–Dec 2, Asia/Kathmandu, NPR 250 minor, and rule `slice-d-nepal`. Its subtotal/shipping/COD/total are 679/250/1000/1929, with a single pending 1929 allocation. At this 2026-11-28 checkpoint, successful native tracking and live buyer BFF JSON were still awaiting the rightful QA buyer's normal authenticated session; that proof was completed on 2026-12-01 below.

- F1 repair replay: after Octane reload, the same create draft resumed at Step 4 with the original name/category, three completed steps, inherited read-only values and the Draft resumed label. Saving advanced to Images and media, then Review with five complete and a Submit for review action. The draft was not submitted or published. The existing synthetic product edit route exposed a second issue before draft initialization: `hydrateEditProduct` tried to parse plain-text description as Lexical JSON. Keep the published product untouched while repairing edit hydration.
- F4 baseline residue scan: against the pre-story bases, Backend 12/12, Consumer 4/4, Mobile 14/14 and Vendor 17/17 added named declarations have external callers. No new TODO/FIXME, suppression, placeholder or class alias found. The removed Mobile `PolygonFreeDelivery` and its tests have no remaining references. The final touched-path audit for subsequent F1 repair changes is closed in the 2026-12-06 F4 entry below.

### F5 acceptance evidence index

The A–E rows below index accepted historical evidence at the reconciled E story tips: Backend `cfb3ba7`, Vendor `98f5a9a`, Consumer `4ddad14`, Mobile `182a1a5`. Fresh Slice F proof is recorded above.

| IDs | Exact evidence |
| --- | --- |
| A1, A2, A3 | `DeliveryPolicyManagementTest.php` tests forbidden foreign and forged-scope access, versioned inheritance and validation, grant/revoke and team switching. See Slice A 19/165. |
| A4 | `AuthorizationServicePermissionDiscoveryTest.php` and fresh policy migrations plus `TenantDeliveryPolicySchema.bun.test.ts`. Slice F confirmed actual local registry entries with the additive seeder. |
| B1, B2, B3, B4 | `ProductDraftWorkflowTest.php`, `ProductDraftControllerTest.php`, and Vendor `ProductDraftSchema.bun.test.ts` cover step order, permissions, persisted progress and validation. The Slice B post-merge Backend run was 55/401. Fresh Browser create proof is under F1. |
| B5, B6 | Slice B `ProductManagementTest.php`, `ProductImportControllerTest.php` and workflow reconciliation tests cover approved persistence, pending edit isolation, existing drafts and default inheritance. |
| C1, C2, C3 | Slice C focused policy and `ProductDeliveryQuoteTest.php` run 9/110 includes specificity, deterministic calendar and fee arithmetic. |
| C4, C5 | Slice C live Consumer quote and validation envelopes and Android configured/unavailable/unknown proof; fresh F2 product quote and changed destination above. |
| D1, D2, D3 | `CartDeliveryQuoteCheckoutTest.php` 9/82 covers fee allocation, tampering, stale input, re-resolution, and deterministic SQL-order assertions. These SQLite tests do not simulate PostgreSQL deadlocks. |
| D4, D5 | Slice D delivery/inventory/refund/receipt 26/242 and existing single-order Android placement plus exact DB reconciliation. |
| E1, E2, E3, E4 | `TrackControllerTest.php`, `OrderResponseIsolationTest.php`, `DeliveryOperationsTest.php` and related regressions 39/483; strict Consumer/Mobile/Vendor parser and renderer checks in Slice E. Fresh F3 Vendor SSR/scope and DB comparison above. |

### Fresh integrated regression reruns

- Backend: `TrackControllerTest.php`, `OrderResponseIsolationTest.php` and `DeliveryOperationsTest.php` passed 14/270 using the declared isolated test database. The tests cover rightful and foreign buyer tracking, finite promises and tenant/store isolation.
- Consumer targeted Bun tracking schema and cart BFF route passed 7/14. Mobile declared Bun passed 39/82, and focused tracking schema/date checks passed 7/9. Consumer and Mobile TypeScript passed on their clean story tips.
- Fresh public Consumer BFF request with the Android Kathmandu destination returned `available`, NPR 250 minor, Dec 1–3, Asia/Kathmandu. Android showed an estimate refresh after preview cart quantity rose from one to two. Subtotal changed from 6.79 to 13.58, one 2.50 store fee produced 16.08 before COD, then quantity was restored to one with subtotal 6.79. No second order was created.
- `bunx expo-doctor` returned 17/21. Three built-in dependency checks could not run their internal `npm explain` calls. Bun verifies that `react-native-unimodules` and `expo-cli` are absent, and `@react-native-vector-icons/common@13.0.3` is present transitively through current icon packages. Doctor also reported 15 Expo SDK 57 patch mismatches. The Mobile story has identical `package.json` and `bun.lock` to the reconciled `origin/release-next` baseline. Doctor is a recorded baseline failure; no dependency upgrade enters the delivery story.

- Final F1 Browser replay: the existing synthetic product edit route hydrated its plain-text description. Saving setup created an edit draft, and reload resumed at Step 2. After progressing to Delivery, Save draft and reload resumed at Step 4 with all inherited fields read-only. Continue reached Step 6 Review and showed the original product title, Delivery settings, and Submit for review. The existing create and edit drafts remain private and unsubmitted.

### Independent coding-standards review

The requested GPT-6.2 Sol Medium review inspected the Backend and Vendor F1 patch and the four integrated stories. It flagged three concrete cases for correction: object-shaped step maps even for stored nonempty lists, transport rejection and partial-start recovery during resume, and preservation of rich-text HTML authoring attributes without changing the display sanitizer. The A–E spot check revealed no additional blocker. Luna High owns the targeted corrections and verification.

### Final corrections and Luna code review

- Backend preserves null and projects every non-null step payload and validation map as a JSON object. The controller regression checks empty, named-key and numeric-key payloads on save, show and list. Focused workflow/controller checks passed 17 tests and 238 assertions. Touched Pint and explicit workflow-builder PHPStan passed. Octane reloaded and the backend responded HTTP 200.
- Vendor separates transport failures during draft lookup from save feedback and retains the created draft through a failed continuation. Edit hydration safely handles plain text, preserves existing editor HTML including image dimensions, and still accepts Lexical JSON. The shared display sanitizer keeps its existing behavior.
- The scoped independent Luna review found no code blocker in the three corrections. Rejected resume requests and failed continuation after a successful start lack separate automated Vendor tests. The review traced both transitions in the current hook and form.
- Consumer full Bun passed 43/82. Mobile lint passed with 14 warnings, and its full formatter reported 21 files. Those files are outside the delivery story diff. See above for the separate Expo Doctor result.

- Vendor final focused Bun passed 6 tests and 9 expectations. TypeScript, touched ESLint and touched Prettier passed. Final in-app Browser replay opened the same create and edit drafts at Step 6 with five steps complete, the correct product name, Draft resumed, and Submit for review available. Both remained private and unsubmitted.
- F1 code and Browser verification passed. Current synthetic QA order is preserved. Rightful-buyer native tracking and live BFF JSON remain the F2/F3 proof boundary.

### Approved F1 delivery

| Repo | Pushed feature | Pushed local `configurable-delivery/main` merge |
| --- | --- | --- |
| Backend | `55d6663af2e053782f57179aaf954ec1f466d088` | `051318e86000dd6d11147ce357c764ceba2c186a` |
| Vendor | `676ef271811371fe3fa6f79f9da1dfe72e07f88f` | `fb58bb0f4b9459dbf5cae7bb73fc0470ac635d5e` |

Each local no-ff merge has its verified E story base as first parent and its feature as second parent. The feature and merge trees match. Backend post-merge checks passed 17/238. Vendor Bun passed 6/9 and TypeScript passed. Local, tracking and live feature and story refs agree, and both worktrees are clean. Consumer remains at `4ddad14` and Mobile at `182a1a5`. No release promotion or fixture cleanup occurred.

### Fresh QA buyer fallback (earlier attempt; superseded below)

The user approved a fresh synthetic local buyer and one distinct order for positive native and BFF tracking. Local signup succeeded twice, creating synthetic buyers `01a22327-b535-73a0-b74c-960c7c733132` and `01a22329-b55e-72dd-9701-481d70de43b7`. The first invocation ended before the new auth could be used. The second process could run a user lookup but had no native sign-in operation. Both buyers have zero orders. No credential or token is persisted in Brain.

Automatic review rejected passing a generated password in a shell command or environment. The standard iPhone Register form was tried separately. It stayed on Register and showed a generic Axios error. A read-only local DB check verified no new buyer from that attempt. Filtered local log checks did not expose a numeric response status. At that checkpoint, the original order was preserved and positive native/BFF tracking remained open. That state was superseded on 2026-12-01 by reuse of the existing seeded order owner; see the F2/F3 revalidation below. The fallback buyer records and the QA order were preserved.

### F2/F3 owner tracking revalidation — 2026-12-01

- Reused existing owner `01a22c1e-47a7-7169-81a1-1628e313a1ad` (`slice-f-qa-20261130@iana.org`) and order `01a22c39-63e8-726b-bbe7-4e60916d2461` (`ORD-20261130-171628-7115a85a`). A normal native login succeeded; Account showed “QA Test Buyer” as signed in and listed this order. No buyer or order was created.
- Native Android owner tracking for that UUID rendered the `preparing` delivery unit at `Verification Store With Categories`, 0 of 1 items delivered, and **Dec 2–4, 2026 (Asia/Kathmandu)**. The tracking screen showed the same order number. The unit had no assigned carrier reference.
- The previously accepted authenticated live Consumer BFF tracking request for the same buyer and order returned **HTTP 200**. Its owner-scoped order reference, preparing unit and saved promise match the native screen and persisted snapshot. Persisted subtotal/shipping/COD fee/grand total are **679/250/1000/1929 minor units** (NPR 6.79/2.50/10.00/19.29); the delivery unit snapshot is NPR 250 minor with the Dec 2–4 Asia/Kathmandu promise. No order state or totals were changed.
- Runtime recovery reused AVD `emulator-5554`, Metro on 8082 and Consumer on 3000. The changing LAN endpoint was bypassed for Android API traffic with `adb reverse tcp:3000 tcp:3000` and Metro's declared `bun run start` with `EXPO_PUBLIC_DEV_API_ORIGIN=http://127.0.0.1:3000`. Metro logged `platform=android source=explicit-override origin=http://127.0.0.1:3000`; the Android app then loaded categories and Account. This verified fallback is now in `RUNBOOKS/local-sibling-runtime.md`. The AVD was signed in as the existing synthetic owner after this recovery.
- The earlier generic Account 401 did **not** recur after connectivity was restored. The successful Account load and separate live orders/status/tracking BFF calls are not evidence of the old 401's cause; its failing route and responding hop remain undetermined. No auth defect or code fix is claimed.
- The Recent Orders row opened `/account/order/<uuid>` but the native detail screen displayed “Order not found.” Read-only code inspection confirms the row sends the order UUID and the detail screen searches the already-hydrated orders payload by UUID or order number; that screen performs no fetch-by-id. The actual decoded route value and in-memory order keys were not captured at runtime, so the specific mismatch remains open. The existing tracking route works when opened directly with the same UUID.
- Checkout confirmation remains separate and unverified: this existing record is still `draft`; the prior “Your order is processing” screen is not sufficient proof of a confirmed placement. No checkout retry, order mutation, fixture cleanup, app edit, commit, merge or release promotion was performed.

**Remaining at the 2026-12-01 checkpoint:** historical checkout receipt was not recoverable; the Recent Orders row-to-detail concern was still open then. The row-to-detail concern was resolved and verified in the approved delivery below. Historical native checkout confirmation remains open; see the latest evidence and read-only fixture audit below. Do not resubmit either existing order.

### Slice F delivery gate and checkout proof continuation — 2026-12-04

The user approved the Verification Gate for the verified native Recent Orders → Details → Tracking behavior and checkout regression tests. Local delivery is complete for the approved Mobile and Consumer changes:

| Repository | Feature commit | Local story merge | Live story ref | Live `release-next` |
| --- | --- | --- | --- | --- |
| Mobile | `cee7234e7be8e2997a21aec5297e0169c9c21009` | `09d555804ea8d6f5e220b42a6f2a0a18c29e3616` | `09d555804ea8d6f5e220b42a6f2a0a18c29e3616` | `af7a97215777711080ff85a7485a61fffdeaabc6` |
| Consumer | `8fbd67e1d2b7e115e3772ec53758d1d89c913fa6` | `70082eb425d8ae6db7ec688ebbb46167ff0cee60` | `70082eb425d8ae6db7ec688ebbb46167ff0cee60` | `86f26ebf5db488018bba64e6bdcb178da108308c` |

Each merge used local `--no-ff`; the resulting tree exactly equals its verified feature tree. Both local story branches are clean and tracking their pushed story refs. Mobile post-merge `bun run test:bun`: 39 passed / 82 expectations; `bunx tsc --noEmit`: passed. Consumer post-merge `bun run test`: 46 passed / 89 expectations; `bunx tsc --noEmit`: passed. No release branch was modified.

Fresh Android revalidation under the existing synthetic buyer confirmed Account → Recent Orders → Order Details → Track Order for order `01a22c39-63e8-726b-bbe7-4e60916d2461` (`ORD-20261130-171628-7115a85a`). Tracking shows its preparing unit and Dec 2–4, 2026 Asia/Kathmandu estimate. The previously accepted authenticated Consumer BFF tracking call returned HTTP 200 for the same owner/order. Persisted order totals and delivery snapshot agree at 679/250/1000/1929 minor units (subtotal/shipping/COD/total; NPR 6.79/2.50/10.00/19.29). Both existing orders and QA fixtures are preserved.

The historical Android checkout confirmation remains open. Retained Backend logs show `POST orders/place` HTTP 200 at `2026-11-30T11:31:28.465597631Z`; Android logcat has no retained checkout marker for the interval, and the current Consumer process started Dec 3, after the event, with no retained earlier stdout. The existing proof order is still `draft`. These facts do not establish the response reached or was handled by Android, and the earlier processing screen is not confirmation. Do not retry either existing order.

Read-only fixture audit from local PostgreSQL/Redis on 2026-12-04: both preserved COD orders (`ORD-20261126-232931-357e8560` and `ORD-20261130-171628-7115a85a`) remain `draft` with payment `pending`; no order was created or changed. The existing proof buyer has one saved default Kathmandu/Nepal address and an empty cart. The existing product `QA Slice F Storefront Proof` is present, status 1, belongs to `Verification Store With Categories`, and has no product override (therefore inherits). The tenant policy is active at version 3 with Asia/Kathmandu timezone and an NP/Kathmandu rule charging 250 minor units. The local stack's FrankenPHP, PostgreSQL, PgBouncer and Redis services are healthy.

Because client confirmation cannot be proven historically and a fresh durable order is beyond the existing tracking order, ask for explicit approval before exactly one new synthetic COD submit. Reuse the same buyer and product/address/policy fixture through the normal Android → Consumer BFF → Backend flow. Record the placement response, native confirmation/navigation and matching persisted order; inspect persisted state before any retry if a result is ambiguous. Preserve both existing orders. No fixture cleanup or `release-next` promotion is included.

### Slice F fresh native COD checkout closure — 2026-12-05

The user approved exactly one additional durable local synthetic COD submit. The existing synthetic buyer `01a22c1e-47a7-7169-81a1-1628e313a1ad` was signed in through the normal Android flow. The existing QA product, saved Kathmandu address, Android AVD, Metro and Consumer BFF were reused. Android resolved the Consumer development origin as `http://192.168.11.65.nip.io:3000`; Home API requests returned HTTP 200. The current Android development resolver supplied the LAN endpoint dynamically; the stale `.env` IP was unused.

Pre-submit inspection found one existing buyer order and an empty cart. The selected product was `QA Slice F Storefront Proof` at NPR 6.79. The saved address resolved to Kathmandu, Nepal. The checkout quote showed NPR 2.50 delivery and **Dec 8–10, 2026 (Asia/Kathmandu)**; COD was the available payment method. The payment screen reconciled to NPR 6.79 subtotal, NPR 2.50 delivery, NPR 10.00 COD fee and **NPR 19.29 total**.

Exactly one Confirm Order action was submitted, with no retry. The Consumer placement endpoint returned **HTTP 200** and “Order placed.” with one COD/pending allocation and totals of 679/250/1000/1929 minor units. Sanitized Android logs showed the checkout action start, token-read completion, Consumer POST start and POST completion. The app navigated Home. Account showed the QA buyer and the Orders list showed both the prior proof order and the new order.

The newly persisted order is UUID `01a24764-6ee4-72da-affe-41e97114f8d6`, order number `ORD-20261205-235314-f0e86bc9`. Read-only reconciliation found one item (unit price 679, row shipping 250, row total 929 minor units), one store allocation (1929 minor units, COD pending), and one `preparing` delivery unit for the QA store. Its immutable delivery snapshot records NPR 250 minor, Dec 8–10, 2026 Asia/Kathmandu, rule `slice-d-nepal`, and policy revision 3. Order subtotal/shipping/COD fee/grand total are **679/250/1000/1929 minor units**.

Native Account → Orders → Order Details → Track Order opened this same order. The screen displayed the order number, `draft` status, one preparing delivery unit and **Dec 8–10, 2026 (Asia/Kathmandu)**. Authenticated live Consumer BFF tracking for this buyer/order returned **HTTP 200** and agrees with the displayed and persisted delivery promise. Final DB reconciliation found exactly two orders for the buyer (the existing proof order and this new order) and exactly one item, allocation and delivery unit on the new order. The earlier original QA order was also preserved.

**Verification result:** fresh Android placement response, native post-submit navigation, native owner details/tracking, authenticated live BFF tracking, and persisted totals/delivery snapshot agree. The earlier Nov 30 Android response remains historically unverified: retained Backend HTTP 200 does not establish that the old response reached or was handled by Android. Fresh Dec 5 evidence closes current checkout behavior without retroactively changing that historical evidence. No duplicate submit, order mutation, cleanup, source edit, commit, merge or release promotion occurred. The approved Brain closeout updates the Active Context, plan, runtime runbook and this report; preserve the unrelated pre-existing `CORE/DIRECTIVES.md` worktree edit.

### F4 final residue-audit correction and Mobile story delivery — 2026-12-06

The final touched-path residue audit found one unused default React import in `modules/auth/hooks/__tests__/useAuthSessionEffects.test.tsx`, a test file added in the earlier auth-session regression. The import had no consumer and was removed as the smallest correction. No exports or aliases were added; the change introduces no TODO/FIXME, placeholder, stub or generated artifact. The touched-file strict unused scan is clear. The broader strict unused invocation still reports the existing unused React import in `app/(private)/(tabs)/account/order/[id]/index.tsx`, an unchanged path outside this fix.

Post-merge verification on `configurable-delivery/main`: `bunx jest --runInBand --runTestsByPath modules/auth/hooks/__tests__/useAuthSessionEffects.test.tsx` passed (1 suite / 1 test); `bunx tsc --noEmit` passed; touched-file `bunx prettier --check modules/auth/hooks/__tests__/useAuthSessionEffects.test.tsx` passed; `git diff HEAD^ HEAD --check` passed. The merged tree contains only the one-line import removal.

Feature branch `codex/configurable-delivery-slice-f4-mobile-unused-import` is at `4be8eca0615a74889627144e87a361c3b9393176`. It was locally merged with `--no-ff` into Mobile `configurable-delivery/main` at `4577e01fe7a676ac70d095b0a483d7c502352d94`, whose parents are story base `09d555804ea8d6f5e220b42a6f2a0a18c29e3616` and the feature tip. Both refs were pushed and reconciled to their live origin refs; the story worktree is clean. At this checkpoint Mobile `release-next` remained `af7a97215777711080ff85a7485a61fffdeaabc6`; the later coordinated promotion is recorded below. No fixture cleanup occurred.

### Coordinated `release-next` promotion — 2026-12-06

The user approved promotion after the F4 touched-path residue correction. Backend, Vendor, Consumer and Mobile were promoted in that order. Each operation switched to the local `release-next`, performed the real local `--no-ff` merge from `configurable-delivery/main`, ran the listed post-merge checks, pushed from local `release-next`, then reconciled local, tracking and live refs. Consumer's local release branch was stale at `06d058b3ecdc9b23a59bd2dec2b971437d465088`; it was verified as behind and advanced with `git merge --ff-only origin/release-next` to `86f26ebf5db488018bba64e6bdcb178da108308c` before its story merge.

| Repository | Story tip | `release-next` SHA | Result |
| --- | --- | --- | --- |
| Backend | `051318e86000dd6d11147ce357c764ceba2c186a` | `4b05c223dcd00cfb649550d2c22dd0f74bacf36b` | Pushed; local/tracking/live match; story is ancestor; worktree clean. |
| Vendor | `fb58bb0f4b9459dbf5cae7bb73fc0470ac635d5e` | `8b1a1c2afd297b68b27951af5c46c41b61f5d3eb` | Pushed; local/tracking/live match; story is ancestor; worktree clean. |
| Consumer | `70082eb425d8ae6db7ec688ebbb46167ff0cee60` | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | Pushed; local/tracking/live match; story is ancestor; worktree clean. |
| Mobile | `4b92ce6ecdbb35ef6c3f9b532bb29dc6ad324041` | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | Pushed; local/tracking/live match; story is ancestor; worktree clean. |

Post-merge checks: Backend's focused configurable-delivery suite passed 84 tests / 891 assertions through the FrankenPHP service. Vendor `bun test` passed 53 / 179, TypeScript passed, ESLint passed with 0 errors and 29 warnings, and touched/story formatting was previously green; its full `bun run format:check` finds three files that are unchanged from the pre-promotion release baseline: `src/modules/product.management/actions/category.ts`, `src/modules/product.management/components/client/category/AuthoringActivationCard.tsx`, and `src/modules/product.management/components/client/category/View.tsx`. Consumer Bun tests passed 46 / 89, TypeScript passed, ESLint passed with 0 errors / 29 existing warnings, and Prettier passed on all nine story-changed files. Mobile `bun run test:bun` passed 39 / 82; focused order-detail, auth-session and COD Jest suites passed 12 / 12; normal TypeScript, targeted ESLint and Prettier passed. The fixed order-detail route has zero diagnostics in the strict unused scan. The whole-project strict-only scan still emits 152 unused-declaration diagnostics on other paths; these are outside touched scope, and normal Mobile TypeScript passes.

The Vendor and Consumer pushes emitted GitHub notices for 29 and 42 vulnerabilities on their respective default branches. No dependency manifests changed in these promotions; those default-branch advisories were not assessed as part of configurable-delivery release readiness. No force push, fixture cleanup or QA order mutation occurred.
