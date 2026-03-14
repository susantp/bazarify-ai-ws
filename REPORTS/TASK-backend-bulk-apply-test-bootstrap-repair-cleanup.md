# Task Report

## Title
Backend bulk apply test bootstrap repair

## Phase
Cleanup

## Cleanup Notes
- Kept the fix in shared backend test bootstrap rather than inventing a one-off per-file solution.
- Avoided forcing a case-sensitive `Tests` path into a repo that is actually using lowercase `tests` directories.
- Corrected the focused test assertion to match the actual POST success contract (`201` for apply).

## Remaining Follow-Up
- None for this bootstrap repair slice.
