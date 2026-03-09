# Problem Statement
Create clearer, more robust end-user action feedback by aligning mobile, consumer, vendor, and backend around one canonical remote feedback contract.

## Confirmed Facts
- Backend already owns the envelope and should remain the authority.
- Consumer and vendor each already parse `metaData.error`, but inconsistently.
- Mobile currently drops remote intent in shared helpers and compensates with screen-level toast copy.

## Assumptions
- A first pass should focus on shared helpers and representative high-value flows instead of touching every UI endpoint in one change.
- The new shared feedback utility should be additive and reusable.

## Root Cause Analysis
Feedback fragmentation is caused by inconsistent boundary handling, not by absence of data from the backend.

## Affected Modules
- Mobile:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils`
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/services`
  - `/Users/apache/techbizz/bazzarify-app/modules/order/actions`
  - `/Users/apache/techbizz/bazzarify-app/modules/user/actions`
  - representative hooks/screens that display action feedback
- Vendor:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/utils`
  - representative guest/product actions and hooks
- Consumer:
  - `/Users/apache/techbizz/bazzarify-consumer/src/modules/core/utils/axios.util.ts`
- Backend:
  - likely none unless exception-envelope behavior proves insufficient during implementation

## Solution Strategy
1. Add a normalized action-feedback shape and envelope parser to mobile.
2. Refactor mobile shared request helpers to preserve backend error messages and codes.
3. Add a single normalized remote-feedback utility to vendor and route both `handleUnknownError` and `handleRemoteError` through it.
4. Update a small set of representative mobile/vendor flows to consume normalized feedback for user-visible toasts.
5. Remove the consumer hardcoded Bearer token default.

## Side Effects
- Shared helper signatures may change.
- Representative hooks may receive richer feedback objects instead of plain `Error` strings.
- Existing generic success/error copy may be replaced by canonical remote messages where available.

## Verification Steps
- `bunx tsc --noEmit` in mobile
- `bunx tsc --noEmit` in vendor
- If available, run targeted lint checks in touched JS/TS repos
- Review diffs to confirm backend application code remains untouched unless strictly necessary
