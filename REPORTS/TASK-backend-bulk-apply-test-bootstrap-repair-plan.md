# Task Report

## Title
Backend bulk apply test bootstrap repair

## Phase
Plan

## Planned Steps
1. Update backend Pest bootstrap to include lowercase module test globs alongside existing uppercase ones.
2. Keep the focused Vendor bulk-apply test under the module’s existing lowercase `tests` tree.
3. Name the new admin onboarding bulk-apply routes so the focused test can use `route(..., ['subdomain' => 'local-ne'])` like the rest of the suite.
4. Re-run the focused containerized test and document the outcome.

## Constraints
- Do not create a parallel test bootstrap path just for one file.
- Keep the fix compatible with the repo’s existing module layout.
