# Inventory Mobile App Alignment Plan

1. Expose variant `available_to_sell` in the backend payload.
2. Extend the Expo variant schema to consume it.
3. Update product detail hooks/components to:
   - show inventory state
   - disable unsellable actions
4. Update cart and checkout flows to surface real inventory failures.
5. Remove optimistic order-success UI in COD checkout.
