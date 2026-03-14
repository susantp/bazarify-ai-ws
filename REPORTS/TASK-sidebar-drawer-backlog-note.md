# Task Note

## Title
Deferred sidebar drawer behavior refinement

## Status
Deferred

## Observation
- The current expanded sidebar can push the main content area and contribute to horizontal overflow pressure when wide admin tables are visible.
- The better UX direction is to avoid page-width shifting when expanding the sidebar.

## Preferred Direction
- Rework expanded sidebar behavior toward an overlay/drawer pattern rather than layout-push behavior.
- Use the existing shadcn drawer/sheet-style capability if it fits the current sidebar system cleanly.
- Keep the main content width stable while the sidebar expands.

## Reason For Deferral
- This is a broader layout/navigation behavior change.
- It should not be mixed into the current onboarding/admin-visibility slice.

## Follow-Up Intent
- Revisit as a dedicated layout UX task after the current store-onboarding/admin-visibility work is committed cleanly.
