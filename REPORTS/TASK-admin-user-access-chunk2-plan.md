# Task Report

## Title
Admin user access roadmap chunk 2 backend authorization tightening

## Phase
Plan

## Implementation Plan
1. Tighten the backend `admin/users` index so only `super-admin` can access it.
2. Add a backend `role` filter to the summary list contract.
3. Add focused backend tests for:
   - `super-admin` success
   - `admin` forbidden
   - `vendor` forbidden
   - role-filtered consumer results
4. Update the vendor `Consumers` page to always request `role=consumer`.
5. Align sidebar visibility so `Consumers` is not exposed on the vendor shell.
6. Verify with backend container tests plus vendor type/lint checks.

## Non-Goals
- no user detail pages in this chunk
- no broad admin parity decision beyond the accepted reduced-by-default policy
- no backend entity rename away from canonical `users`
