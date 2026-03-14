# Task Report

## Title
Admin user access roadmap chunk 4 detail surface split

## Phase
Implementation

## Changes
- Added a dedicated backend super-admin-only user detail endpoint under the admin user namespace.
- Kept generic self-view user behavior separate instead of stretching the existing generic user-show route.
- Added focused backend tests for:
  - super-admin success
  - vendor/store detail inclusion
  - admin forbidden
- Added a read-only vendor detail route for the current surface:
  - `/consumers/[uuid]`
- Added a row-level `View` action from the current summary table into the detail route.
- Added a dedicated admin user detail schema and read-only detail view component.

## Files
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/AdminUserShowController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/routes/api.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/tests/Feature/AdminUserShowTest.php`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/auth-actions.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/routes/user.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/schemas/payloads/AdminUserDetailPayloadSchema.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/admin/users/components/client/UsersVisibilityTable.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/admin/users/components/server/UserDetailView.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/consumers/[uuid]/page.tsx`
