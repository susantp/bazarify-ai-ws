# Numeric Input Boundary Rule

## Rule
- User-entered numeric form values may remain strings at the input/form-state boundary.
- This includes integer-like and decimal-like inputs.
- This allowance exists for editing ergonomics, not as a general domain-model rule.

## Scope
- Allowed:
  - form state
  - input components
  - transport payloads for user-entered numeric fields when the backend contract accepts string-form input
- Not allowed:
  - domain logic
  - aggregate calculations
  - persistence models
  - authorization or business-rule comparisons

## Required Boundaries
- Frontend computed boundary:
  - when the UI needs computation, comparison, or derived behavior, normalize explicitly through shared helpers
- Backend request boundary:
  - validate and normalize again before business logic and persistence

## Guardrails
- Do not compare raw form strings for business meaning.
- Do not use ad hoc `Number(...)` or `parseFloat(...)` throughout the codebase.
- Use shared helpers per numeric domain, for example:
  - price
  - quantity
  - stock
  - percentage
- Keep empty, invalid, and zero distinct during parsing.
- Treat money/price normalization as a stricter case than generic numeric coercion.

## Reason
- Early coercion breaks partial-entry UX.
- Late coercion everywhere creates string-leak bugs.
- Boundary-based normalization is the safer middle ground.
