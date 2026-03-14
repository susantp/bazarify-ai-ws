# Task Report

## Title
Admin onboarding IA and UI compaction cleanup

## Phase
Plan

## Planned Steps
1. Move the onboarding management page from `/vendors/onboarding` to `/settings/store-onboarding`.
2. Update the admin sidebar label/path so the entry reflects a configuration surface rather than vendor listing.
3. Refactor onboarding category selection to a compact searchable selector using existing `shadcn` primitives.
4. Keep selected-category summary visible, but make it count-first and scanable rather than rendering every category as a primary wall of content.
5. Verify route generation, TypeScript, and targeted lint after the route move and UI refactor.

## Constraints
- Keep backend contracts and onboarding behavior unchanged.
- Keep this slice focused on information architecture and UI compaction, not a larger admin redesign.
