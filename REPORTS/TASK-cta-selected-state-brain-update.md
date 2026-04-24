# Problem Statement

The vendor dashboard period toggle (`Last 7d`, `Last 30d`, `Last 90d`) currently renders without the expected selected/background treatment. The likely cause is not a one-off missing class but an unstated cross-surface rule: primary call-to-action controls should use the primary CTA tier, while selected/toggled controls should use the selected-state tier. That rule is not explicit enough in the brain today, so future tasks can drift.

# Confirmed Facts

- The dashboard period control lives in `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/client/DashboardPeriodToggle.tsx`.
- That component currently renders `ToggleGroup` with `variant="outline"`, so the selected state is delegated to the primitive’s default variant rather than an explicit selected-state semantic.
- `MEMORY/invariants.md` already contains an active-state color rule under `Navigation Information Architecture`, but it is limited to navigation/chrome semantics and does not state how CTA vs selected interactive controls should be styled.
- Existing vendor work already normalized several object-action CTAs to `bg-primary`, which means the product direction is consistent with the user’s stated rule.

# Assumptions

- The desired rule is cross-surface and not dashboard-specific.
- “Selected” refers to persistent chosen/toggled/filter-chip states and should use the selected semantic tier instead of the primary CTA tier.
- This task is limited to brain persistence, not sibling code changes.

# Root Cause Analysis

The brain currently captures token existence (`*-selected`) but not the usage rule that distinguishes:

- primary actions users take to progress or submit, versus
- selected/toggled states that indicate the currently active choice.

Without that distinction, future UI work can satisfy the token rule while still shipping controls that visually drift, as happened with the dashboard period toggle.

# Affected Modules

- Brain authority: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- Evidence surface: `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/client/DashboardPeriodToggle.tsx`

# Solution Strategy

- Extend the existing invariant section that already governs active-state color semantics.
- Add an explicit rule stating:
  - primary CTAs use the primary CTA tier (`bg-primary` / equivalent semantic token),
  - persistent selected/toggled states use the selected-state tier (`*-selected` tokens),
  - outline/neutral styling is not acceptable for controls that represent the active selection when the surface already exposes selected tokens.

This keeps the rule in one authoritative place instead of creating a dashboard-only note or a parallel UI style memo.

# Side Effects

- Future agents will have a stronger authority reference when touching dashboard toggles, filter chips, segmented controls, tab-like selectors, and similar interactive states.
- The invariant raises the review bar for future UI tasks.
- The same session also patches the current dashboard toggle so the motivating gap is corrected instead of only documented.

# Verification Steps

1. Confirm the dashboard toggle implementation still uses `variant="outline"` in the inspected vendor file.
2. Confirm the new rule is added only once in `MEMORY/invariants.md`.
3. Confirm no duplicate rule body is added to `AGENTS.md` or another secondary brain file.
4. Confirm the dashboard period toggle in `bazzarify-vendor` uses selected-tier styling instead of neutral outline active-state styling.

## Addendum 2026-04-24

The follow-up implementation slice updates `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/client/DashboardPeriodToggle.tsx` directly. The fix is intentionally surface-local:

- keep the shared `ToggleGroup` primitive unchanged
- keep the existing toggle shape and behavior unchanged
- override only the dashboard item classes so the active window uses `selected` / `selected-foreground`

This preserves the current data flow and routing behavior while aligning the visible state with the persisted invariant.
