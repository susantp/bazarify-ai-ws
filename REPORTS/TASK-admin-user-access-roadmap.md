# Task Plan

## Title
Admin user access and detail-surface roadmap

## Objective
Reshape platform user visibility so actor scope, list/detail boundaries, and authorization fit Bazarify’s platform-admin model without exposing a global user directory to vendor actors.

## Direction
- Backend keeps canonical `users` as the cross-role entity.
- Vendor/admin UI can expose actor-scoped surfaces such as `Consumers` and `Vendors`.
- Platform-wide user visibility belongs to super-admin (and admin only if product policy allows it).
- Lists stay lightweight and filterable; richer data belongs on detail pages.

## Chunk 1: Access Matrix
Status: Completed

Scope:
- define actor-by-actor visibility rules:
  - super-admin
  - admin
  - vendor
- define list scope, detail scope, and action scope per actor

Deliverables:
- accepted access matrix note
- explicit policy for whether admin matches super-admin or is reduced

Completion Notes:
- backend remains canonical `users`
- `super-admin` is the default global user-management authority
- `vendor` is explicitly non-directory-scoped
- `admin` is intentionally left reduced by default until a later product decision grants parity

## Chunk 2: Backend Authorization Tightening
Status: Completed

Scope:
- enforce actor-based access on admin user list/detail contracts
- ensure vendor cannot access global user directory endpoints

Deliverables:
- backend policy/guard adjustments
- focused backend tests

Completion Notes:
- backend global user-directory index is now `super-admin` only
- backend summary list contract now supports role filtering
- vendor/admin `Consumers` page now requests `role=consumer`
- vendor shell no longer exposes the `Consumers` entry to lower actors, and the page redirects non-`super-admin` actors away

## Chunk 3: Query-Shaped List Surface
Status: Completed

Scope:
- keep list endpoints summary-only
- ensure filters are role-aware and optimized for scanning

Deliverables:
- lightweight admin list contract
- role/store/status filters

Completion Notes:
- backend admin user rows now use a summary-first contract instead of broad profile/store payloads
- role/store/status filters remain supported at the backend level
- the current `Consumers` surface now renders a search-first consumer review table rather than store-onboarding columns
- the current empty state remains a legacy role-data issue, not a list-contract defect

## Chunk 4: Detail Surface Split
Status: Completed

Scope:
- add drill-down detail surfaces for actor-specific inspection
- consumer detail and vendor detail can diverge structurally

Deliverables:
- consumer detail page
- vendor detail page
- on-demand loading from list navigation

Completion Notes:
- backend now exposes a dedicated super-admin-only user detail contract
- vendor summary rows now link to a read-only detail page
- the first detail slice remains route-local and read-only, without mutation actions
- detail loading stays separated from the summary list contract

## Chunk 5: Navigation And IA Cleanup
Status: Completed

Scope:
- align sidebar/navigation with platform-admin responsibilities
- keep vendor-facing operational visibility separate from platform-user management

Deliverables:
- stable admin navigation labels and ownership
- no misleading global-user surfaces for vendor actors

Completion Notes:
- the platform-admin list/detail surface now lives under `/users` instead of the too-narrow `/consumers`
- the sidebar entry is now `Users`
- vendor-facing navigation remains separate from platform-admin user management
- backend canonical `users` naming and API endpoints remain unchanged

## Progress Rule
- Execute this roadmap in chunks, not as one large rewrite.
- Each chunk should have its own analysis, plan, implementation, verification, cleanup, and commit when cleanly sliceable.
