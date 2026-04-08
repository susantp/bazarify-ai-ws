# Task: Mobile Product Detail Variant Availability Completion Implementation

Date: 2026-04-09

## Backend
- Updated `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/app/Services/ProductService.php` so consumer product detail now selects:
  - `Variant::COL_STOCK`
  - `Variant::COL_AVAILABLE`
  - `Variant::ATTR_AVAILABLE_TO_SELL`
- Added focused backend coverage in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Consumer/tests/Feature/Http/Controllers/Product/ProductShowVariantAvailabilityTest.php`

## Consumer
- Tightened `/Users/apache/techbizz/bazzarify-consumer/src/modules/product/schemas/VariantSchema.ts` so `available_to_sell` is required on product-detail variants.
- Left the proxy route shape unchanged because it already validates and forwards the upstream detail envelope.

## Expo App
- Tightened `/Users/apache/techbizz/bazzarify-app/modules/product/schemas/VariantSchema.ts` so `available_to_sell` is required.
- Updated `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductPriceComponent.tsx` to treat the selected variant availability signal as canonical when choosing label/tone.
- Updated `/Users/apache/techbizz/bazzarify-app/modules/product/components/ProductVariantSelector.tsx` to remove the optional-field fallback from variant disablement.
- Updated `/Users/apache/techbizz/bazzarify-app/modules/product/hooks/useProductScreen.tsx` to remove the optional-field fallback from selected variant availability state.

## Scope Control
- No product-list, search, cart, or checkout inventory behavior was changed here.
- No route shape, navigation flow, or auth ownership was changed here.
