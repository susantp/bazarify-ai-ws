# Problem Statement
Implement a display policy for multi-error validation feedback so toasts stay concise and forms show actionable inline errors where possible.

## Confirmed Facts
- Existing forms in mobile guest auth and vendor guest flows already expose `setError`.
- Product hooks in vendor are a clear example of noisy validation-to-toast loops.

## Assumptions
- A small set of representative flows is enough for the first implementation.
- The display formatter can be duplicated per repo boundary if that keeps changes local and low-risk.

## Root Cause Analysis
Validation data lacks a shared presentation model.

## Affected Modules
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/register.tsx`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/hooks/useVendorRegistration.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`

## Solution Strategy
- Add `validationFeedback` helpers to mobile and vendor.
- Parse local or remote validation payloads into:
  - `summary`
  - `fieldErrors`
- Use `setError` for mobile guest auth forms and vendor guest registration/login forms.
- Collapse vendor product validation loops from many toasts into one summary toast.

## Side Effects
- Touched forms may now show inline server-field errors instead of only a toast.
- Product validation on vendor will become less noisy.

## Verification Steps
- `bunx tsc --noEmit` in mobile and vendor
- targeted grep or review for touched files if mobile baseline noise remains
