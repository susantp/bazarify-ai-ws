# Task Report

## Title
Store onboarding rollout chunk 5 analysis

## Problem Statement
The onboarding set foundation exists, but superadmin still has no dedicated management surface for store-type-scoped onboarding sets. Current admin capability only supports direct per-store category sync on the backend, which is not the same as managing the future-store onboarding defaults.

## Confirmed Facts
- Backend currently exposes:
  - store type options for vendor onboarding
  - per-store category read/sync endpoints
- Backend does not yet expose an admin CRUD surface for onboarding sets per store type.
- Vendor app currently has no onboarding-set admin screen.
- The roadmap requires:
  - one active onboarding set per store type
  - category preview in the set
  - explicit future-stores-only semantics

## Current System Constraint
- We should not build a parallel admin model outside the onboarding-set tables already introduced in Chunks 1 and 2.
- Runtime authority must remain `store_categories`; admin onboarding-set management is only about future store defaults.

## Solution Direction
- Add backend admin endpoints for:
  - listing store types with their onboarding set
  - updating category membership of the onboarding set for a store type
  - keeping one active set per store type explicit in the admin surface
- Add a vendor admin page that lets superadmin:
  - inspect each store type
  - preview current onboarding categories
  - edit category membership
  - understand that changes affect future stores only

## Side Effects To Verify
- Existing vendor onboarding still reads the active set correctly.
- Existing store-category per-store sync behavior remains separate.
- Admin edits do not mutate existing stores automatically.
