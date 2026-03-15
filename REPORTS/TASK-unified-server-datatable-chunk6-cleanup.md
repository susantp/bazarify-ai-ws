# Unified Server-Driven Data Table Chunk 6 Cleanup

## Cleanup
- Removed truly unused table artifacts from the vendor repo:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/CoreDataTable.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/domain/schemas/DynamicTableProps.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/components/client/order/Index.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Index.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/category/Index.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/user/Index.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/categories/create/page.tsx` was removed because it was not in use and was only keeping the last legacy table path alive.
- Removed the last legacy client-fetch table path:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DataTable.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/hooks/useDataTableController.ts`
- Removed obsolete supporting type declarations from:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/index.d.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/index.d.ts`
- Kept `DynamicTable` because it remains the render primitive under `ServerDataTable` and is still used outside this rollout.

## Final UI Polish In This Slice
- Shared button interaction feedback was strengthened in `/Users/apache/techbizz/bazzarify-vendor/src/components/ui/button.tsx`:
  - visible pressed state
  - better shadow/active transition
- Shared table controls and date trigger now inherit clearer interaction feedback in:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/ServerDataTable.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/TableFilterToolbar.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DateRangeFilter.tsx`
