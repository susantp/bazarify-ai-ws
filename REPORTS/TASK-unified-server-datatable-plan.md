# Task Plan

## Title
Unified server-driven data table

## Goal
Create one reusable server-driven data table pattern for vendor/admin surfaces, aligned with backend Spatie Query Builder filters and paginated contracts, then migrate categories, products, orders, and users to it.

## Target Pattern
- server page reads `searchParams`
- server page calls a typed server action
- backend returns canonical paginated payload
- reusable client table renders rows and updates URL query state only
- filters are declarative and Query Builder-compatible

## Chunk 1: Foundation
Status: Completed

Scope:
- design one reusable vendor table shell for server-driven lists
- standardize:
  - filter definition shape
  - pagination metadata shape
  - search-param serialization
  - row action rendering
- choose the canonical replacement path for:
  - `DataTable`
  - `DynamicTable`
  - `CoreDataTable`

## Chunk 2: Categories
Status: Completed

Scope:
- migrate categories to the new server-driven table
- preserve existing practical filters:
  - `name`
  - `rootOnly`
  - `leafOnly`
  - `trashed`

## Chunk 3: Products
Status: Completed

Scope:
- migrate products to the new server-driven table
- add practical backend-compatible filters around:
  - `name`
  - `sku`
  - `status`
  - category
  - brand if justified

## Chunk 4: Orders
Status: Completed

## Design Direction Note
- current reusable table shell now supports:
  - server-driven URL state
  - top and bottom pagination controls
  - draft-first filters with explicit submit
- stronger future direction:
  - backend should expose filter metadata alongside rows and pagination
  - vendor should map that metadata instead of hardcoding page-local filter definitions

Scope:
- move orders from client-state-driven table control to server-driven URL/search-param control
- align filters with Spatie scopes and backend list contract
- add practical payment/status/date filters
- use reusable calendar-based date-range filtering for date inputs instead of raw text fields

## Chunk 5: Users
Status: Completed

Scope:
- upgrade backend admin users list to paginated Query Builder-compatible contract
- migrate `/users` to the same server-driven table pattern
- preserve actor and authorization rules already established

## Chunk 6: Cleanup
Status: Completed

Scope:
- remove stray redundant table implementations and page-specific filter scaffolding made obsolete by the migration
- keep only the reusable path(s) still justified by real usage
- include the final shared button-state/interaction polish slice after the migrations are complete

## Verification Strategy
- backend focused tests for any changed list contracts
- vendor:
  - `bunx next typegen .`
  - `bunx tsc --noEmit`
  - targeted ESLint
  - browser verification for migrated pages

## Constraint
- do not regress current role/store authorization while normalizing list behavior
- do not move business filtering authority into the vendor UI

## Result
- Rollout completed through cleanup.
- Canonical vendor table path is now `ServerDataTable` + `DynamicTable` render primitive.
