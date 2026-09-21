# Product Authoring Side Navigation Follow-up

Date: 2026-09-21
Status: Recorded for the next authoring UI slice

## User direction

Keep the current side-panel authoring layout cohesive while refining it. When a
step is expanded, its field dictionary should expand in that same side
division and push later steps downward instead of creating a disconnected
stack. The expanded list must remain available while the user scrolls through
the form. Clicking a field name should scroll to the matching form control and
keep that field active in the side list.

## Implementation direction

- Model the progress panel as a data-driven step tree:
  step -> fields -> target/control identity.
- Render the selected step's field dictionary in place beneath that step.
- Preserve the existing workflow step order, locked-state rules, save actions,
  and resume state.
- Keep field activation bidirectional: outline clicks focus/scroll to the form
  control, and form focus updates the active outline item.
- Derive field entries from the authoring schema and registered step
  contributions so new category fields can plug into the same navigation
  contract.

## Boundary

This is a follow-up UI composition slice. It does not change draft persistence,
backend workflow contracts, review/publication behavior, or the current
save/resume semantics.
