# Unified Server-Driven Data Table Chunk 3 Implementation

## Scope
- products migration
- shared shell refinement driven by real rollout feedback

## Changes
- Refined `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/ServerDataTable.tsx`:
  - pagination controls now render in the top-right header area and again at the bottom
  - filters are now draft-first and only apply on explicit submit
  - row actions are now template-driven in the client shell instead of passing render functions from server pages
- Refined `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/TableFilterToolbar.tsx`:
  - added explicit submit labeling for the shared filter action
  - kept per-filter clear without immediate navigation
- Migrated `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/page.tsx` to the server-driven shell.
- Added `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/loading.tsx` for route-level skeleton feedback.
- Extended backend product index filtering in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`:
  - `sku`
  - `status`

## Result
- Products now use the same canonical server-driven list pattern as categories.
- The shared table shell behavior is closer to the intended admin/vendor UX:
  - compose filters first
  - submit once
  - keep pagination visible at both top and bottom
