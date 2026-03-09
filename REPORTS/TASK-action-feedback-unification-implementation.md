# Problem Statement
Implement a first-pass unified action feedback foundation so backend envelope intent survives across consumer, mobile, and vendor boundaries and reaches the user more consistently.

## Confirmed Facts
- Backend envelope authority was preserved unchanged.
- The most important client-side loss points were the shared request helpers and duplicated remote-error utilities.

## Assumptions
- A focused boundary-layer refactor is more reliable than trying to update every user-facing screen in one pass.

## Root Cause Analysis
Generic thrown errors and duplicated remote-error handlers were collapsing backend feedback into inconsistent local copy.

## Affected Modules
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/actionFeedback.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/postDataAndValidate.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/fetchAuthDataAndValidate.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/handleError.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/credentialLogin.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/actionRegister.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/address/useCreateAddressHook.ts`
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.feedback.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.index.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/utils/postDataAndValidate.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/login.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/register.ts`
- Consumer:
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`

## Solution Strategy
- Added mobile feedback normalization that extracts canonical backend messages and codes from envelopes or axios failures.
- Routed mobile shared request helpers through that normalization so transport and envelope failures surface meaningful feedback.
- Added vendor feedback normalization and made both legacy error helpers rely on it.
- Updated representative vendor auth actions to preserve backend validation/auth feedback when responses return non-success envelopes.
- Removed the consumer hardcoded default Bearer token.
- Added a concrete mobile UI catch path for address creation so the normalized feedback reaches the user.

## Side Effects
- User-facing error copy in touched flows now favors backend-origin messages when available.
- Shared helper behavior is stricter about envelope failure detection.
- No backend application code changes were required.

## Verification Steps
- Type-check mobile, vendor, and consumer repos.
- Target-check touched mobile files because the repo has unrelated pre-existing TypeScript failures.
- Review repo status to confirm only intended files changed.
