# Task Report

## Title
Admin user access roadmap chunk 3 query-shaped list surface

## Phase
Analysis

## Problem Statement
The `Consumers` page is now properly authorization-scoped, but the actual list surface still reflects the earlier mixed-role/store-readiness use case. It requests a heavier list contract than needed and renders store-oriented columns and filters that do not fit a consumer-scoped scanning workflow.

## Confirmed Facts
- The backend admin user index still returns broad summary rows with nested store payload fields that are not needed for the current consumer list surface.
- The `Consumers` table still exposes `has_store` and `store_status` filters plus store/category columns.
- The current empty-state problem for the super-admin persona is caused by missing explicit `consumer` role data, not by the table filters.
- Chunk 4 is still responsible for detail pages, so this chunk should not introduce drill-down surfaces.

## Recommended Direction
- Slim the backend list contract to a stable summary shape:
  - actor identity
  - role labels
  - minimal capability summary fields
- Keep role/store/status filters available at the backend contract level.
- Make the current `Consumers` page use only filters and columns that fit consumer scanning.
- Leave legacy role backfill and all-users/vendor detail work for later slices.
