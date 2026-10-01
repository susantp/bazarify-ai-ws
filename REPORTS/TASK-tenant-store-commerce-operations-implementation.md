# Tenant store commerce operations — implementation record

Date: 2026-09-28. Scope: tenant-store provisioning and delegation, COD allocations, and Slice D item refund authority across backend, vendor, Consumer, and mobile. Delivery is through the existing `tenant-store-commerce-operations/main` story branches. No `release-next` promotion is authorized by this checkpoint.

## Contract implemented

- A store belongs to its tenant. `assigned_vendor_user_uuid` is the one current vendor assignment authority; assignment events are audit history. Operator-to-store scope remains on the existing operator assignment pivot.
- Solo onboarding still provisions its private tenant and first store; tenant admins can create an unassigned store and manage active vendor membership/assignment in their tenant. Existing product category/onboarding foundations remain wired.
- Order item `created_by_user_uuid` records the product author at order creation. It is audit provenance, not a vendor assignment or seller authority. `store_uuid` governs seller and operational scope. No `vendor` relation, alias, vendor response field, or fallback to the current store assignee remains for historical order items.
- Store and tenant APIs/UI are updated together. Vendor order details render the store and do not label the product-author audit identity as the vendor.
- The user explicitly authorized a clean canonical schema for this undeployed application, including migration replacement and development reset/reseed instead of compatibility residue or backfill. This does not authorize destructive changes to deployed data.

## Delivered refs

- Backend feature `5909aebe16af8635277975c6d8e454690db5e7b7` was locally merged with `--no-ff` as `063eaf8727652f90cbf98a6484dc57c515e980b7` into `tenant-store-commerce-operations/main`. Local, tracking, and live story refs agree at the merge commit; feature is an ancestor. Backend `release-next` remains `6a1112930005c339f6db21425abab15b2791c7b9`.
- Vendor feature `fd6f6820829d41743d380760a8cc837c20eaccdc` was locally merged with `--no-ff` as `0a0573bca4bb8480f6a9dd17d10fcab80a952555` into `tenant-store-commerce-operations/main`. Local, tracking, and live story refs agree at the merge commit; feature is an ancestor. Vendor `release-next` remains `145883157e4de78ae1d55e1e78de64e829df612b`.
- Both feature refs and story refs were pushed. Both worktrees are clean. Neither story branch was promoted.

## Paths covered

Backend changes span `Modules/Vendor`, `Modules/Tenancy`, `Modules/AuthManagement`, `Modules/Dashboard`, `Modules/ProductManagement`, `Modules/OrderManagement`, and `Modules/Consumer`, including store models/controllers/routes, tenant membership and onboarding services, product/import/dashboard scope readers, order DTO/serialization/access/factory paths, and related tests/seeders/migrations. The new paths are `Modules/Vendor/app/Http/Controllers/Store/TenantStoreController.php`, `Modules/Vendor/app/Models/StoreVendorAssignmentEvent.php`, and `Modules/Vendor/database/migrations/2026_09_27_210000_create_store_vendor_assignment_events.php`.

Vendor changes span `src/modules/auth`, `src/modules/core`, `src/modules/order.management`, `src/modules/product.management`, and `src/modules/vendor`, including tenant-store actions, schemas, store management UI, and order item projection. New paths include the tenant workspace store page, `TenantStoresManager`, tenant-store action/schema, and a focused schema test.

## Known verification boundary

The in-app Browser could not reach the configured vendor hostname from its network context. Loopback loaded the vendor shell but did not render an order item row, so solo/invited store creation and the revised order item display were not visually proven in Browser. No fixtures were created or saved to manufacture a visual result. The same limitation was disclosed at the Verification Gate and the user approved delivery.

## Slice C implementation — COD profile allocation

Slice C adds tenant COD profiles and store policy/override records, a store-order allocation per order/store, and allocation-bound transaction evidence. Checkout resolves each store's effective profile and snapshots payee display/version; the order-level fee is assigned deterministically, and allocation amounts must sum exactly to the authoritative order total. Cash receipt confirmation is actor-authorized and idempotent; the order stays pending until every allocation has a confirmed receipt. Tenant/store profile APIs are tenant-scoped. Buyer response projections expose only the allocation UUID, amount in minor units, method, and status.

Only COD remains selectable. Mobile card and IME Pay placeholders and their tests/actions were removed, and the Consumer/mobile payload schemas now validate COD plus store allocations. The synthetic cash collector and DTOs, obsolete payment transaction migration, fabricated paid-order seeder/factory paths, and old payment coordinator tests were removed. The replacement transaction migration is allocation-aware. Slice D owns refund requests and return confirmation; the current refund coordinator fails closed when there is no real processor or confirmation flow.

The user explicitly authorized canonical schema replacement and reset/reseed for this undeployed development application. The development database was rebuilt and seeded after migration changes. Post-seed and post-suite reads showed `orders=0`, `paid_orders=0`, `allocations=0`, and `transactions=0`; no fabricated paid seed orders remain. This authorization does not apply to deployed data.

### Slice C delivery

- Backend feature `90b9fd68c75bedc0748ca543d4e2ab6ddeab3351` was locally merged with `--no-ff` at story commit `5972f821209332befe409bb39c2a67af0f914f46` on `tenant-store-commerce-operations/main`.
- Consumer feature `f3e1b81a36d555ee586362f904c8c78c73c1fbee` was locally merged with `--no-ff` at story commit `9f53f4b0e1bacd71fe40dd2c3f8916f5f01b82f8` on `tenant-store-commerce-operations/main`.
- Mobile feature `286f6e31d58f65006acb7b043bd05496c3c74a74` was locally merged with `--no-ff` at story commit `da752a0024ea48f2a1f6495abb43694b7d6b0808` on `tenant-store-commerce-operations/main`.
- Each story local ref, tracking ref, and live origin ref agrees. Feature commits are ancestors of the story commits. Worktrees are clean. Consumer and mobile story branches were newly published from local story merges. `release-next` was not changed.

Slice C source paths span backend `Modules/Tenancy`, `Modules/Vendor`, `Modules/OrderManagement`, and `Modules/Consumer`; Consumer `src/modules/order/schemas/responsePayloads`; and mobile `app/(private)/(tabs)/cart`, `components/cart/payment`, `components/common/icons.tsx`, `hooks/usePaymentScreenHook.tsx`, and `modules/order/schemas/responsePayloads`. Full path details are recoverable from each story merge commit.

## Slice D implementation — store order refund authority

Backend added `StoreOrderRefund` persistence and lifecycle status, item/allocation-scoped API routes, request validation, and buyer order projections. The existing `ItemRefundCoordinator` now owns the transitions. A request is bounded by the item's refundable quantity and collected allocation; a duplicate request is idempotent and another active request is denied. Vendor requests are restricted to the currently assigned store. Tenant administrators/platform super-admins decide and confirm; operators and foreign-tenant actors are denied. Refunded quantity and payment projection change only after a cash-return confirmation with receipt evidence. The refund transaction links to the original collection. Staff decision/receipt evidence is omitted from buyer responses. The unused synthetic refund processor contract and DTOs, plus their disconnected unit test, were removed after caller scans.

Vendor order detail now validates and renders request/decision/return-confirmation actions according to server-projected capabilities and refund history. Consumer and mobile validate the buyer-safe item refund projection; mobile order items display refund progress. COD remains the only operational collection/refund method; this work does not claim electronic settlement or provider-backed refunds.

### Slice D delivery

- Backend feature `b0fed034dc3ca8a593c647c745139d924f90a9c5` was locally merged with `--no-ff` as `bcc01ff75b2f951a61122f73908b8f2b6fe17f1f` into `tenant-store-commerce-operations/main`.
- Vendor feature `34da22230bfcbcd1e9b1399ad30a3e6d99a804f8` was locally merged with `--no-ff` as `62186aabca0eb83ec7f35128356c4cd4e7474573` into `tenant-store-commerce-operations/main`.
- Consumer feature `2c6f2882ca137ffa7c0199f861a0c54aebb467d0` was locally merged with `--no-ff` as `fdb0954ed2bfa2c9583c67686472ac8f945a934c` into `tenant-store-commerce-operations/main`.
- Mobile feature `8921a02ea584276638fce5c12c692a0ba4f16d74` was locally merged with `--no-ff` as `1d9456f28e9b0c820bbbf4e0df3a062bd868ddff` into `tenant-store-commerce-operations/main`.
- Feature and destination story branches were pushed. Local, tracking, and live story refs agree; each feature commit is an ancestor; all four worktrees are clean. Backend `release-next` remains `6a1112930005c339f6db21425abab15b2791c7b9`, vendor `145883157e4de78ae1d55e1e78de64e829df612b`, Consumer `3b063529efc8b312edab2bdb02f99bae8fc2db8e`, and mobile `eebb0a7d0a35d9d03ced1737c57ef7f3b3f22daa`. No release promotion occurred.

## Slice E implementation — delivery operations

Slice E replaces item-level shipment mutation with tenant/store delivery units and append-only events. Store delivery policy selects vendor-managed or tenant-managed execution; tenant delivery runs group authorized store work without crossing tenant boundaries. Preparation, hand-off, partial cancellation/inventory release, delivery assignment, and delivered status are explicit API operations. The Vendor workspace exposes assigned vendor actions and a tenant shared queue; Consumer/mobile tracking projects safe per-store progress.

Application-host semantics are explicit: `vendor.*` serves the Vendor app and `admin.*` serves the Admin app. Both are role-specific application surfaces and tenant-context-neutral, not tenant identifiers. The backend resolves neutral/reserved hosts before tenant-domain lookup, and the Vendor resolver refuses to infer a tenant from either app host even if session `domains[]` contains it. Tenant context comes from an authorized explicit selection on neutral hosts or an exact active, verified tenant-domain record.

Browser proof used the existing authenticated Vendor app and the authorized persistent QA order `QA-DELIVERY-20260929-001`. The delivery unit advanced through preparing, handed-off, and delivered. Persisted state showed completed preparation/handoff/delivery quantities of one, zero canceled, ordered events `prepared`, `handed_off`, `delivered`, and inventory reduced by one at hand-off. No new Browser console errors appeared. No cash collection, refund, or electronic settlement was performed. This proves Vendor-managed delivery; Admin host behavior was covered at resolver/API-test level, not by a separate Admin Browser walkthrough.

Feature commits: backend `dd564956b62f9fe17120de715a6785f703ccd926`, Vendor `de7ef4b1682e0007dafe23cf6afdcd804d3d3244`, Consumer `d783080b0c239b22404105acd9eb8f349d430d80`, and mobile `4d9fd3d45d45427d422faac14f71acdee8950860`. Each was pushed to its `codex/tenant-store-slice-e-delivery-*` branch and locally no-ff merged into its existing story branch. Final story tips: backend `12a9cc005f090803f18493c08babe3f19d8ec426`, Vendor `28e143d943c635520908422bd8e251ad4061e5e5`, Consumer `23b1048e22ecb817210219b905364b0be7f14401`, mobile `fa9e550ab0cd103785287a5ba79bcacb6736544b`. Local, tracking, and live story refs agree, feature commits are ancestors, and all four worktrees are clean. `release-next` remains unchanged at the SHAs listed above.

The runtime host allowlist change is isolated to Infra `docker-compose.yaml`, committed as `2eefb57653825556eb8f7bf5ed8ecb6e9f391eec` on the existing `bazzarify-config` branch and pushed. The pre-existing local untracked `mysql/` and `nginx/sites/main-site.conf` operator artifacts were not staged or changed.

## Slice F implementation — public storefront and native buyer flow (2026-10-01)

Slice F completed the store-based buyer surface across the backend, Consumer BFF, and mobile app. Backend public product and top-product queries now require ACTIVE publication state, remain scoped to the requested store, and bypass the stale serialized paginator cache so a newly hidden product cannot continue to appear from cached data. Tracking dispatch validates UUIDs before using the UUID column and routes non-UUID identifiers to the buyer-scoped order-number lookup. Consumer owns matching store storefront proxy routes and Zod contracts. Mobile uses store identity through the buyer storefront screens and existing design-system theme tokens; location permission onboarding remains inline and browsing works without location access. The existing QA order and COD rules were preserved; no duplicate order, receipt confirmation, electronic payment, or settlement was created.

### Slice F delivery

- Backend feature `66279daa49e8d0b7bd30bd1839eed4ca3ef268c3` was pushed on `codex/tenant-store-slice-f-storefront` and locally merged with `--no-ff` into `tenant-store-commerce-operations/main` at `d943f42f74423cd4642da26a22dab43e197ce230`.
- Consumer feature `cee1caaa535d695f016511da1734e0295def6798` was pushed on `codex/tenant-store-slice-f-storefront` and locally merged with `--no-ff` into `tenant-store-commerce-operations/main` at `6fa75b69126e36b236af56849e2ff1f08b9911ad`.
- Mobile feature `4038047672c6342c6db4179e8310fde1c62054c0` was pushed on `codex/tenant-store-slice-f-mobile-residue` and locally merged with `--no-ff` into `tenant-store-commerce-operations/main` at `f20d6fd6a9114fb343df109cbff156414ba192f4`.
- Each feature is an ancestor of its story tip; local, tracking, and live story refs match. All three worktrees are clean. Vendor story remains `28e143d943c635520908422bd8e251ad4061e5e5`, unchanged and clean. No `release-next` ref was changed.
