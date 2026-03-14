# Task Report

## Title
Admin user access roadmap chunk 5 navigation and IA cleanup

## Phase
Implementation

## Changes
- Moved the current platform-admin list surface from `/consumers` to `/users`.
- Moved the current detail route from `/consumers/[uuid]` to `/users/[uuid]`.
- Renamed the super-admin sidebar entry from `Consumers` to `Users`.
- Updated row actions and query navigation to the new `/users` route home.
- Kept backend canonical `users` API endpoints unchanged.

## Files
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/page.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/[uuid]/page.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/admin/users/components/client/UsersVisibilityTable.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/routes/user.ts`
