# Task Report

## Title
Unified server-driven data table

## Phase
Analysis

## Problem Statement
Vendor/admin list surfaces are currently split across multiple table implementations and inconsistent data-loading styles:
- legacy client-side `DataTable` with local fetch/controller state
- lighter `DynamicTable` render-only table
- unused/stray `CoreDataTable`
- page-specific filter toolbars and hooks

This produces drift in pagination, filtering, route ownership, and server/client boundaries.

## Confirmed Facts
- Categories and products still use the older client-driven [DataTable.tsx](/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DataTable.tsx).
- Orders use [DynamicTable.tsx](/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DynamicTable.tsx) but remain client-driven through [useOrderIndex.tsx](/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/hooks/order/useOrderIndex.tsx).
- Users already moved closer to the desired pattern:
  - server page fetch
  - URL-backed search
  - client render wrapper
  - but the backend contract is not yet paginated and not Spatie Query Builder-based.
- Backend category and product index endpoints already use Spatie Query Builder and simple pagination:
  - [CategoryController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php)
  - [ProductController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php)
- Backend order index uses Spatie Query Builder plus simple pagination, but current vendor UI still drives it through client state:
  - [OrderController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/OrderManagement/app/Http/Controllers/OrderController.php)
- Backend admin users index is currently summary-first but not paginated and not Query Builder-based:
  - [AdminUserIndexController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/AdminUserIndexController.php)

## Architectural Direction
- Use one reusable, server-driven list pattern:
  - page search params are the list state authority
  - server page/container fetches from a server action
  - server action calls backend with Query Builder-compatible filters
  - backend returns canonical paginated envelope
  - client component only updates URL/search params and renders the table
- Keep table behavior data-driven:
  - columns
  - filter definitions
  - search placeholder
  - row actions
  - page title/empty states

## Practical Filter Direction

### Categories
- `filter[name]`
- `filter[rootOnly]`
- `filter[leafOnly]`
- `filter[trashed]`

### Products
- `filter[name]`
- `filter[sku]`
- `filter[status]`
- `filter[category_uuid]` or canonical category filter
- `filter[brand_uuid]` if backend supports or is added cleanly
- `filter[deleted_at]` / trashed state if useful

### Orders
- `filter[order_number]`
- `filter[status]`
- `filter[payment_method]`
- `filter[payment_status]` if added
- placed date filters through Query Builder scopes:
  - `filter[placed_between]`
  - `filter[placed_before]`
  - `filter[placed_after]`

### Users
- `filter[name]` as search across name/email/phone
- `filter[role]`
- `filter[has_store]`
- `filter[store_status]`
- `filter[auth_type]` if useful
- pagination and sorting need to be added to the backend contract

## Conclusion
- This should be chunked.
- Categories are the lowest-risk migration target.
- Orders and users require backend contract work, not only vendor UI refactor.
- The final cleanup should remove redundant table paths once all target surfaces are migrated.
