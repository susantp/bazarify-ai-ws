# Product Authoring P5 — Vendor Dynamic Authoring Renderer Plan

## Problem statement

Backend P4 now emits a versioned `product-authoring.v1` schema from the
authorized category authoring context. The vendor portal still reads only the
older retail capability profile and therefore cannot prove that its create/edit
controls are driven by the canonical backend authoring contract.

P5 must consume the backend schema without moving product-family authority to
the browser or activating a new product family.

## Confirmed facts

- The vendor story branch is `product-authoring-pluggable-families`.
- The P5 phase branch is
  `product-authoring-pluggable-families-p5-vendor-dynamic-authoring-renderer`.
- Backend P4 emits `product-authoring.v1` under the existing authorized
  category context and product edit `categoryContext`.
- The current registered family is retail only. No non-retail family is active.
- Existing create/edit controls already preserve retail behavior through the
  category context, capability profile, and retail strategy contract.
- Category authorization remains backend-owned; the client cannot choose a
  product family by submitting a type or profile.

## Scope and acceptance criteria

1. Parse the P4 envelope payload with a strict, versioned Zod contract derived
   from the backend serializer.
2. Expose a typed authoring-schema view from the existing category bootstrap,
   not a competing category resolver.
3. Use a local finite registry of approved field types and stable field keys to
   decide which existing retail controls render.
4. Render only fields present in the backend schema. Disabled fields remain
   absent and their backend-provided reasons may be displayed as explanatory
   metadata; the browser does not invent authorization.
5. Keep product SKU visible and distinct from variant SKU.
6. Reject unknown schema versions, unsupported families, and unknown field
   types with a recoverable UI error. Never fall back silently to a retail form.
7. Preserve server-first Next.js boundaries and pass only serializable data
   across them.
8. Cover schema parsing, renderer field gating, unknown-contract failure, and
   retail create/edit behavior with focused tests.

## Solution strategy

- Add a `ProductAuthoringSchema` Zod schema under the ProductManagement
  module. Its open validation/metadata maps are intentional because those maps
  are backend-provided hints, while envelope and field identity/version/type
  remain strict.
- Extend the existing category-authoring context type and action to validate
  `authoringSchema` before returning it to the UI. The action reports a
  recoverable metadata error instead of handing malformed contract data to a
  component.
- Add pure helpers for field lookup and capability/field availability, plus a
  finite renderer registry keyed by backend field type and stable field keys.
  Backend strings select approved renderers; they never name executable
  components.
- Update create and edit surfaces to use the schema helpers for images,
  specifications, variants, customer options, and base-price controls while
  leaving their established retail components and submission path intact.
- Add an explicit contract error surface through the existing error component
  path for unknown schema/family data.

## Producer/consumer contract audit

The producer is the backend `ProductAuthoringSchemaData` serializer and the
existing category authoring context endpoint. The vendor category action is
the only consumer in this phase. Consumer and mobile do not consume the
vendor-only product-authoring bootstrap and therefore require no changes.

## Verification plan

- Bun test suite and focused renderer/schema tests.
- TypeScript checking through the repository's existing build/type tooling.
- ESLint and formatting checks using the existing scripts.
- Production build if the local environment permits it.
- `git diff --check`.
- React server/client boundary and stable-key audit for every touched TSX file.
- Browser verification on no-store, incomplete-store, ready-store, and
  multi-category personas after the phase is approved for runtime validation.

## Side effects and residual risk

- This phase activates no new family and changes no backend persistence or
  authorization rule.
- A backend deployment that predates P4 will fail the vendor contract check
  rather than silently rendering a stale retail form; deployment coordination
  is required before enabling this branch.
- Full browser verification remains an explicit phase gate and is not inferred
  from static checks.

## Approval boundary

This plan is for the P5 implementation branch only. After verification, stop at
the Verification Gate. Do not commit, push, or merge the phase until the user
gives explicit same-session approval.
