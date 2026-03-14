# Task Report

## Title
Consumer role remediation roadmap chunk 2 forward assignment fix

## Phase
Plan

## Implementation Plan
1. Update the backend credential registration path to assign `consumer` after user creation.
2. Ensure the canonical role exists before assignment in the registration path.
3. Add a focused backend registration feature test that asserts:
   - registration succeeds
   - the created user has the `consumer` role
   - no unintended role assignment occurs
4. Verify with a focused backend test run and backend worker reload.

## Non-Goals
- no legacy user backfill in this chunk
- no admin/UI changes
- no change to vendor signup role assignment
