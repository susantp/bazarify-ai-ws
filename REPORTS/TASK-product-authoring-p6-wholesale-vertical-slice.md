# Product-authoring P6 — wholesale vertical slice

Status: implementation complete; verification gate open for a real wholesale
category browser walkthrough. This is the approved first non-retail family
slice; it does not activate a category by itself.

## Contract freeze

Wholesale is a bulk-catalog family built on the existing sellable-variant
semantics:

- sellable unit: a product variant/SKU;
- product SKU: universal, globally unique, and server-generated when omitted;
- variant SKU: required when variants are enabled and globally unique;
- price: fixed per-unit money, represented by the existing product base price
  and variant price fields;
- availability: existing variant availability flag;
- inventory: existing variant stock/reservation path;
- customer options: existing category attributes and variant combinations;
- fulfillment: existing retail shipping/order path for this first slice;
- wholesale rule: a family-owned minimum order quantity (MOQ), shared by all
  variants of the product, with a positive integer minimum of one;
- product images and taxonomy specifications: existing capabilities;
- import, booking/scheduling, service areas, payout, and new cancellation or
  dispute rules: explicitly out of scope for P6 and remain unavailable;
- vendor authorization: existing `store_categories` plus the active immutable
  category authoring profile; the client cannot select a handler directly.

This deliberately makes wholesale a constrained bulk-selling extension rather
than pretending it is a second fulfillment system. P7 must define whether cart,
order, fulfillment, cancellation, and refund semantics need wholesale-specific
behavior before consumer activation.

## Current code seams used

- `ProductStrategyRegistry` remains the only handler lookup authority.
- `WholesaleProductStrategy` composes the existing retail variant/image/SKU
  persistence path and owns wholesale validation plus the MOQ extension write.
- `WholesaleProductDetail` is a one-to-one family-owned record keyed by
  `product_uuid`; MOQ is not added to the common `products` table.
- `CategoryAuthoringProfileData` gains an explicit wholesale profile factory;
  existing retail profile payloads remain valid and unchanged in behavior.
- The authoring schema emits the wholesale MOQ field only for a wholesale
  profile. Retail fields and renderer behavior remain unchanged.
- Vendor submission derives `type` from the resolved authoring profile instead
  of hardcoding `retail`; the existing dynamic field contract carries the
  wholesale field and its validation metadata.

## Implementation sequence

1. Add the family-owned wholesale detail model, relation, and additive table
   migration with a positive MOQ check and unique product foreign key.
2. Add the wholesale validator/strategy and register it through the existing
   injected strategy registry.
3. Make create/update request rules conditional on the submitted transport
   type, while the profile resolver remains the final server authority.
4. Emit the wholesale MOQ field from the backend authoring schema and include
   the detail in product edit/show payloads.
5. Widen vendor Zod contracts and use the resolved profile type in create/edit
   submissions; render and submit MOQ through the established form path.
6. Add focused backend tests for profile/schema selection, MOQ validation,
   persistence, and update behavior; run client typecheck/lint/build and
   cross-repository contract checks.

## Verification requirements

- Backend: focused P6 tests, relevant product-authoring regression tests,
  Pint, PHPStan diagnostic review, migration status, and Octane reload after
  PHP changes.
- Vendor: `bunx tsc --noEmit`, ESLint, production build, and a browser check
  against a category whose active profile is explicitly wholesale.
- Contract: real authoring-context and edit responses must parse in vendor Zod;
  verify `metaData.error`/nullable payload handling and every MOQ leaf from the
  backend serializer.
- Commerce safety: retail create/edit/import/cart/order behavior must remain
  unchanged; wholesale must not appear for categories whose profile is retail.
- No story-to-`release-next` merge or branch deletion is part of this phase.

## Verification evidence (2026-08-27)

- The additive migrations
  `2026_08_27_120000_create_wholesale_product_details_table` and
  `2026_08_27_120100_add_deleted_at_to_wholesale_product_details_table` are
  applied in the local development database as batches 18 and 19. The second
  migration was required because the model's soft-delete scope exposed that
  the already-applied first migration did not yet contain `deleted_at`.
- Focused backend verification passed: 15 tests and 51 assertions.
- Complete ProductManagement verification passed: 128 tests and 541
  assertions.
- Backend Pint passed for 581 files; ProductManagement PHPStan reported no
  errors; FrankenPHP/Octane workers were reloaded after the PHP changes.
- Vendor `bunx tsc --noEmit --incremental false`, `bun run lint`, and
  `NODE_ENV=production bun run build` passed.
- The focused integration test verified category-context/schema exposure,
  wholesale create, family-detail persistence, edit payload exposure, and
  invalid MOQ rejection.
- Browser verification passed with the seeded ready-vendor persona and a
  temporary explicitly wholesale category/profile: category selection exposed
  the MOQ field, product creation succeeded with the repository placeholder
  image, edit hydration returned MOQ `12`, changing it to `18` saved, and a
  fresh edit-page load returned `18`. The browser console had no warning or
  error entries.
- The browser walkthrough caught and closed two integration defects before
  passing: the applied wholesale table needed an additive `deleted_at`
  migration, and the vendor update payload was not forwarding
  `minimum_order_quantity`. Both fixes are now in the story worktrees.
- The temporary products, category, profile, store assignment, attribute, and
  attribute value were removed by exact identifiers. The local database again
  has zero active wholesale profiles, so wholesale remains intentionally
  inactive in normal seed data.

## Exit gate

P6 is complete only when a wholesale category profile can authorize a vendor,
the vendor can author and edit a wholesale product with MOQ, the backend
persists and returns the family extension, unsupported capability input fails
closed, retail regression evidence is green, and P7's commerce questions are
explicitly handed off. Until then, keep wholesale profile activation controlled
by test/administrative data and do not silently activate it in seed data.
