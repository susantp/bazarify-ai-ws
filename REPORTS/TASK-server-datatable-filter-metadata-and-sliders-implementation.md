# Server-Driven Data Table Filter Metadata And Sliders Implementation

## Implemented
- backend live list payloads now expose server-driven table metadata alongside paginated rows for:
  - categories
  - products
  - orders
  - users
  - sliders
- vendor shared table now consumes backend-provided search/filter metadata instead of page-local filter definition arrays
- live list URL params now use backend-aligned keys such as `filter[name]`, `filter[status]`, and `filter[placed_after]`
- sliders are migrated onto the canonical `ServerDataTable` route pattern with a route-level skeleton

## Vendor Files
- `src/modules/core/domain/schemas/ServerDataTableMeta.ts`
- `src/modules/core/components/client/ServerDataTable.tsx`
- `src/modules/core/components/client/TableFilterToolbar.tsx`
- `src/modules/core/utils/searchParams.ts`
- `src/app/(auth)/categories/page.tsx`
- `src/app/(auth)/products/page.tsx`
- `src/app/(auth)/orders/page.tsx`
- `src/app/(auth)/users/page.tsx`
- `src/app/(auth)/sliders/page.tsx`
- `src/app/(auth)/sliders/loading.tsx`
- `src/modules/order.management/components/client/order/OrdersServerTable.tsx`
- `src/modules/admin/users/components/client/UsersServerTable.tsx`
- `src/modules/order.management/actions/actionGetOrders.ts`
- `src/modules/order.management/schemas/responsePayloads/OrderListPayloadSchema.ts`
- `src/modules/order.management/schemas/orderSchema.ts`
- `src/modules/auth/domain/schemas/payloads/AdminUserIndexPayloadSchema.ts`
- `src/modules/marketing/domain/slider/actions/actionGetSliders.ts`
- `src/modules/marketing/domain/slider/schemas/SliderIndexResponsePayload.ts`
- deleted the redundant slider client-index stack:
  - `src/modules/marketing/presentation/slider/components/client/IndexContent.tsx`
  - `src/modules/marketing/presentation/slider/components/client/IndexFilterCard.tsx`
  - `src/modules/marketing/presentation/slider/components/client/List.tsx`
  - `src/modules/marketing/presentation/slider/hooks/useSliderIndexPage.tsx`
- deleted the unused legacy order index hook:
  - `src/modules/order.management/hooks/order/useOrderIndex.tsx`

## Backend Files
- `Modules/Core/app/Support/ServerDataTableMeta.php`
- `Modules/ProductManagement/app/Http/Controllers/Category/CategoryController.php`
- `Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
- `Modules/OrderManagement/app/Http/Controllers/OrderController.php`
- `Modules/AuthManagement/app/Http/Controllers/AdminUserIndexController.php`
- `Modules/Marketing/app/Http/Controllers/Slider/SliderController.php`
- `Modules/AuthManagement/tests/Feature/AdminUserIndexTest.php`
- `Modules/Marketing/tests/Feature/SliderIndexTest.php`
