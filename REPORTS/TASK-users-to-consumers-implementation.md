# Task Report

## Title
Rename admin `/users` surface to `consumers`

## Phase
Implementation

## Implemented Changes
- Moved the vendor admin page route from `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/page.tsx` to `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/consumers/page.tsx`.
- Updated the page title from `Manage Users` to `Manage Consumers`.
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/admin/users/components/client/UsersVisibilityTable.tsx` so filter navigation now pushes to `/consumers` and the empty-state copy reads `No consumers found for the current filters.`
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx` so the admin sidebar item now reads `Consumers` and targets `/consumers`.
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/routes/user.ts` so the route constant now points to `/auth/consumers`.

## Scope Control
- Left backend fetch contracts unchanged (`auth/admin/users`) because this slice is a semantic admin-surface rename, not a backend API rename.
- Left internal module/component folder names unchanged to avoid unnecessary churn in the same slice.
