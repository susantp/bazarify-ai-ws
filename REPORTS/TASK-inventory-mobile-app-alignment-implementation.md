# Inventory Mobile App Alignment Implementation

## Backend
- `Modules/ProductManagement/app/Models/Variant.php`
  - now exposes computed `available_to_sell`

## Expo App
- `/Users/apache/techbizz/bazzarify-app/modules/product/schemas/VariantSchema.ts`
  - now parses `available_to_sell`
- `/Users/apache/techbizz/bazzarify-app/modules/product/hooks/useProductScreen.tsx`
  - derives selected variant sellability
- `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductPriceComponent.tsx`
  - shows availability text
- `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductVariantSelector.tsx`
  - dims unsellable variants
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
  - disables add/buy actions and shows inventory state copy
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
  - cart increment now surfaces the real stock error message
- `/Users/apache/techbizz/bazzarify-app/hooks/usePaymentScreenHook.tsx`
  - checkout now waits for the real result and shows error on failure instead of optimistic success
