# Global Field Validation Wiring Rule

## Rule
- When backend or upstream transport returns field-keyed validation errors, intermediary layers and UI surfaces must preserve that structure and render actionable inline feedback.
- Do not collapse field-keyed validation into a toast-only or summary-only message if the user is expected to correct a form.

## Required Behavior
- API/BFF/server-action layers must preserve the validation error map.
- Form surfaces must bind those errors to:
  - field-level messaging where practical
  - section-level visual feedback where multiple nested fields are involved
  - a short summary/banner only as secondary context
- When a user repairs a field, the corresponding field or section error must clear at that input boundary instead of remaining visible until the next submit.

## Why
- Flattening to one string destroys user actionability.
- The contract becomes less useful as it crosses layers.
- Repeated “Please fix the highlighted fields” messaging without actual highlights is a systemic failure pattern, not a local bug.

## Scope
- This is a global cross-repo rule.
- Apply it gradually to existing forms during active work when those forms already expose the failure.
- Do not wait for each surface to fail again before preserving structured validation.
