# Task Report

## Title
Admin user access roadmap chunk 5 navigation and IA cleanup

## Phase
Plan

## Implementation Plan
1. Rename the current vendor/admin list route from `/consumers` to `/users`.
2. Rename the current detail route from `/consumers/[uuid]` to `/users/[uuid]`.
3. Update route constants, row links, and query navigation to the new route home.
4. Rename the sidebar entry to `Users` while keeping visibility super-admin-only.
5. Verify with type generation, typecheck, targeted lint, and browser-auth route checks.

## Non-Goals
- no backend endpoint rename
- no role/backfill remediation
- no new filters beyond the current list/detail surface
