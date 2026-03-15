# Server-Driven Data Table Filter Metadata And Sliders Analysis

## Problem
- the canonical vendor server-driven list shell exists, but live pages still hardcode filter definitions locally
- this keeps Spatie Query Builder keys and vendor filter UI partially duplicated
- slider listing still sits outside the canonical `ServerDataTable` path

## Current State
- categories, products, orders, and users already render through the canonical server-driven table shell
- those pages still declare page-local filter definitions in vendor
- backend list endpoints already own practical filter authority through Spatie Query Builder or equivalent paginated list contracts
- slider index is still driven by a client hook and `DynamicTable`, not the canonical server-driven page pattern

## Main Gaps
- backend does not yet expose filter metadata for the reusable table to render directly
- vendor reusable table still depends on locally authored filter definitions
- sliders are not migrated onto the shared server-driven list path

## Direction
- add backend-owned filter metadata to live list payloads without breaking row or pagination contracts
- keep backend as filter-key authority and let vendor map returned metadata into the shared table renderer
- migrate sliders onto the same server-driven list pattern as categories, products, orders, and users

## Expected Outcome
- one reusable server-driven list pattern for categories, products, orders, users, and sliders
- one backend-owned filter-definition source for supported keys/options
- less vendor-side duplication and lower filter drift risk
