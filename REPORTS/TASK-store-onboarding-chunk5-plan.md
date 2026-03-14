# Task Report

## Title
Store onboarding rollout chunk 5 plan

## Planned Implementation
1. Backend
- Add admin-focused onboarding-set read/update endpoints scoped by store type.
- Reuse the existing onboarding-set models; do not create a second authority.
- Keep normal semantics:
  - one active set per store type
  - edits affect future stores only

2. Vendor admin UI
- Add a superadmin-only onboarding management page.
- Show store types, current onboarding categories, and edit controls.
- Include explicit copy that this affects future stores only.

3. Verification
- `bunx tsc --noEmit`
- targeted ESLint
- backend container verification for the new endpoints
- runtime verification of admin category updates in the vendor UI

## Guardrails
- Do not collapse per-store category sync and onboarding-set management into one screen.
- Do not auto-apply onboarding-set edits to existing stores.
- Keep the implementation additive to the current onboarding foundation.
