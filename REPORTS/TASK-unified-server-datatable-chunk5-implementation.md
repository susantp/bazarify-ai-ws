# Unified Server-Driven Data Table Chunk 5 Implementation

## Scope
- users list contract normalization
- `/users` migration to the canonical server-driven table

## Changes
- Normalized backend `/auth/admin/users` list authority in `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/AdminUserIndexController.php`:
  - uses Spatie Query Builder
  - uses simple pagination instead of capped array return
  - preserves super-admin-only access
  - exposes only practical filters backed by the real user/store model:
    - `name` (search across name/email/phone)
    - `role`
    - `has_store`
    - `store_status`
- Extended `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/tests/Feature/AdminUserIndexTest.php`:
  - updated assertions for paginated payload shape
  - added focused pagination coverage
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/schemas/payloads/AdminUserIndexPayloadSchema.ts`:
  - `users` now parses as a paginated payload instead of a raw array
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/auth-actions.ts`:
  - now forwards page params as well as Query Builder-compatible filters
- Migrated `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/page.tsx`:
  - server page reads URL state
  - fetches paginated users on the server
  - passes rows, filters, and pagination into the shared server-driven table path
- Replaced the page-specific client table with `/Users/apache/techbizz/bazzarify-vendor/src/modules/admin/users/components/client/UsersServerTable.tsx`.

## Result
- `/users` now follows the same server-driven table pattern as categories, products, and orders.
- The admin users surface no longer relies on a page-specific client-only table controller.
