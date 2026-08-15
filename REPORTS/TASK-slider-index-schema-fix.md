# Slider index schema fix

## Problem statement

The vendor slider list logged `Slider index schema validation failed` and did not reveal whether the failure came from a null payload or a nested response field.

## Confirmed facts

- `ApiResponseSchema` already allows `data.payload` to be null; a null payload would pass schema parsing and be handled by the following guard.
- The backend slider `link` column is nullable.
- Laravel `simplePaginate` can emit null `from` and `to` boundaries for an empty result page.
- The slider schema accepted an omitted link but not an explicit null, and the shared pagination schema required numeric boundaries.

## Assumptions

- The remaining slider fields match the backend's normal Eloquent serialization; the improved diagnostic will expose any additional mismatch if one exists.

## Root cause analysis

The client schema modeled only the populated pagination and optional-link branches. The action also replaced Zod's structured error with a generic message, making the actual failing path invisible.

## Affected modules

- Vendor slider schema and index action.
- Shared vendor pagination schema.

## Solution strategy

- Accept the observed nullable backend branches narrowly with `nullable()`.
- Include `z.prettifyError(parsed.error)` in one stable diagnostic marker.
- Preserve the existing envelope-null handling path.

## Side effects

- Empty slider lists now parse and render the existing empty-table state.
- Slider records without links now parse without weakening unrelated fields.

## Verification steps

- Prettier passed for the changed slider schema, pagination schema, action, and create-form files.
- Schema smoke sample passed for an empty slider page with `from: null` and `to: null`.
- The create form normalizes a nullable API `link` to an empty string at the HTML input boundary.
- `bunx tsc --noEmit --incremental false` has no errors in the changed slider files; it still reports the repository's unrelated pre-existing errors in `src/components/editor/editor-ui/image-component.tsx`, `src/components/editor/editor-ui/inline-image-component.tsx`, and `src/components/ui/calendar.tsx`.
- No backend change is required, so no Octane reload or migration run is required.
