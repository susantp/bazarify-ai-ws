# Vendor Navigation And Order Schema Fix

## Analysis
- Vendor order listing was crashing at module evaluation because `OrderListItemSchema` used `zod` `.extend(z.object(...))` instead of passing a plain object to `.extend(...)`.
- The new category create page had a strong page-level back action, but comparable non-list pages in categories, products, orders, and sliders were inconsistent.
- The inconsistency was structural, not just cosmetic: some pages already used `PageContainer`, some embedded their own headers, and some had no explicit return path at all.

## Implementation
- Fixed `/Users/apache/techbizz/bazzarify-vendor/src/modules/order.management/schemas/orderSchema.ts` so `OrderListItemSchema` extends with a plain object.
- Added shared back action component:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/BackLinkButton.tsx`
- Applied explicit back-to-list actions to:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/categories/create/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/categories/[slug]/view/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/categories/[slug]/edit/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Create.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/components/client/product/Edit.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/view/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/orders/[uuid]/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/sliders/create/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/sliders/[uuid]/edit/page.tsx`

## Verification
- `bunx next typegen .` passed in `/Users/apache/techbizz/bazzarify-vendor`
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`
- targeted ESLint passed on the touched files, with only the existing `baseline-browser-mapping` warning

## Cleanup
- Left slider delete flow unchanged because it is currently modal/back-stack based rather than a normal page-with-header surface.
