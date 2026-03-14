# Task Report

## Title
Admin user access roadmap chunk 3 query-shaped list surface

## Phase
Plan

## Implementation Plan
1. Replace the current broad admin user list row shape with a dedicated summary contract.
2. Keep backend filtering support for `role`, `has_store`, and `store_status`.
3. Update vendor schema parsing to match the new summary contract.
4. Make the `Consumers` page use a consumer-scoped table:
   - search-first
   - no store-onboarding columns
   - no store-centric filter controls
5. Verify with focused backend tests, vendor type checks, and one runtime pass for the page render.

## Non-Goals
- no role backfill for legacy users
- no all-users page
- no consumer/vendor detail routes
