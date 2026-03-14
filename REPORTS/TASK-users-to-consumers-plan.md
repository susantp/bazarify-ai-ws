# Task Report

## Title
Rename admin `/users` surface to `consumers`

## Phase
Plan

## Planned Steps
1. Move the vendor admin page route from `/users` to `/consumers`.
2. Update sidebar navigation and route constants that still point to `/users`.
3. Update the admin page title and empty-state copy from `Users` to `Consumers`.
4. Leave backend fetch contracts unchanged in this slice.
5. Verify the renamed route renders correctly and filtering navigation keeps working under `/consumers`.

## Constraints
- Keep this scoped to route ownership and user-facing naming.
- Do not broaden this slice into backend endpoint renames or internal module-folder churn.
