# Task Note

## Title
Deferred `/users` to `consumers` rename

## Status
Deferred

## Reason
- In the current admin sidebar, `/users` and `/vendors` represent different actor sets.
- `/users` appears to represent non-vendor end users rather than vendors.
- Renaming that surface to `consumers` is likely the clearer product term, but it should be handled as its own slice so it does not mix route/naming churn into Chunk 6 visibility work.

## Follow-Up Intent
- Revisit after Chunk 6 visibility work is stable.
- If confirmed in code and backend contract, rename the admin surface from `users` to `consumers` consistently across:
  - sidebar/navigation labels
  - route ownership
  - module naming
  - report/memory references that treat the actor set as consumers rather than generic users
