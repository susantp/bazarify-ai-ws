# Product Authoring Edit Hydration Numeric Normalization

## Problem
- Product edit submit still failed after the global numeric-input rule was documented.
- Error: `Invalid input: expected string, received number`
- The failing field was variant `stock` during edit flow.

## Root Cause
- Existing variant data coming from backend edit bootstrap was copied into vendor form state with numeric `stock` and `price`.
- Product authoring form schemas intentionally treat user-entered numeric input as string-form at the input boundary.
- Create flow already behaved that way through direct input editing; edit hydration was the inconsistent path.

## Fix
- Normalize edit/bootstrap numeric values back to string-form before they enter form state:
  - product `base_price`
  - variant `stock`
  - variant `price`

## Rule Reinforced
- Server-hydrated edit/bootstrap payloads must obey the same input-boundary contract as live user input.
- Input-boundary normalization is not only for event handlers; it also applies when preloading form state from backend payloads.
