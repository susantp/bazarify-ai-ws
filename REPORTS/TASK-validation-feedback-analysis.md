# Problem Statement
Validation feedback is currently congested because multiple errors are being flattened into toast messages or generic remote-error strings instead of being split into a short summary plus field-level form errors.

## Confirmed Facts
- Both mobile and vendor currently use `formattedIssues()` utilities that return only raw `{ path, message, code }` arrays.
- Multi-error local validation often becomes one toast per issue or a crowded text string:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`
- Remote validation errors are often shown as one toast or shoved into a single field without parsing structure:
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/register.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/hooks/useVendorRegistration.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx`
- Some forms already support inline rendering and `setError`, which makes them good targets for a better pattern:
  - React Hook Form flows in mobile guest auth screens
  - vendor guest login/registration flows
- The existing action-feedback work already improved remote message preservation, but it did not yet introduce a display policy for multi-error validation payloads.

## Assumptions
- Backend validation payloads may arrive as strings, records, or nested envelope metadata.
- The best first step is to add a display formatter, not redesign every form component.
- Toasts should carry only a short summary for validation failures while field-level detail should be attached inline where forms support it.

## Root Cause Analysis
The current utilities preserve error data but do not classify it for display. Without a shared formatter, each screen decides independently whether to:
- concatenate messages
- emit one toast per issue
- attach a whole payload to a single field
- discard structure and show a generic fallback

This creates cluttered feedback and inconsistent behavior across forms.

## Affected Modules
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/**`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/utils`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/**`

## Solution Strategy
1. Add a shared validation-feedback formatter in mobile and vendor.
2. Convert structured validation payloads into:
   - a short summary string for toast/banner use
   - a field-error map keyed by form field name
3. Apply field errors via `setError` in representative form flows that already support inline messages.
4. Replace multi-toast loops with one summary toast in representative local validation flows.

## Side Effects
- Validation toasts will become shorter and less noisy.
- Field-level inline errors will appear more often where remote validation supports them.
- Some existing generic fallback copy will be replaced by structured validation feedback.

## Verification Steps
- Type-check touched repositories.
- Manually inspect representative flows to confirm:
  - only one validation summary toast appears
  - field errors render inline where supported
  - non-validation failures still produce a concise global error message
