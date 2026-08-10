# Validation Rule Affordance

Triage for input surfaces whose server validator enforces cross-row / cross-field / cross-entity integrity rules that the user cannot infer from field labels alone.

Related invariant: `KNOWLEDGE/INVARIANTS.md` -> `Validation Rule Affordance Parity`.

## The Rule (Symmetric Obligation)

When a validator enforces a rule that is not obvious from the field label — examples:

- "rows sharing this key must keep these columns identical",
- "variants must exhaust every attribute combination",
- "the sum of split amounts must equal the parent total",
- "status X requires field Y also transitioning" —

the input surface that produces that payload must surface the rule AT THE POINT OF ACTION: inline, visible without a click, placed between the data entry controls and the submit button. Not only in a help page, a tooltip, or the downloadable template.

## Rationale

A rule enforced only at validation time is a rule the user discovers by failing. Discovery-by-failure is acceptable for typos and malformed values; it is NOT acceptable for business rules about how rows/fields relate to each other because the user has no field-level signal telling them to look. "The user should read the template description" is not a substitute — users treat the sample CSV as data, not documentation.

## Canonical Placement For Bulk / Multi-Row Surfaces

1. **Prominent callout** (amber / warning variant) directly above the file/row inputs, stating the rule in one sentence.
2. **Affected columns** listed explicitly as chips or mono-spaced tokens so the user can grep their own payload.
3. **"What differs" list** when the rule partitions fields (product-level vs variant-level, header-level vs line-item-level, parent vs child). Both halves of the constraint must be visible.
4. **Reference tab / section** directly below with the rule restated in longer form, for users who want the full contract.

## Diagnostic Signature

User reports a validation error whose message names a field they DID fill ("Rows sharing the same import_key must keep product-level fields identical", "Variant attributes must include a value for `colors`", "Split amounts do not sum to total"), AND the input surface contains no visible text mentioning that rule before submission.

Fix is UI-only — surface the rule; do not relax the validator.

## Anti-Pattern

"The backend already returns a helpful error message" — true but irrelevant. A rule that is only discoverable via the error channel burns one user's upload/batch/attempt to teach them something the input surface could have shown for free.

## Composes With

- `KNOWLEDGE/INVARIANTS.md` -> `Navigation Information Architecture` — where the surface lives.
- `KNOWLEDGE/INVARIANTS.md` -> `User-Visible Atomicity` — what happens when validation fails.

Together they form the fail-closed AND fail-informed user contract.
