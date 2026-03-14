# Task Report

## Title
Admin user access roadmap chunk 4 detail surface split

## Phase
Plan

## Implementation Plan
1. Add backend super-admin-only user detail contract.
2. Keep backend canonical `users` authority while returning role-aware detail payload.
3. Add an admin detail route in vendor for selected rows.
4. Add a lightweight entry action from the summary table into the detail route.
5. Keep first detail slice read-only.
6. Verify with focused backend tests, vendor type checks, and runtime route access.

## Non-Goals
- no route-home rename from `consumers` back to `users` in this chunk
- no mutation actions on user detail
- no broad list redesign beyond row-to-detail navigation
