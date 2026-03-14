# Task Report

## Title
Store onboarding rollout chunk 4 plan

## Planned Implementation
1. Backend
- Enrich the vendor user payload with store category readiness data.
- Keep the payload additive and low-risk.

2. Vendor session/domain
- Extend the session store schema with readiness fields.
- Add remediation-path helpers alongside the existing store-required helpers.

3. Vendor routing
- Update the store guard so:
  - no store redirects to `/store-required`
  - zero-category store redirects to remediation
- Add a remediation route with clear incomplete-setup messaging.
- Update `store-required` and `store-created` to respect the new readiness state.

## Verification Strategy
- Vendor:
  - `bunx tsc --noEmit`
  - targeted ESLint on touched files
  - browser verification with the seeded personas
- Behavior:
  - `vendor_no_store` visiting `/products/create` -> `/store-required`
  - `vendor_with_store_no_categories` visiting `/products/create` -> remediation route
  - `vendor_with_store_with_categories` visiting `/products/create` stays on product authoring route
  - zero-category store does not remain on `/store-created`

## Guardrails
- Do not weaken the existing no-store flow.
- Do not make readiness depend on onboarding-set tables directly.
- Continue to use `store_categories` as the runtime authority.
