# Product Authoring P4 — Authoring Schema Contract Plan

Status: implementation committed and pushed; awaiting story-branch merge approval
Date: 2026-08-21

## Scope

P4 adds a versioned, serializable backend authoring-schema contract to the
existing authorized category authoring context. It does not activate a new
product family, change retail validation, or move category/type authority to
the client.

## Contract decisions

- `store_categories` and the existing category/profile resolver remain the
  authorization and profile authorities.
- The schema is emitted from the resolved category profile and the same
  category taxonomy data already used by the authoring bootstrap.
- Schema version `product-authoring.v1` is explicit so a client can reject an
  unknown version rather than guessing its meaning.
- Field keys are stable domain/request keys. The API never emits executable
  component names or arbitrary frontend instructions.
- `fields` contains only available fields. `unavailable_fields` contains the
  disabled capability-backed fields and the backend reason; clients must not
  render or submit those fields.
- Common fields remain present for every supported family. Retail family fields
  are capability-gated. Category specifications and variant attributes are
  supplied as taxonomy metadata from the authorized category context.
- Variant SKU remains a nested variant field under the existing `variants`
  capability; P4 does not add a new capability key that would make historical
  retail profiles incomplete.
- The existing retail envelope and payload remain compatible; the schema is
  additive to category authoring context and product edit bootstrap payloads.

## Planned implementation

- Add colocated immutable field/schema data objects under
  `Modules/ProductManagement/app/Data/Product`.
- Add `ProductAuthoringSchemaBuilder` under
  `Modules/ProductManagement/app/Services` and call it from the existing
  `CategoryAuthoringContextBuilder` after one profile resolution.
- Add contract tests for version, stable keys, requiredness, taxonomy metadata,
  disabled capability reasons, and edit/bootstrap parity.
- Keep unsupported profile types rejected at the existing resolver boundary.

## Exit evidence

The phase passed focused ProductManagement tests, the broader ProductManagement
regression suite, PHPStan/Larastan, containerized Pint, `git diff --check`, and
an explicit check that ProductPolicy and VendorOnboardingReadiness were not
changed. Backend commit `8293840` was pushed to the phase branch. The phase is
not merged into the story branch until separately approved.
