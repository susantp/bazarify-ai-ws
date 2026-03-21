# Slider Soft-Delete Semantics Follow-up

## Analysis
- Slider delete backend behavior is soft delete, not force delete:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Marketing/database/migrations/2025_11_10_221808_create_sliders_table.php` uses `softDeletes()`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Marketing/app/Http/Controllers/Slider/SliderController.php` calls `$slider->delete()`
- The vendor slider delete route still used hard-delete language (`Delete`, `Are you sure?`) and relied on `router.back()` rather than a deterministic list return.

## Implementation
- Updated `/Users/apache/techbizz/bazzarify-vendor/src/modules/marketing/presentation/slider/components/client/SliderDeleteScreen.tsx` to:
  - say `Move Slider To Trash`
  - explain the action is soft delete
  - use `Move to Trash` button text
  - navigate deterministically back to `/sliders`
  - surface toast feedback
- Removed stray console logging from `/Users/apache/techbizz/bazzarify-vendor/src/modules/marketing/domain/slider/actions/actionDeleteSlider.ts`.

## Verification
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`
- targeted ESLint passed on the touched slider-delete files, with only the existing `baseline-browser-mapping` warning

## Governance
- Added a global rule: when a model is soft deleted, UI/product wording must reflect reversible trash/archive semantics instead of destructive delete semantics.
