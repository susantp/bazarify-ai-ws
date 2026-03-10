# Vendor Product Route Identity Plan

## Problem Statement
- Remove the remaining UUID-vs-slug naming mismatch in vendor product routing without rewriting the generic routing layer.

## Confirmed Facts
- Product edit/show API and route config are UUID-based.
- Product pages and generic page-param typing still present those params as `slug`.
- Shared data-table navigation still contains product-specific conditional logic because the generic entity abstraction is too loose.

## Assumptions
- This task should stay vendor-local and should not change backend behavior.

## Root Cause Analysis
- The system currently knows products are UUID-routed, but the code still describes them as slug-routed in several high-visibility places.
- That mismatch hurts maintainability more than runtime correctness, so the fix should optimize clarity and future safety.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`

## Solution Strategy
1. Rename product route segment from `[slug]` to `[uuid]`.
2. Update product route pages to read/write `uuid` consistently.
3. Add a clearer shared entity-route identifier helper so table navigation does not casually mix slug and UUID semantics.
4. Narrow shared page-param typing so product pages are not forced through `slug` naming.

## Side Effects
- Product route file paths will change.
- Shared navigation helpers will become more explicit about identifier ownership.

## Verification Steps
- `bunx tsc --noEmit`
- targeted ESLint on touched vendor route/core/product files
- re-read final routes and navigation helpers for identifier consistency
