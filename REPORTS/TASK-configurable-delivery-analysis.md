# Configurable delivery — code-grounded analysis

Date: 2026-10-06. Mode: PLAN_ONLY. Backend, Vendor, Consumer and mobile inspected from their own roots. No application changes, migrations, seeders or application tests were run.

## Problem and authorized outcome

The user identified a gap between product authoring and operational delivery. Vendors should capture product delivery requirements using inherited defaults and guarded overrides; buyers should receive meaningful delivery estimates. The user additionally authorized permission-controlled delivery fees and a persisted Luna implementation handoff plan.

## Reconciled facts

All application worktrees are clean on `release-next`. Fresh `git fetch origin` confirmed these remote/tracking bases match local HEAD:

| Repository | Base |
| --- | --- |
| Backend | `44530875f6664ece6a4cea3c119f7734a630c098` |
| Vendor | `1a76b85c95239a96c3bea0ccd85ae9877c8d8bca` |
| Consumer | `06d058b3ecdc9b23a59bd2dec2b971437d465088` |
| Mobile | `af7a97215777711080ff85a7485a61fffdeaabc6` |

Sibling identity is in `CORE/SOURCE_OF_TRUTH.md`; implementation must re-fetch/reconcile rather than assume these checkpoints remain current.

## Confirmed call paths and gaps

- `Modules/ProductManagement/app/Services/Drafts/ProductDraftWorkflowBuilder.php` defines setup, category_details, options, media, review. No delivery step exists. Workflow version is v1.
- `.../Drafts/ProductDraftService.php::validateStep()` currently checks setup only; all other steps return no step errors. `buildValidatedData()` merges setup/category/options/media and uses `ProductAuthoringRequestResolver`. Commit calls retail/wholesale persistence strategies and the existing ticket-reviewed publication flow. Delivery must reach validation, persistence, edit hydration and review, not just a new UI panel.
- `Modules/ProductManagement/app/Data/Commerce/ProductCommercePolicyData.php` supports `inventory_shipping`; no preparation duration, service coverage, delivery quote or ETA computation is present in this policy.
- `Modules/Tenancy/app/Http/Controllers/StoreDeliveryPolicyController.php` accepts only delivery mode. It requires tenant-admin and authorizes the store through `TenantAccess`.
- `TenantDeliveryPermissionController.php` grants/revokes `delivery.execute` for active tenant operators through Spatie permissions; `TenantMembershipController.php` projects the capability. This is an existing scoped grant pattern, not permission to broaden execution authority.
- `Modules/OrderManagement/app/Services/Commerce/ProductPurchaseLineResolver.php` reconstructs authoritative cart/checkout lines from product/variant/quantity. `CartItemData::row_shipping` defaults to zero. Consumer add/increment/decrement callers must be checked together before adding destination-aware quotes.
- `Services/Cart.php` adds line shipping using minor-unit conversion; `Services/Order/Creator.php` re-resolves lines before totals, then adds the platform COD fee separately. Shipping must be applied AFTER canonical checkout resolution, or it will be lost. Creator persists line shipping and uses the existing per-store payment allocations.
- `Creator::createDeliveryUnits()` groups items by store, snapshots delivery mode and assignee, and creates quantity-bearing unit items. The delivery migration enforces unique order/store units. Delivery runs group eligible units within one tenant. This story does not require another shipment authority.
- `DeliveryDestinationData` contains text country/region/city/locality/postal_code and optional coordinates/place_id. Saved/typed/map normalization creates matching operational and immutable order addresses. No canonical geographic-zone-ID catalog was discovered in these paths: do not invent one from a field name.
- Consumer `ProductShowController` delegates to `Services/ProductService.php`; product detail does not currently supply an ETA. `Order/TrackController.php` explicitly emits null estimate bounds and per-store unit tracking.
- Vendor draft action/hook/form/schema and the shared authoring shell are existing integration boundaries. `TenantStoresManager` and `tenant-store-actions` already expose mode editing; do not create another portal.
- Consumer BFF product, cart and order schemas/routes and mobile product/cart/tracking contracts require same-slice parity. Mobile `PolygonFreeDelivery.tsx` contains a fixed FREE DELIVERY label; the inspected source search found only its test importing it, not an active product-page caller. Do not claim it is currently displayed; either wire a data-driven delivery component or remove an orphan after caller verification.

## Root cause

Delivery execution was implemented in the commerce story, while configurable preparation/service pricing and pre-purchase quotation were not part of that completed contract. Product drafts and shipping arithmetic provide reusable foundations but do not currently establish a delivery promise.

## Architecture review

Backend owns permissions, effective configuration, coverage matching, date/fee computation, snapshots and accounting. Vendor renders backend-defined form/capability data. Consumer proxies/validates; mobile presents using its owned design system. Category metadata remains platform-scoped. Reuse existing delivery execution, permission teams, draft service, MoneyMath, destination normalization and payment allocations. Infra remains outside scope.

## Handoff and uncertainty boundary

The plan fixes proposed behavior and acceptance criteria. Slice A must confirm the remaining full caller graph (imports/backup restores/direct product writes, increment/decrement and payment projections) before editing and report any conflicting contract with exact source evidence. This report does not claim those entire paths or runtime flows were executed. No framework or provider integration is assumed. Configuration/quote tests, Browser and native proof belong to implementation slices.
