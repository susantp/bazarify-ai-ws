# Task Report

## Title
Store onboarding rollout chunk 6 admin visibility and reusable grid

## Phase
Analysis

## Problem Statement
Superadmin now has onboarding-set management, but still lacks operational visibility from the existing `/users` screen into which users have stores, whether those stores are product-authoring ready, and which accounts are stranded in onboarding-related states. The current `/users` implementation also does not look like a strong reusable admin-grid foundation for this slice.

## Confirmed Facts
- The current admin users route is `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/page.tsx`.
- That page delegates to `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/user/Index.tsx`, which is already a smell because user admin lives under the product-management module.
- The current page title is `Manage Products`, not a user/admin-specific label.
- The current users list uses `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DataTable.tsx`, which is a simpler generic table and not the newer dynamic-table path.
- Existing reusable table primitives already exist:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/DynamicTable.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/hooks/useDataTableController.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/domain/schemas/TableFilters.ts`
- The current generic `DataTable` filter API is weak:
  - it only renders one value per filter option entry
  - it is not designed for richer admin filter sets such as `has_store`, `store_readiness`, or onboarding status
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/auth-actions.ts` currently returns `response.user` from `actionGetUsers`, which does not match a real paginated/array users-admin grid shape.
- The current users table columns are generic identity fields only and do not expose store/onboarding status.

## Architectural Reading
- Chunk 6 should not add yet another one-off admin table.
- The right direction is to strengthen or adopt the existing reusable table/controller path and apply it first to `/users`.
- Admin visibility should distinguish at least:
  - user has store / no store
  - store exists but product authoring not ready
  - store exists and product authoring ready
- This slice should stay visibility-oriented and not mutate onboarding defaults or per-store assignments.

## Risks
- Replacing the `/users` table carelessly could regress existing listing behavior.
- Extending the reusable grid too far in one pass could turn this chunk into an uncontrolled table-framework rewrite.
- If backend users payload does not already expose store readiness cleanly, the slice may need a small backend contract extension rather than frontend-only filtering.

## Recommended Direction
- Re-anchor `/users` into an admin-oriented module boundary instead of product-management ownership.
- Use the reusable table/controller path already present in `modules/core` instead of expanding the ad hoc `DataTable`.
- Add only the filter and column capabilities needed for current admin visibility:
  - store presence
  - onboarding/product-authoring readiness
  - optional store type if already available in user payload
- Keep delete/edit/view actions unchanged unless the visibility slice directly requires adjustment.
