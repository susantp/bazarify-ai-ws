# Product Authoring P5 — Vendor Dynamic Authoring Renderer Implementation

## Problem statement

The backend P4 authoring contract was available through the existing category
bootstrap and product edit payload, but the vendor portal still used the older
retail capability flags as its rendering authority. That left the vendor
renderer unable to prove schema/version parity or fail closed on an unknown
authoring contract.

## Confirmed implementation

- Added a strict `product-authoring.v1` Zod contract under the colocated
  ProductManagement module.
- Mirrored the backend field types, scopes, capabilities, requiredness,
  unavailable-field reasons, profile identity, and nested variant item fields.
- Preserved the backend PHP empty-array/object dual shape for validation and
  metadata maps at the contract boundary.
- Validated the shared API envelope for category authoring context and product
  edit bootstrap before returning payloads to the UI.
- Added a finite local renderer registry keyed by approved field types. Backend
  data never names or executes a component.
- Create and edit now derive image, base-price, specification, variant, and
  customer-option visibility from the validated schema. Existing retail input
  components and submission flow remain in place.
- Product SKU remains visible as a common field and remains distinct from
  variant SKU.
- Backend-provided unavailable-field reasons are rendered as explanatory
  metadata. Missing schema data produces a recoverable authoring-contract
  error instead of silently falling back to a retail form.
- Image-required client guards now respect the schema's image capability.
- No backend, consumer, mobile, infrastructure, authorization, persistence, or
  product-family activation code was changed.

## Changed vendor files

- `src/modules/product.management/schemas/ProductAuthoringSchema.ts`
- `src/modules/product.management/utils/productAuthoringRenderer.ts`
- `src/modules/product.management/actions/category.ts`
- `src/modules/product.management/actions/product.ts`
- `src/modules/product.management/hooks/useProductAuthoring.ts`
- `src/modules/product.management/index.d.ts`
- `src/modules/product.management/components/client/product/Create.tsx`
- `src/modules/product.management/components/client/product/Edit.tsx`
- `src/modules/product.management/ui/ProductDetail.tsx`
- `src/modules/product.management/ui/UnavailableAuthoringFields.tsx`
- `tests/productAuthoringSchema.test.ts`

## Producer/consumer audit

The producer is the backend `ProductAuthoringSchemaData` serializer and the
existing authorized category-context endpoint. The vendor category action and
product edit action are the only consumers changed. Consumer and mobile do not
consume this vendor-only authoring bootstrap, so no changes were required in
those repositories.

## Verification evidence

- `bun test`: passed all 3 discovered vendor test files, including the new
  schema/renderer assertions.
- `bunx tsc --noEmit`: passed.
- `bun run lint`: passed.
- `bun run format:check`: passed.
- `bun run build`: passed with Next.js 16.3.1 production compilation and route
  generation.
- `git diff --check`: passed.
- Local HTTP smoke: `/products/create` redirected unauthenticated requests to
  `/login`; the login response retained the local-only admin, no-store,
  incomplete, and ready vendor persona buttons.

## Verification evidence — authenticated local browser

The authorized local runtime was started with the agreed backend API,
PostgreSQL, PgBouncer, Redis, and queue-worker containers. FrankenPHP was
healthy on port 8081 and the vendor portal was served at
`http://vendor.larashops.local:3001`.

- `vendor_no_store`: PASS. `/products/create` remains the route, but the
  readiness guard renders `Vendor store is required.` and no authoring form.
- `vendor_incomplete`: PASS. The user is routed to `/store-remediation` and
  sees `STORE SETUP INCOMPLETE`; product authoring is not exposed.
- `vendor_ready`: PASS. `/products/create` renders the common product form;
  selecting the authorized `Verification Root > Verification Beauty` category
  enables the commit action and renders schema-driven `Product Images` and
  `Customer Options` surfaces.
- `vendor_with_store_with_categories`: PASS for the same ready surface, but
  the existing local helper maps this persona to the same credential as
  `vendor_ready`; it is not independent multi-category coverage.
- Existing-product edit browser coverage: PASS. A temporary ready-vendor
  retail product was created with the existing valid local scooter asset,
  opened at `/products/01a02435-b2b1-70bc-9467-4dca1ce1aed5/edit`, and verified
  for schema-driven Product Images, Customer Options, common product SKU, and
  optionless variant SKU/stock/price hydration.
- Cleanup: PASS. The temporary product, linked image record, and exact local
  image file were permanently removed. The seeded persona accounts, stores,
  categories, and onboarding data were not modified.
- Cleanup note: the canonical `DELETE /product-management/products/{uuid}`
  endpoint returned HTTP 500 because its `{uuid}` route parameter did not bind
  to the controller's `Product $product` argument. Cleanup therefore used the
  exact confirmed UUID through the backend model in the local container. This
  endpoint/model-binding defect is separate technical debt and was not changed
  in P5.
- The browser runner used the installed system Chrome executable because the
  Playwright headless-shell package was unavailable locally. This is a test
  harness limitation, not an application failure.

## Drive artifact status

The P5 plan is synced to the Drive `plans` folder. After verifying that the
`ecommerce/verification` destination is the user-viewed, unshared folder that
already contains the workstream's internal reports, the implementation report
was uploaded successfully to Drive:

[`TASK-product-authoring-p5-vendor-dynamic-authoring-renderer-implementation.md`](https://drive.google.com/file/d/1u6HXosS7l79zEHIEiwhCe3N3zK49FGA6/view?usp=drivesdk)

The local brain report remains the authoritative engineering record; Drive is
the organized continuation copy.

## Approval boundary

This report records the P5 Verification Gate evidence and checkpoint. The
phase branch checkpoint is committed and pushed as vendor commit `b3f4602`.
It must not be merged into the story branch until the final Verification Gate
is explicitly approved. P5 browser coverage is now complete for the exercised
personas and create/edit flow. Remaining release verification debt is tracked
as `TD-PA-001`, `TD-PA-002`, and the delete-route issue `TD-PA-003`; none was
changed in this phase.
