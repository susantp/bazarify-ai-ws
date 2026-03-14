# Task Report

## Title
Consumer role remediation roadmap chunk 3 legacy backfill tool

## Phase
Plan

## Implementation Plan
1. Add a backend command to backfill `consumer` to eligible legacy users.
2. Eligible users:
   - have no roles
   - have no store
3. Skipped users:
   - have no roles
   - have a store
4. Add `--dry-run` support so writes can be previewed safely.
5. Add focused command tests for:
   - dry-run leaves data unchanged
   - real run assigns `consumer` only to eligible users
   - skipped users remain untouched
6. Verify with focused backend tests and `octane:reload`.

## Non-Goals
- no UI changes
- no mutation of users that already have any role
- no automatic handling of ambiguous roleless users with stores
