# Active Task

## Title
Product admin store filter + status-filter Postgres partial-LIKE regression fix

## Status
Completed

## Scope
- Extend the shared product list surface with an admin-only async `filter[store_uuid]` picker keyed to `Vendor Name - Store Name`, reusing `/products` on the admin host rather than forking a parallel page
- Extend the core server-data-table meta schema with an `async-select` discriminated-union branch and a reusable `AsyncFilterSelect` picker component
- Strip `filter[store_uuid]` from vendor product-index requests and short-circuit the admin-gated callback filter on the backend
- Serve admin store options from `GET /product-management/products/store-options` (auth + admin-gated), searchable on vendor/store name, slug, email, phone
- Widen `requireVendorStoreGuard` to let `admin` / `super-admin` through without the vendor-store redirect so the existing product pages are reachable on the admin host
- Fix the pre-existing Postgres crash where `Product::COL_STATUS` was registered as a bare Spatie filter (defaulting to partial/LIKE) against an integer enum column; convert to `AllowedFilter::exact` and add a regression test

## Reports
- `REPORTS/TASK-product-admin-store-filter.md`
