# Configurable delivery policies, product authoring and quotes — Luna handoff

Date: 2026-10-06. Mode: PLAN_ONLY. Planning scope authorized; application implementation and delivery await plan approval. Facts/ref checkpoints: `TASK-configurable-delivery-analysis.md`. Extend this plan in place; do not create parallel closure plans.

## 1. Outcome and scope

Implement configurable tenant/store delivery defaults, permission-controlled product overrides and delivery fees, a resumable product delivery step, backend product/cart estimates, checkout revalidation and immutable per-store delivery promises. Preserve existing tenant/store authority, publication review, category ownership, order-response isolation, COD allocation, refunds, inventory and delivery execution.

First implementation supports physical retail/wholesale products, one standard delivery service per store and one order destination. No external carrier, distance/geocoding provider, online collection, route optimizer, multiple destinations or multiple shipment units per order/store is implied. If a product family is unsupported, emit explicit unsupported capability; do not fake physical delivery. Configured preparation and transit windows are merchant estimates, not carrier guarantees.

## 2. Repository topology and execution

Reconcile the four clean release bases listed in the analysis. After approval, create/use `configurable-delivery/main` in each affected app repository from its verified `release-next`; each slice works on `codex/configurable-delivery-<slice>-<repo>` from that story and merges back locally only after its recorded approval. Use the existing checkout; do not create another workspace. Brain remains `main`. Infra source stays untouched.

Per slice: confirmed paths and contract → implementation → named checks/evidence → Verification Gate → approved cleanup/feature commit/push → separately approved local no-ff feature-to-story merge, post-merge checks and destination push/ref reconciliation. Final promotion of each story to release-next needs explicit approval. Never push a feature ref directly to a destination. Follow `RUNBOOKS/git-branch-promotion.md`.

## 3. Configuration and persistence contract

Proposed NEW classes/tables are design targets, not claims they exist. Place configuration in its owner module:

- Tenancy: `TenantDeliveryPolicy` / `tenant_delivery_policies`, one per tenant; active flag, positive version, timezone, working weekdays, cutoff local time, preparation min/max working days and finite service-area rules.
- Vendor: `StoreDeliveryPolicy` / `store_delivery_policies`, one per store/tenant; inherit tenant or explicit approved store override, positive version and nullable override fields. Existing `stores.delivery_mode` remains the single execution-mode source; do not duplicate it in these policies.
- ProductManagement: `ProductDeliverySettings` / `product_delivery_settings`, one per product; inherit by default; nullable preparation min/max override, delivery eligibility override and surcharge-per-unit minor amount. Product records do not copy the entire tenant policy. Exact finite override fields only; no arbitrary JSON passthrough.
- Service-area rules belong to the resolved tenant/store policy, with unique rule keys and validated selectors. Use finite JSON DTOs for weekdays/rules if that reduces table overhead; relational owner/version/money fields remain explicit. Configuration writers reject unknown keys. No second global geography dictionary.
- OrderManagement: delivery units gain an immutable validated `delivery_promise` snapshot containing service/area rule identity, policy/product versions, quoted_at, timezone, dispatch/date-window bounds and store delivery amount/currency. Order-item commerce snapshots retain product preparation/surcharge attribution needed for audits. Policy edits do not rewrite historical units.

Migration order: tenant defaults → store overrides → product settings → delivery-unit snapshot columns → workflow reconciliation and seeds. Add new migrations in their modules after current canonical schema; no backfill from invented historic data. Seed explicit local policies and grant registrations through existing seeders/factories. Do not reset/reseed shared databases: prior destructive-development permission belonged to earlier tasks, and this story does not need a reset. Existing products inherit; historical units expose absent/null promise. Do not fabricate dates for old orders.

Unconfigured defaults produce `requires_configuration` and no claimed free shipping/ETA. Before activating quote-enforced checkout, configure the existing QA/seed stores explicitly and expose actionable store setup readiness. Public users receive sanitized availability messages, not owner/configuration details. Slice D includes the precise enforcement switch and verifies old cart revalidation.

## 4. Authority and permissions

| Actor | Configuration | Product delivery data / fees |
| --- | --- | --- |
| Tenant admin, selected active tenant | Manage its tenant policy, approve/edit store overrides and grant/revoke delegated product permissions | Govern allowable overrides for its stores; use current product ownership/review boundaries for edits |
| Assigned vendor with active membership | Read effective store policy | Edit own store products' preparation/eligibility only with `delivery.product.configure`; edit product surcharge only with `delivery.fee.configure` |
| Sales manager/operator | Read only by existing authorized scope | No configuration write by role name; delivery.execute does not grant fee/product rights |
| Platform super-admin | Existing authorized platform governance access, with explicit tenant/store target and audit | No implicit cross-tenant assignment or bypass through forged header |

Register new named permissions alongside the existing delivery permission registration; keep Spatie's configured team/pivot and mapped morph semantics. Both delegated permissions default denied. Extend the existing tenant-membership grant pattern with an explicit finite permission allowlist and eligible member checks; retain delivery.execute's operator restrictions. Tenant admin can grant/revoke to an active assigned vendor in its tenant. Do not add a generic arbitrary-permission endpoint.

Every write checks active tenant membership, owner tenant, authorized store, current product assignment, exact permission and tenant-approved override limits. Store-level allowed override fields/fee maximum prevent a granted vendor from escaping tenant limits. Recheck at step save, review and commit; revocation after draft creation cannot authorize a later commit. Grant/revoke and configuration revisions record actor/time/changed fields using existing audit conventions without secrets. Backend projects finite editable/read-only/inherited field descriptors; UI hiding never substitutes for denial.

## 5. Fee and estimate decisions

Money: existing application currency/scale and MoneyMath are authoritative. Inputs normalize to nonnegative integer minor units; reject overflow, fractional minor values and invalid currencies. Never use binary-float arithmetic to choose rates, thresholds or distribute residue.

Each matching service-area rule defines flat base fee minor, nullable free-base-fee threshold minor and transit min/max working days. Product settings may add a permission-guarded per-unit surcharge, bounded by the tenant policy. This supplies product-level customization without charging a store's base fee repeatedly.

For each store: net merchandise = sum(item subtotal minus item discount), excluding tax/shipping/COD. Base fee is charged once; threshold at or above the configured value waives ONLY that base fee. Add sum(product surcharge × ordered quantity). A zero total delivery fee is explicitly free; a waived base plus nonzero surcharge is not free. Tenant run grouping does not merge store charges or change quoted amounts.

Distribute each store's computed total to its order/cart lines proportionally to net merchandise in integer minor units; if all weights are zero use equal weights. Floor shares and distribute remaining units in stable canonical product+variant order. Assert line sums equal store fee and store sums equal order shipping. Preserve existing per-store COD allocation and deterministic payment-fee attribution. Current refund behavior remains unchanged; do not implicitly introduce delivery-fee refunds or change item refund eligibility. Record existing row-total/refund arithmetic in Slice A and test nonzero shipping under it.

Coverage: rule selectors are normalized exact country, optional region/city/postal code, using a small deterministic matcher. Postal > city > region > country specificity; reject duplicate/equally specific overlapping selectors when publishing policy. No fuzzy address guessing or distance claims. Required unmatched/missing location returns unavailable/requires_destination; never silently select a cheaper default. Map/saved/typed order address normalization stays authoritative; product preview needs only coverage fields, not recipient phone/name.

Calendar: resolve store timezone and working weekdays/cutoff from effective policy. Start processing today only if today is a working day and before cutoff; otherwise next working day. Preparation zero means that processing day; positive N adds N working days. Store dispatch bounds use maximum preparation bounds across its selected products. Add matching rule transit bounds over the same calendar. No holiday exclusion is claimed unless an explicit holiday list is implemented in this policy and tested. Return an estimate window, timezone and computed timestamp; product preview is conditional on selected variant/quantity/destination. Multi-store order UI shows per-store windows; aggregate window, if supplied, spans earliest lower to latest upper and never implies simultaneous arrivals.

Product quotes are previews. At checkout recalculate from current published product/configuration, quantity and normalized address. Require current quote confirmation: client passes quote identity/version; backend recomputes, compares price/service/promise and rejects stale/tampered confirmation with field-keyed conflict and replacement quote. Never trust client fee/window. Placement atomically uses the accepted recomputed quote AFTER `resolveForCheckout`, before totals, allocation and unit creation. Serialize review/placement against policy/product revisions so no mixed-version promise is committed.

## 6. API/SDUI contract

Reuse the shared envelope. Finite versioned configuration DTOs and authoring descriptors define labels, field keys, supported renderer keys, bounds, inherited source and can_edit. Vendor renders the existing supported components; no executable renderer strings or UI-owned pricing/date arithmetic.

Consumer quote response: finite status `available|requires_destination|requires_configuration|unavailable|unsupported`, sanitized reason, currency, amount minor/null, estimate bounds/null, timezone/null and quote identity/revision/expiry when available. Cart quote contains authorized buyer lines grouped by store and current totals. Public projection excludes tenant/staff/permission/payment-profile metadata and internal policy payloads. Mutually incompatible status/value combinations are invalid, not permissive nullable blobs. Product detail may display preparation without a destination, but no arrival guarantee or fee claim until a quote is available.

New design routes: backend Consumer `POST product/{product}/delivery-quote` (same binding as existing `GET product/{product}`) and authenticated `POST cart/delivery-quote`. BFF mirrors these at `src/app/api/v1/consumers/product/[slug]/delivery-quote/route.ts` and `src/app/api/v1/consumers/cart/delivery-quote/route.ts`; the current `[slug]` route forwards to `/product/${slug}`, so preserve its actual identifier behavior and never infer that it accepts arbitrary slugs. Configuration routes: `GET/PUT tenants/current/delivery-policy`; extend existing `PUT tenants/current/stores/{store}/delivery-policy` using explicit `mode` and `configuration` branches without a second execution-mode field; new `PUT tenants/current/members/{membership}/product-delivery-permissions` accepts only the two named boolean grants. Quote/configuration controllers are new proposed paths, not existing files. Existing product detail remains sellability/publication guarded; quote requests enforce the same product/variant availability. Preserve saved-address ownership and validation envelopes. Consumer and mobile strict schema parity ships alongside every producer branch, including non-success states and absent historical promises.

Cart confirmation uses a server-signed opaque `quote_token`, expiring after fifteen minutes, binding authenticated buyer, canonical line identities/quantities, normalized destination hash, service/policy/product revisions, calculated charges and promise bounds. Verify signature, owner and expiry before recomputation; reject mismatches through the recorded stale-quote branch. Do not embed recipient contact information in a readable token or log tokens. Product preview cannot substitute for authenticated cart confirmation. Keep the signing boundary cohesive in the quote service; no separate general-purpose quote framework is required.

Planned backend implementation homes: configuration `Models`, typed `Data/Delivery` and `Services/Delivery` under Tenancy/Vendor; product settings in ProductManagement `Models` and `Services/Delivery`; quote calculator/matcher/confirmation in OrderManagement `Services/Delivery` with finite `Data/Delivery` DTOs; transport quote controllers under Consumer `Http/Controllers/Delivery`. Use distinct responsibilities and existing model/table conventions. Registration anchor is `Modules/AuthManagement/database/seeders/PermissionSeeder.php`, which discovers PermissionType enums through AuthorizationFacade: extend the existing delivery enum, confirm discovery and use the actual sanctum/team schema. Consumer cart response anchor is `src/modules/cart/schemas/responsePayloads/CartResponsePayload.ts`, which imports Cart from `src/modules/order/schemas/orderSchema.ts`; update that consumed contract, not an invented duplicate Cart schema.

## 7. Slices and touchpoints

### A — confirmed caller graph and permissions/configuration foundation

Before editing, report checked call graph, exact new filenames/routes, registration/seeder path and migration order. Existing backend anchors: `Modules/Tenancy/app/Http/Controllers/{StoreDeliveryPolicyController,TenantDeliveryPermissionController,TenantMembershipController}.php`, `Services/TenantAccess.php`, `Services/TenantMembershipService.php`; `Modules/Vendor/app/Models/Store.php`; `Modules/OrderManagement/app/Enums/DeliveryPermissionType.php`. Add cohesive configuration DTOs/models/resolver within Tenancy/Vendor, policy validation and explicit grant projection.

Audit all direct product create/update, import, backup/restore, cart add/increment/decrement and payment quote callers. Unknown/missing path is an investigation obligation, not permission to guess. Acceptance A1: cross-tenant writes/grants/forged context denied without mutation; A2: defaults/inheritance/version/validation/permission revocation; A3: same user switches tenants with no leaked permission cache; A4: registry and seeds use actual guard/team/morph config.

### B — delivery authoring and publication

Reuse `ProductDraftWorkflowBuilder`, `ProductDraftService::validateStep/buildValidatedData`, `ProductAuthoringRequestResolver`, authoring schema/context builders, retail/wholesale validators and persistence strategies. Add delivery between options and media: setup/category_details/options/delivery/media/review. New step renderer/controller remains cohesive; do not grow the aggregate form with duplicated policies. Vendor anchors: `components/client/product/{ProductAuthoringDraftForm,ProductAuthoringForm}.tsx`, `actions/draft.ts`, `hooks/useProductDraft.ts`, `schemas/ProductDraftSchema.ts`, existing `authoring/*` shell/navigation/footer.

Delivery settings are non-category product data; platform category dictionaries/profiles do not become tenant-owned. Connect save/stay, save/continue, progress/sidebar/input navigation, summaries, edit hydration, review preview, ticket submission and approved commit. No product delivery change affects published data until the existing publication boundary accepts it. Imports/direct writes/restore share settings validation and inheritance; omission means inherit, not undocumented fee overrides.

Before workflow v2 is used, reconcile existing in-progress draft rows idempotently: insert delivery at position four, move media/review positions, preserve saved payloads, invalidate any downstream completion dependent on unvalidated delivery, and resume at the first required incomplete step. Submitted/approved/committed review snapshots cannot be silently rewritten: preserve completed historical drafts; submitted drafts requiring new delivery settings must be reopened through the existing review/ticket workflow before v2 edit/commit. State the exact implementation for these branches in A, test it in B; do not leave two active authoring authorities or pretend a missing delivery step is complete.

Acceptance B1: inherited read-only fields and valid delegated overrides; B2: revoked grant/assignment prevents save+commit; B3: saved/resumed create/edit values and counts; B4: bad numeric/bounds return inline errors and block continue; B5: reviewed commit persists settings, pending edits preserve publication; B6: existing draft-state reconciliation and import/direct/restore parity.

### C — quote engine and public product experience

Create focused backend coverage matcher, effective-policy resolver and quote calculator with an injected clock, separate from controllers/Eloquent transport. Anchors: Consumer `ProductShowController`, `Services/ProductService.php`, route file; OrderManagement `Data/Order/DeliveryDestinationData.php` and `Services/Order/DeliveryDestinationNormalizer.php`. Reuse normalization conventions without demanding private recipient fields for product preview.

Vendor settings UI extends `TenantStoresManager`, `tenant-store-actions.ts`, `TenantMembersManager` and membership actions/schemas; reuse typed existing components and backend descriptors. Consumer anchors: `src/modules/product/schemas/ProductSchema.ts` and existing product-detail proxy; add narrowly named quote schema/route. Mobile: `modules/product/{schemas/ProductSchema.ts,hooks/useProductScreen.tsx}` and existing product-detail composition; owned delivery info component uses design-system primitives. Audit/remove or adapt unconsumed fixed `PolygonFreeDelivery` without falsely calling it an active runtime badge.

Acceptance C1: coverage specificity/no-match/missing location; C2: cutoff/weekend/timezone/zero-prep windows with deterministic clock; C3: fee threshold boundary/surcharge/overflow/no duplicated base; C4: public payload contains no tenant-private policy; C5: real product view destination change and explicit unavailable/unknown states in native app. Both supported product families and optionless/variant selection are covered.

### D — cart/checkout quotation, authoritative fee and order snapshots

Anchors: `Services/Commerce/ProductPurchaseLineResolver.php`, `Services/Cart.php`, `Data/Cart/CartItemData.php`, `Services/Order/Creator.php`, Consumer cart controllers/projector, `Order/PlaceController.php` and `PlaceOrderRequest.php`. Creator currently resets canonical lines: apply accepted delivery shipping AFTER that reset and BEFORE totals. Add snapshot to existing units; retain order-address equality, allocation profiles, one COD fee and inventory atomicity.

BFF anchors: `src/app/api/v1/consumers/cart/items/{route,increment/route,decrement/route,remove/route}.ts`, `orders/place/route.ts`, existing cart schemas. Mobile: `modules/cart/actions/cartService.ts`, `app/(private)/(tabs)/cart/{checkout,payment}.tsx` and actual cart/checkout state hooks discovered in A. Destination/cart/service changes invalidate the current confirmation; fee/promise refresh must be visible before submit, never a background unexpected charge.

Activation sequence: producer quote API and compatible client parsers → product/cart UI obtains confirmed quote → placement version contract → mandatory confirmed quote enforcement and stale-cart tests. Keep this transition within D, no completed slice leaves consumers unable to place valid orders. Worker reports the exact switch; no permanent bypass/client shipping fallback.

Acceptance D1: per-store fee once, multi-quantity/surcharges, mixed-tenant amounts and minor-unit residue; D2: client tampering/stale policy/product/quantity/address rejected before order creation; D3: re-resolve cannot erase shipping and quote race cannot mix versions; D4: exact order/line/allocation reconciliation, COD fee once and current refund/receipt regressions; D5: native checkout creates one QA order with matching displayed/persisted totals and snapshots; reuse it afterward.

### E — promises in tracking and operational surfaces

Anchors: `Modules/Consumer/app/Http/Controllers/Order/TrackController.php`, `Modules/OrderManagement/app/Services/Order/OrderResponseProjector.php`, current delivery queue/coordinators; Consumer `src/modules/order/schemas/responsePayloads/GetOrderTrackingResponsePayload.ts`; mobile `modules/order/schemas/TrackingSchema.ts`, `utils/mapOrderTrackingToTimeline.ts`, existing account tracking route; Vendor order detail and `DeliveryUnitsPanel`/queue.

Per-store historical snapshot drives promise display; later policy edits cannot change it. Backend scoped projection includes only authorized units/promises; no foreign store totals or policy internals. Legacy units show no estimate. Run grouping/reassignment and preparation/delivery events remain their existing services.

Acceptance E1: product-policy edit leaves existing promise unchanged; E2: buyer sees own units/windows only, tenant/vendor/operator scopes hold; E3: legacy null projection, strict full/scoped contracts and destination finite-leaf parity; E4: existing run, cancellation, refund, inventory and denial/idempotency tests still pass.

### F — final integrated proof and delivery

Acceptance F1: Browser tenant admin configure/grant/revoke and vendor create/edit/save/resume/review; F2: native product estimate, destination/cart change, fee refresh, confirmed COD checkout and tracking on the SAME QA order; F3: authenticated HTTP matches DB snapshots/totals and cross-tenant denials; F4: touched export/alias/mock/TODO/obsolete badge and permission residue closed across four repos; F5: every A–E acceptance ID has exact named evidence, failures repaired in place.

Use declared Bun scripts and existing native automation guidance; Android ADB is the documented fallback, not endless Device Hub retries. Reuse running host runtimes, `.env`/LAN resolution and recorded native workflow. Backend checks run from infra with both env files, explicit Modules PHPStan paths, changed-path containerized Pint and Octane reload. No infra edit is needed. Full test/lint/type/format/Doctor outcomes must distinguish current failures from accepted baseline and fix touched/new failures. Do not claim proxy/web proves native buyer checkout.

Persist paired implementation/verification reports and exact refs/commands/acceptance matrix. Hold isolated fixture/PAT until Gate approval, then bounded teardown with no unrelated records touched. Feature commits and local story merges follow per-slice approvals; final coordinated promotion of backend/Vendor/Consumer/mobile remains separately approved. No feature-only direct remote ref promotion.

## 8. Documentation and open-decision discipline

Update existing `MAP/behavior-map.md` delivery/product/fee semantics after verified implementation, not while merely planning. Extend product authoring and commerce knowledge in place; keep this plan original authority. Each slice updates Active Context with base/current refs, passed acceptance IDs, unresolved concrete findings and next step. Do not turn uncertainty into worker discretion: any conflicting accounting/refund or draft-review contract discovered in A must be resolved in this plan before affected implementation.

## 9. Luna start prompt

Continue configurable delivery from Brain Active Context and `REPORTS/TASK-configurable-delivery-plan.md`. You are the implementation worker. Begin Slice A by reconciling all four refs and reporting the exact caller graph, permission registration, proposed route/model paths and migration/workflow reconciliation sequence before editing. Implement slices A–F in order after plan approval, using inherited defaults, explicit tenant-scoped override grants, server-owned quotes and fee arithmetic, existing product review/delivery/accounting authorities and same-slice client contracts. Preserve completed order isolation and COD-only behavior. Map every acceptance ID to evidence, present each Verification Gate, and follow separate feature/story/release approval gates. Reuse existing scripts, runtimes and one bounded QA order; do not invent provider capabilities, reset shared data or promote release-next without explicit approval.
