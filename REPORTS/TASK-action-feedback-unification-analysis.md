# Problem Statement
End-user action feedback is inconsistent across mobile, consumer, vendor, and backend. The backend emits a canonical response envelope, but upstream layers frequently lose or rewrite that intent before it reaches the user, resulting in generic, late, or inconsistent feedback.

## Confirmed Facts
- Backend canonical envelope authority exists in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/bootstrap/app.php`
- Backend error semantics are primarily carried through `metaData.error` and `metaData.errorCode`.
- Consumer route handlers generally re-parse backend envelopes and re-emit them, but consumer axios defaults still contain a hardcoded Bearer token in:
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`
- Mobile actions commonly validate only `data.payload` and throw generic fallback errors:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/postDataAndValidate.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/actionGetUser.ts`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services/actionRegister.ts`
- Mobile UI feedback is scattered across direct `Toast.show(...)` and `alert(...)` calls with inconsistent copy and severity mapping.
- Vendor uses multiple parallel error-handling paths:
  - `handleUnknownError`
  - `handleRemoteError`
  - `postDataAndValidate`
  - per-action `metaData.error` short-circuit patterns
- Vendor already contains a local checklist calling out this exact issue in:
  - `/Users/apache/techbizz/bazzarify-vendor/docs/tasks.md`

## Assumptions
- The most valuable first implementation is not a full UI redesign, but a contract-preserving feedback normalization layer at the client boundaries.
- Backend `metaData.error` and `metaData.errorCode` should remain canonical for remote action outcomes.
- Severity can be derived from canonical error code/status at the client boundary without moving business logic into frontend code.

## Root Cause Analysis
The repositories are not failing because there is no envelope. They are failing because each layer unwraps, rethrows, or surfaces that envelope differently:
- consumer partially preserves backend errors but carries risky auth config drift
- mobile loses backend intent by converting remote failures into generic `Error` messages
- vendor duplicates remote-error handling in two incompatible utilities
- UI layers decide toast copy ad hoc instead of consuming a normalized feedback object

This causes one backend outcome to appear as different user-facing results depending on which client path handled it.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/services`
- `/Users/apache/techbizz/bazzarify-app/modules/order/actions`
- `/Users/apache/techbizz/bazzarify-app/modules/user/actions`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/utils`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/**/actions`
- `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils`
- `/Users/apache/techbizz/bazzarify-consumer/src/app/api/v1/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/bootstrap/app.php`

## Solution Strategy
Implement a minimal unified action-feedback contract across boundaries:
1. Preserve backend envelope semantics as the canonical remote feedback source.
2. Introduce a normalized feedback utility in mobile and vendor that can read canonical envelope data from success/error responses and convert it into one stable shape.
3. Refactor shared request helpers to throw or return normalized feedback instead of generic messages.
4. Use the normalized feedback in representative UI actions so end-user messages become consistent.
5. Remove the high-risk hardcoded auth header default in consumer while preserving the existing request graph.

## Side Effects
- Some existing user-facing copy will change from generic local strings to backend-origin or normalized fallback messages.
- Shared request helpers will become stricter about remote-envelope interpretation.
- A few representative flows can improve immediately without needing to touch every screen at once.

## Verification Steps
- Confirm backend envelope is preserved end-to-end for representative flows.
- Confirm mobile and vendor shared helpers surface stable `message + errorCode + severity`-style feedback.
- Confirm consumer no longer ships a hardcoded default Bearer token.
- Run targeted type/lint checks in the touched repositories.
