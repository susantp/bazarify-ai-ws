# Task Note

## Title
Deferred admin onboarding information architecture and UI compaction cleanup

## Status
Deferred

## Observations
- The onboarding management screen is currently mounted at `/vendors/onboarding`, which is not a strong semantic home because that route space should remain focused on vendor entities and vendor listing concerns.
- The onboarding management UI currently renders long category membership lists too expansively, which weakens scanability and makes the screen feel heavier than it needs to be.

## Preferred Direction
- Move onboarding default-set management into a clearer superadmin/settings route ownership space such as:
  - `/admin/store-onboarding`
  - `/settings/store-onboarding`
- Keep vendor-listing concerns and onboarding-configuration concerns separate in sidebar information architecture.
- Rework category presentation toward a more compact interaction model using existing `shadcn` building blocks:
  - searchable multi-select
  - collapsible summary with count chips
  - paginated or virtualized member list only if the category volume genuinely requires it
- Prefer compact scan-first admin UX over long always-expanded category dumps.
- This component preference is vendor-repo scoped and should not be generalized to the rest of the ecosystem.

## Reason For Deferral
- The current onboarding rollout is already complete through Chunk 7.
- Route ownership cleanup and category-management UX compaction are follow-up IA/UI tasks and should not be mixed into the rollout history retroactively.

## Follow-Up Intent
- Revisit as a dedicated admin IA/UI cleanup task.
- Pull the route move and category compaction into the same task so the screen is re-homed and reshaped together instead of patching one without the other.
