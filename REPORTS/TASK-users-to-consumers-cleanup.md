# Task Report

## Title
Rename admin `/users` surface to `consumers`

## Phase
Cleanup

## Cleanup Notes
- Kept this rename bounded to route ownership and visible admin wording.
- Avoided mixing backend endpoint renames or broad module-folder churn into the same slice.
- Left route-home cleanup for onboarding management and sidebar drawer behavior as separate deferred follow-up work.
