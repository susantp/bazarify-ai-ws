# Product Authoring P4 — Authoring Schema Contract Implementation

Status: committed and pushed on the phase branch; awaiting story-branch merge approval
Date: 2026-08-21
Backend phase branch: `product-authoring-pluggable-families/p4-authoring-schema-contract`
Base: `product-authoring-pluggable-families/main` at `236e8914b238ef1a97a7baa138f99cea133e43ee`

## Implemented

- Added immutable `ProductAuthoringFieldData` and `ProductAuthoringSchemaData`
  under `Modules/ProductManagement/app/Data/Product`.
- Added `ProductAuthoringSchemaBuilder` under
  `Modules/ProductManagement/app/Services`.
- Extended the existing authorized category authoring context with additive
  `authoringSchema` data. Product edit bootstrap receives the same context and
  schema through the existing `categoryContext` payload.
- Published schema version `product-authoring.v1` with stable request/domain
  field keys, common/family/taxonomy scopes, field types, requiredness,
  validation hints, profile identity, and category-owned taxonomy options.
- Available fields are emitted in `fields`; disabled capability-backed fields
  are omitted from renderable metadata and listed in `unavailable_fields` with
  backend-owned reasons.
- Variant SKU remains nested under the existing `variants` capability so
  historical retail profiles without a newer capability key remain compatible.
- No new product family was registered. ProductPolicy,
  VendorOnboardingReadiness, import authority, and retail persistence were not
  changed.

## Verification evidence

- Focused schema/profile/bootstrap suite: 22 tests, 82 assertions — passed.
- Full `Modules/ProductManagement/tests` suite: 121 tests, 510 assertions —
  passed.
- `composer analyse` in the FrankenPHP container — passed with no PHPStan or
  Larastan errors.
- Explicit-file containerized Pint — passed for all changed PHP files/tests.
- `git diff --check` — passed.
- Changed-file authorization audit — no `ProductPolicy` or
  `VendorOnboardingReadiness` file changed.
- The P4 plan was uploaded to the Drive `ecommerce` workstream `plans` folder:
  `https://drive.google.com/file/d/1vvzbFr0_346nMCaADQJV08QMxVTgQVd7/view?usp=drivesdk`.
- This implementation report was uploaded to the Drive `ecommerce` workstream
  `verification` folder:
  `https://drive.google.com/file/d/1jEyh8LOAwAUjDbU19ELAmrJEHQBXzICr/view?usp=drivesdk`.

## Residual scope

- The vendor dynamic renderer and client-side schema parser are P5 work; this
  phase only publishes the backend contract.
- No non-retail family is activated.
- The phase commit and push are complete; the story-branch merge remains
  pending explicit approval at the merge gate.

## Git state

- Backend commit: `8293840` (`feat(product): publish authoring schema contract`).
- Backend phase branch was pushed normally to origin.
- The phase branch is not merged into `product-authoring-pluggable-families/main`.
