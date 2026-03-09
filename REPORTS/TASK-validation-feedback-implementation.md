# Problem Statement
Implement a validation-feedback display policy that keeps toasts concise and pushes actionable detail into inline field errors where the form already supports it.

## Confirmed Facts
- Mobile guest auth flows and vendor guest flows already expose `setError`.
- Vendor product create/update hooks were generating one toast per validation issue.

## Assumptions
- A first pass can focus on representative forms instead of every screen.

## Root Cause Analysis
The repositories had raw validation data but no shared presentation model for it.

## Affected Modules
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/actionFeedback.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/validationFeedback.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/credentialLogin.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/actionRegister.ts`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/request-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/verify-password-reset.tsx`
  - `/Users/apache/techbizz/bazzarify-app/app/(guest)/register.tsx`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.feedback.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.validationFeedback.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/hooks/useVendorRegistration.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useCreateProduct.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/hooks/useUpdateProduct.ts`

## Solution Strategy
- Added validation-feedback helpers that produce:
  - `summary`
  - `fieldErrors`
- Preserved structured remote validation payloads in error objects instead of flattening them too early.
- Applied inline field errors in mobile guest auth flows and vendor guest flows through `setError`.
- Reduced vendor product validation to one concise summary toast instead of one toast per issue.

## Side Effects
- Validation toasts are now shorter in the touched flows.
- Remote validation can render inline field messages where supported.
- Success and non-validation failure behavior remains unchanged aside from more concise summaries.

## Verification Steps
- Type-check vendor.
- Type-check mobile and filter for touched files because of existing repo baseline noise.
- Review file diffs in touched repos.
