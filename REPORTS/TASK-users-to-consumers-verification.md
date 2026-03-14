# Task Report

## Title
Rename admin `/users` surface to `consumers`

## Phase
Verification

## Verification Steps
- Regenerated Next route types:
  - `bunx next typegen .`
- Ran vendor TypeScript verification:
  - `bunx tsc --noEmit`
- Ran targeted ESLint on the renamed route and affected UI/navigation files.
- Audited remaining `/users` references in vendor source.

## Results
- `bunx next typegen .` completed successfully.
- `bunx tsc --noEmit` passed after type regeneration.
- Targeted ESLint produced only the existing baseline-browser-mapping warning.
- Remaining `/users` references in vendor code are intentionally out of scope for this slice:
  - backend fetch path `auth/admin/users`
  - internal component/module naming such as `UsersVisibilityTable`

## Outcome
The admin route, sidebar label, and route-driven filter navigation now consistently use `consumers`.
