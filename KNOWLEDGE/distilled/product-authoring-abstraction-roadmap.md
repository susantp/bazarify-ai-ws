# Product authoring abstraction roadmap

Status: retail-only foundation implemented; pluggable product-family P1 registry seam and P2 versioned profile foundation are implemented and merged into the story branch; no-store, incomplete, ready, and independent multi-category local browser personas, ready-vendor create/edit persistence, and the canonical ready-vendor retail-import valid/invalid walkthrough are exercised. P8.1–P8.5 implementation and verification are complete, including controlled wholesale candidate activation and rollback; no broad wholesale activation or release merge occurred. The local dev queue-worker's inherited FrankenPHP healthcheck mismatch is corrected in infra commit `b1c6963`; a worker-specific stall detector remains future work. The vendor-only authoring contract audit is complete, and the updated vendor story passes the proper `NODE_ENV=production` build, static checks, and focused live browser smoke. TD-PA-002 clean-process build isolation is resolved, and all ProductManagement deprecations are cleared; the remaining ProductManagement PHPStan baseline (`TD-PA-004`, 349 non-deprecation findings) and bundled Playwright Chromium runtime health (`TD-PA-005`) remain open before retail release.

Detailed evidence: `REPORTS/TASK-product-authoring-abstraction-analysis.md`, `REPORTS/TASK-product-authoring-pluggable-families-plan.md`.

## Current position

- The backend already has a product `type` field, `ProductType` enum, `ProductPersistenceStrategy` contract, and `ProductStrategyResolver`.
- Only the retail strategy is implemented. `wholesale` and `virtual` are declared but unsupported at the resolver boundary; farm and service are not declared.
- Store category assignment and `ProductPolicy::assignCategory()` already provide a strong authorization boundary.
- Categories carry specifications and attributes used by product authoring, and now have a JSONB authoring profile with type, status, capabilities, and unavailable reasons. The profile is resolved by the backend for authorized leaf categories.
- Product SKU is globally unique and allocator-backed. Product-level SKU remains universal at persistence, while the existing retail request may omit it because the backend allocator supplies it. Variant SKU remains nested under the existing variant capability; historical profiles must not be made incomplete by introducing a new capability key.
- Vendor forms, backend requests, imports, and client schemas remain retail-shaped even though their current bootstrap/profile boundaries are capability-aware.
- The vendor portal now has a read-oriented capability/profile surface, but it does not create a second authorization authority.
- P1 replaced the static retail switch with an injected `ProductStrategyRegistry`; retail is registered through the backend service provider, while no family-owned commerce contract or non-retail family is active yet.
- `wholesale` and `virtual` remain declared-but-unsupported; no service or consultancy family is active.

## Target direction

Use the authorized category as the vendor's product-authoring entry point:

```text
store_categories authorization
        → category authoring profile
        → registered product-family definition
        → common authoring contract + family handler
        → family extension storage + commerce contract
```

The next architecture must replace the static strategy switch with an injected registry/resolver. Avoid a nullable product-family mega-table and do not overload the existing category taxonomy `type` field. One deterministic profile per authorized leaf category remains the first-version rule.

Authoring profiles are versioned contracts. New products use the category's active profile; each product retains an immutable reference to the profile version used during authoring. Existing products are never silently reinterpreted when a category profile changes. Profile changes require a new version and, where necessary, an explicit product migration.

## Capability model to validate

- product SKU required;
- variants supported/required;
- customer-selectable options supported;
- inventory supported;
- base price supported;
- specifications supported;
- images required/supported;
- bulk import supported.

## Roadmap

The detailed continuation plan is `REPORTS/TASK-product-authoring-pluggable-families-plan.md`. It is the implementation source for the following phases:

1. **P0 — Approval and contract freeze:** confirm the common product aggregate, family extension boundary, profile cardinality and immutable product profile references, universal product SKU, capability-dependent variant SKU, and the no-new-family constraint.
2. **P1 — Family registry seam, no new family:** define separable family contracts, register retail through an injected registry, prove test-only family extension, and preserve fail-closed unsupported values.
3. **P2 — Common aggregate and family extension schema:** create/version profile records, capture the immutable profile reference on products, backfill existing products, enforce extension ownership/cardinality, and preserve retail tables and constraints.
4. **P3 — Common/family validation and persistence:** separate common and family validation, move family-owned fields/operations behind handlers, and preserve backend SKU and category authorization.
5. **P4 — Backend authoring schema contract:** provide versioned serializable common/family metadata with stable field keys, requiredness, capabilities, and unavailable reasons.
6. **P5 — Vendor dynamic authoring renderer:** render common fields plus approved family components from backend metadata while retaining server-first boundaries and retail equivalence.
7. **P6 — One non-retail vertical slice:** define and implement one real family only after its pricing, availability, purchase, fulfillment, cancellation/refund, and vendor semantics are approved.
8. **P7 — Consumer/cart/order/fulfillment gate:** verify every cross-repository commerce contract before consumer activation; do not widen schemas because an enum value exists.
9. **P8 — Import and operational activation:** add non-retail import only if its contract is complete, validate data, and activate categories one profile at a time.

Implementation status:

- Phase 0 — complete: Dockerized Boost/PHP runtime and Codex MCP bootstrap.
- Phase 1 — complete: category-owned retail authoring profile authority and bootstrap contract.
- Phase 2 — implemented: profile-aware backend request boundary and capability rejection with retail strategy compatibility.
- Phase 3 — implemented: vendor profile metadata and capability-aware authoring surfaces.
- Phase 3A — implemented: vendor capability profile reachable from the account menu.
- Phase 4 — implemented: import preflight and processing use the canonical profile resolver.
- Phase 5 — audited: consumer/mobile retail compatibility preserved; no new family exposed.
- Phase 6 — locally verified for the exercised paths; no-store, incomplete, ready, and independent multi-category browser personas pass, a temporary ready-vendor create/edit flow was persisted and cleaned up successfully, and the canonical ready-vendor retail-import valid/invalid walkthrough passed with queue processing and exact cleanup. The empty-specification mismatch between the live import guide and preflight validator was corrected under `TD-PA-001`. The vendor-only cross-repository authoring contract audit is complete. TD-PA-002 is resolved; remaining technical debt is the 349 non-deprecation ProductManagement PHPStan baseline (`TD-PA-004`) and bundled Playwright Chromium runtime health (`TD-PA-005`). The deterministic local procedure is `RUNBOOKS/vendor-runtime-verification.md`; evidence is documented in `REPORTS/TASK-product-authoring-abstraction-implementation-phases1-6.md`, `REPORTS/TASK-product-authoring-cross-repo-contract-verification.md`, `REPORTS/TASK-product-authoring-p5-residual-verification.md`, `REPORTS/TASK-product-authoring-td-pa-001-retail-import-verification.md`, and `REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md`.
- Pluggable-family P1 — complete: injected registry/resolver seam, retail registration, fail-closed unsupported values, duplicate-registration protection, and focused verification.
- Pluggable-family P2 — complete: normalized versioned category profiles, active category pointers, product profile references/backfill, immutable definitions, compatibility fallback, and explicit category-change migration protection. Pluggable-family P3 is also complete on the story branch; no new product family is activated by the plan.
- P2 module-colocation correction — complete on backend commit `2c94af5`, merged into story commit `21cf1e0`: the authoring-profile migration and P0/P1/P2 tests are colocated under `Modules/ProductManagement/`. This records application of the global module-first invariant, not a ProductManagement-only rule.
- Pluggable-family P4 — complete: phase commit `8293840` was pushed on backend branch `product-authoring-pluggable-families/p4-authoring-schema-contract`, merged into story commit `8b5d11a`, and pushed to `product-authoring-pluggable-families/main`. The additive `product-authoring.v1` schema is emitted by the existing authorized category/profile bootstrap and product edit `categoryContext`; it publishes stable field keys, capability-gated fields, requiredness, validation hints, and live category specifications/attribute options. The vendor dynamic renderer is P5. Evidence: `REPORTS/TASK-product-authoring-p4-authoring-schema-contract-implementation.md`.
- Pluggable-family P5 — vendor implementation commit `b3f4602` plus reproducibility commit `d070117` are merged into the vendor story by merge commit `e9096f8`. Backend multi-category support commit `815c343` is merged into the backend story by merge commit `ef48eb5`. The focused admin onboarding visibility commit `3105157` is merged into the vendor story by merge commit `6e4dd18`. The vendor-only authoring-schema audit, independent multi-category evidence, and focused admin browser evidence cover the merged commits. The updated story was rechecked on `2026-08-26`: `NODE_ENV=production bun run build`, TypeScript, ESLint, vendor assertion scripts, admin list/detail browser smoke, and seeded no-store onboarding/product-guard smoke passed; no duplicate-key warning appeared in isolated admin routes. Bun still reports zero registered test cases, and mixed development navigation exposed React negative-timestamp diagnostics plus a logged `NEXT_REDIRECT`; these remain verification follow-up signals, not silently accepted as clean production evidence. TD-PA-002 was resolved on `2026-08-26` after a clean-process build with generated `.next` residue removed; TD-PA-004 and TD-PA-005 remain. Neither story has been merged into `release-next`. The original checkpoint/residual reports retain their pre-merge gate wording and are reconciled by their 2026-08-25/26 addenda.

## Vendor onboarding branch reconciliation (historical)

At the time of this reconciliation, the vendor onboarding source branch was
preserved and synchronized while P5 continued independently:

- Source: `/Users/apache/techbizz/bazzarify/src/vendor`,
  `codex/vendor-onboarding-state-machine`, HEAD `e9dc9e5`.
- Remote: `origin/codex/vendor-onboarding-state-machine`, HEAD `e9dc9e5`;
  source branch is `0/0` ahead/behind and has no unpushed commits.
- Vendor story: `product-authoring-pluggable-families` at `6e4dd18` (focused admin onboarding visibility merge on top of P5).
- Vendor P5: `product-authoring-pluggable-families-p5-vendor-dynamic-authoring-renderer`
  at `d070117`, merged into the story.

The story/P5 tree already owns vendor self-onboarding: `/onboarding`, progress
and status, next action, tasks, recent activity, and the dashboard readiness
redirect. The old branch uniquely carries admin vendor-list state/next action
and the admin vendor-detail onboarding tab/state/readiness. It also contains
unrelated dependency, slider/table, product-page, styling, and tooling changes.

Do not merge or cherry-pick the old branch wholesale. P5 is already merged into
the vendor story, while `release-next` remains untouched. Create a focused
admin-onboarding-visibility branch from story commit `e9096f8` and port only the
missing admin behavior. Preserve the backend-owned onboarding projection,
API/Zod contracts, stable table keys, category/profile authority, and P5
renderer. The source branch must remain available until admin semantic
reconciliation and verification pass. Full evidence and the exact verification
checklist are in `REPORTS/TASK-vendor-onboarding-product-authoring-reconciliation.md`.

The focused branch `codex/vendor-admin-onboarding-visibility` at `3105157` was
merged into the vendor story by merge commit `6e4dd18`. Its implementation is
verified through static checks, a production build, admin list/detail browser
smoke, and the seeded no-store onboarding/product-guard browser smoke. The
legacy onboarding source branch was preserved at that checkpoint;
`release-next` remained untouched.

Manual sibling maintenance retained in scope: backend `modules_statuses.json` no longer contains the irrelevant `Enum` entry.

Implementation must preserve existing retail products, store-category authorization, global product SKU uniqueness, and backend-owned sellability/fulfillment rules.

## Vendor capability profile

The implemented vendor profile is a read-oriented capability snapshot answering:

- vendor/store identity and readiness;
- assigned categories;
- product profile/type resolved for each category;
- available capabilities: SKU, variants, customer options, inventory, specifications, images, and import;
- unavailable capabilities and human-readable reasons;
- direct actions to complete setup or enter the relevant authoring flow.

It should be reachable from the account menu and onboarding-aware dashboard, use a summary-first responsive layout, and avoid becoming a duplicate authorization system. The backend remains the authority; the profile explains the current authority to the vendor. The same canonical capability contract should feed the profile and product-authoring bootstrap where practical.

## Current story-branch reconciliation (2026-08-26)

The implementation work is synchronized in the story branches, not in
`release-next`:

- Backend story `product-authoring-pluggable-families/main` is at `6f06f20`,
  containing TD-PA-001 (`9319fec`) and the two deprecation-cleanup commits
  (`72b94a6`, `9f45027`). ProductManagement PHPStan reports 349 remaining
  non-deprecation findings and zero deprecated diagnostics.
- Vendor story `product-authoring-pluggable-families` is at `6e4dd18`, with
  P3, P5, and focused admin onboarding visibility integrated.
- The legacy vendor onboarding branch at `e9dc9e5` was semantically reconciled
  and then deleted locally and remotely after its relevant behavior was
  confirmed in the vendor story. It was intentionally not merged wholesale:
  its remaining delta included unrelated dependency, slider/table,
  product-editor, styling, and tooling work.
- Backend `release-next` remains `df7fa7f` and vendor `release-next` remains
  `ba17fba`; neither has been changed by this workstream.

Continue product-authoring verification from the story branches. Keep TD-PA-004
and TD-PA-005 as explicit follow-up work. TD-PA-004 specifically tracks the
349 remaining non-deprecation PHPStan findings and must remain visible until
bounded remediation closes them.

## P6 execution checkpoint (2026-08-27)

P6 implementation is complete and its verification gate is satisfied. The approved first non-retail
vertical slice is `wholesale`: a bulk-catalog family that reuses existing
variant, SKU, image, inventory, and shipping/order semantics while adding only
the family-owned minimum-order-quantity rule. It is not a second fulfillment
system and it must not be activated by the enum alone. An active immutable
category authoring profile must explicitly select `wholesale`.

The contract, touchpoints, implementation sequence, exit gate, and evidence are
persisted in `REPORTS/TASK-product-authoring-p6-wholesale-vertical-slice.md`.
The real wholesale browser walkthrough passed with a temporary explicitly
configured wholesale category and a seeded ready vendor; the temporary records
were removed afterward. P7 still owns the consumer/cart/order/fulfillment
contract gate, and P8 still owns import and operational activation. Do not merge into
`release-next` while this gate is open.

## P7 implementation checkpoint (2026-08-29)

P7 implementation is in progress from backend story commit `1a2c115` on the
dedicated phase branch
`product-authoring-pluggable-families/p7-commerce-contract-gate`. The first
backend contract slice now projects family/MOQ commerce terms on product detail,
resolves product identity and price server-side for cart mutations, enforces
MOQ on add/increment/decrement and checkout, rejects policy-incompatible mixed
carts, and persists immutable product/family/profile/variant/seller/price/policy
order snapshots. Consumer BFF parity is isolated on
`product-authoring-pluggable-families/p7-commerce-contract-gate` from clean
consumer `main` and pushed at `a2337ac`; it mirrors the tested product
commerce projection and the shared structured error contract. Wholesale is
still not a verified consumer-purchasable family and remains inactive.

The P7 contract gate must first resolve MOQ scope and timing, backend price
authority, buyer-facing purchase projection, mixed-cart behavior, immutable
order snapshots, cancellation/refund semantics, and whether existing
item-level fulfillment is sufficient. The implementation plan, affected
touchpoints, risks, and verification gate are in
`REPORTS/TASK-product-authoring-p7-commerce-contract-gate-plan.md`. Keep
wholesale profile activation controlled and do not merge into `release-next`
until the cross-repository purchase and fulfillment evidence passes. Current
evidence and remaining work are tracked in
`REPORTS/TASK-product-authoring-p7-commerce-contract-gate-plan.md`.

The first backend checkpoint passed 8 P7 commerce tests / 43 assertions, the
affected backend regression set (35 tests / 163 assertions), containerized
Pint, PHPStan, and `git diff --check`. The additive order snapshot migration
was applied locally and persistent workers were reloaded. Remaining P7 work
includes explicit refund/payment-transaction semantics, cross-repository
schema parity and runtime verification, item-fulfillment evidence, browser
verification, and the final activation gate. A real temporary FrankenPHP
product-detail response was captured and cleaned up; its envelope was
`error: ""`, `executionTime: 0`, `errorCode: 20000`, and its commerce payload
matched the frozen backend commerce contract exactly.

Backend checkpoint `8b1c0cf` also verifies wholesale cancellation through the
existing item-level inventory/shipping fulfillment updater. Refund remains
open because the backend has refund statuses/quantities but no payment
transaction or gateway contract; no false refund transition is enabled.

Runtime gate checkpoint (2026-08-29): `bazzarify-consumer` is the proxy/schema
boundary, so its local `Under Construction` root is not the buyer UI target.
The buyer product/cart/checkout/order UI lives in `bazzarify-app`. Its Expo
web target reached port 8082 after restoring dependencies from the existing
lockfile, but Metro failed on the pre-existing native-only
`react-native-pager-view` home-slider import. Native simulator/device
verification or an approved web adapter is therefore still pending. Native
Android and iOS launch attempts found the configured Pixel emulator and iPhone
15 Pro simulator, but Android/iOS native builds and JS bundle delivery are
blocked by the local Expo autolinking `commander` mismatch and Reanimated's
unresolved `semver/functions/satisfies`. Vendor has no P7 buyer-contract
surface requiring changes, and consumer/mobile schema parity is already
isolated on their pushed P7 branches. Wholesale purchasing remains inactive.
The refund boundary remains explicitly closed until payment-processor
authority, transaction persistence, actor/timing policy, and idempotent
item-level state transitions are implemented and verified. Detailed evidence
is in `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-plan.md`.

The approved P7 baseline is configurable through family/category policies:
MOQ is per product/variant line at cart and checkout; pricing/totals are always
backend-authoritative; compatible mixed carts are allowed with internal
fulfillment grouping; orders preserve immutable product, family, profile,
variant, seller, price, and applied-policy snapshots; cancellation/refund is
item-level and policy-driven; and existing inventory/shipping fulfillment is
reused by default. These defaults are approved for implementation but do not
activate wholesale consumer purchasing until the complete P7 verification gate
passes.

## P7 payment/refund implementation checkpoint (2026-09-02)

The provider-neutral payment/refund boundary is implemented and pushed on the
P7 backend phase branch at `469dd37`. The backend exposes `PaymentCollector`
and `PaymentRefundProcessor` interfaces, with `CashInHandPaymentAdapter` as the
only concrete provider. `OrderPaymentCoordinator` owns idempotent cash
collection and fails closed for unsupported future payment methods;
`ItemRefundCoordinator` owns item-level refund mutation only after successful
cash settlement. External gateways remain intentionally unintegrated.

The complete backend suite is green at 279 passed / 3 skipped, with PHPStan,
containerized Pint, and the focused payment/refund and architecture checks
passing. Vendor typecheck/lint/build also pass. No migration or public client
payload changed. The canonical consumer-BFF checkout is unavailable locally,
and five pre-existing native TypeScript errors remain separate cleanup work;
therefore wholesale consumer purchasing stays disabled until cross-repository
evidence is complete.

The verified P7 phase was merged into backend story branch
`product-authoring-pluggable-families/main` as `ca807fa`. Consumer and mobile
remain on dedicated P7 branches because no corresponding story branches exist;
`release-next` remains untouched and wholesale purchasing remains disabled.

Implementation and verification evidence:

- `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-implementation.md`
- `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-verification.md`
- `REPORTS/TASK-product-authoring-p7-commerce-contract-gate-plan.md`




## Workspace layout checkpoint (2026-09-14)

The local Bazarify repositories now live under /Users/apache/techbizz/bazzarify/{brain,infra,src/*}. This is a filesystem organization change only; Git history, branches, remotes, application behavior, and product-authoring phase topology are unchanged. Use CORE/SOURCE_OF_TRUTH.md for current roots and REPORTS/TASK-workspace-layout-migration-implementation.md for the verification and rollback record.

## P8.1 activation-readiness checkpoint (2026-09-16)

P8.1 is implemented and verified on backend phase branch
`product-authoring-pluggable-families/p8-activation-readiness` from story merge
`ca807fa`. The additive administrator-only readiness endpoint evaluates
sellability, immutable active profile identity, registered strategy support,
import capability, product/profile integrity, and wholesale extension integrity
without mutating category, profile, or product state. Wholesale import and
activation remain disabled until the later family-import and guarded-activation
gates pass. Evidence is recorded in
`REPORTS/TASK-product-authoring-p8-activation-readiness-implementation.md` and
`REPORTS/TASK-product-authoring-p8-activation-readiness-verification.md`.

## P8.2 family-import contract checkpoint (2026-09-16)

P8.2 is implemented and verified on backend phase branch
`product-authoring-pluggable-families/p8-family-import-contract`, committed as
`e1bad7f` and pushed. It adds immutable, registry-backed import definitions for
retail and wholesale. Retail remains aligned to the existing CSV headers and
runtime grouping, media, SKU, idempotency, and error semantics. Wholesale adds
descriptive MOQ metadata only; its import capability, processor, and category
activation remain disabled.

Verification passed with 5 focused tests / 25 assertions, 142 ProductManagement
tests / 589 assertions, PHPStan, containerized Pint, architecture tests (4 / 175
assertions), Octane reload, and `git diff --check`. The Codex in-app browser
loaded the seeded ready-vendor retail imports and new-import screens with no
browser console warnings or errors. The canonical hostname/port was unavailable
locally, so the same app was checked through `127.0.0.1:3013`; no upload
mutation was performed for this contract-only slice. Evidence is recorded in
`REPORTS/TASK-product-authoring-p8-family-import-contract-implementation.md`
and `REPORTS/TASK-product-authoring-p8-family-import-contract-verification.md`.

## P8.3 family-aware import processing checkpoint (2026-09-16)

P8.3 is implemented and verified on backend phase branch
`product-authoring-pluggable-families/p8-family-import-processing`, committed as
`258adce` and pushed. Preflight and processing now resolve the category profile
and registered family adapter per import group, preserve retail behavior, and
persist wholesale MOQ details through the existing group transaction. Retail
header matching remains order-independent. Wholesale import and activation
remain disabled until P8.4 guarded activation passes.

Verification passed with 144 ProductManagement tests / 594 assertions, 40
focused import/registry tests / 212 assertions, containerized Pint, and
`git diff --check`. Targeted PHPStan still reports the existing repository
baseline; no new adapter diagnostics were introduced. The Codex in-app Browser
(not a host browser) loaded the imports routes and exercised the prerequisite,
workflow, and field-guide tabs without console warnings or errors. Full upload
submission and queue processing remain follow-up evidence. The temporary local
vendor process was stopped and port 3013 was clear at closeout.

Evidence is recorded in
`REPORTS/TASK-product-authoring-p8-family-import-processing-implementation.md`
and
`REPORTS/TASK-product-authoring-p8-family-import-processing-verification.md`.

## P8.4 guarded activation checkpoint (2026-09-16)

P8.4 is implemented and verified on backend phase branch
`product-authoring-pluggable-families/p8-guarded-activation`, committed as
`ad9fc56` and pushed. Administrator-only
activation and rollback are transactional and idempotent. Activation requires
readiness, strategy registration, import capability, and family contract
registration; products are never silently reprofiled. Rollback restores the
prior profile pointer and fails closed when the active profile is in use.

Verification passed with 147 ProductManagement tests / 611 assertions,
PHPStan, Pint, architecture checks, route listing, Octane reload, and diff
checks. No wholesale category was broadly activated and no release merge was
made. P8.5 is next for in-app browser operational walkthroughs and complete
upload/queue runtime evidence.

## P8.5 operational evidence checkpoint (2026-09-16)

The compatibility and telemetry slice is implemented and pushed: backend
`969f40b` on `product-authoring-pluggable-families/p8-operational-evidence`
and vendor `e01e6d3` on
`product-authoring-pluggable-families-p8-operational-evidence`. Readiness
failure logs now carry stable failure categories and vendor parsing accepts
retail and wholesale profiles. Upload/queue runtime evidence and the admin
readiness/activation/rollback surface are verified. Vendor commit `3054d18`
and Brain verification commit `a4fe37a` are pushed. The real non-retail
activation walkthrough remains open: the UI selects an existing profile UUID,
while the backend also accepts a new profile definition. No wholesale category
has been activated and no release merge has occurred.

The in-app Browser showed 7/7 readiness checks passing on the seeded admin
category, rejected activation without a candidate UUID, and confirmed
idempotent rollback to the already-active profile. TypeScript, touched-file
ESLint, production build, and browser console checks passed. First determine
whether a suitable inactive candidate profile exists. If none exists, add a
backend-driven candidate-definition/selection step before the controlled
browser activation and rollback. Keep wholesale activation opt-in and leave
other categories unchanged.

### P8.5 candidate selection and controlled activation addendum (2026-09-17)

The backend-driven candidate and vendor selection follow-up is implemented and
verified. Backend commit `ee56d6d` exposes an admin-only, read-only candidate
endpoint; vendor commit `83f0a23` renders backend readiness and submits the
backend-provided profile definition through guarded activation. Verification
passed with 150 ProductManagement tests / 627 assertions, targeted PHPStan,
Pint, vendor TypeScript, touched-file ESLint, production build, and the Codex
in-app Browser flow.

On `Verification Electronics`, the Browser activated wholesale v2 with 7/7
checks passing, then rolled back to retail v1 with 7/7 passing. The immutable
wholesale v2 is retained as deprecated history; no products were reprofiled
and no other category was changed. No broad wholesale activation or release
merge occurred. The earlier P8.5 candidate-selection continuation is complete.

The separate local queue-worker health indicator follow-up is complete. The
dev Compose service now disables the inherited FrankenPHP HTTP metrics check,
matching the production worker definition; the worker was started for
verification and stopped afterward. Docker no longer reports the false
`unhealthy` state. No worker-specific stuck-job signal was added. Evidence is
recorded in `REPORTS/TASK-product-authoring-p8-operational-evidence-verification.md`.
