# Remote Error Contract Clarification

Date: 2026-03-13

## Summary
- Corrected vendor remote-feedback classification so canonical success envelopes are no longer treated as potential failures merely because `metaData` exists.
- Renamed the vendor shared helper to reflect its actual role: sad-path extraction, not generic envelope normalization.
- Added brain guidance so future feedback work classifies remote failure by `metaData` values, not envelope presence.

## Root Cause
- The backend contract always returns the canonical envelope shape: `data + metaData`.
- Vendor helper naming (`normalizeRemoteFeedback`) encouraged callers to use it as a general response classifier.
- Vendor auth actions then used normalized feedback presence as an outcome gate, even though a successful response still includes `metaData`.
- The missing rule in workspace memory was not the envelope shape itself; it was the classification rule for interpreting that envelope.

## Implementation
- `bazzarify-vendor`
  - Renamed `normalizeRemoteFeedback` to `extractRemoteErrorFeedback`.
  - New helper contract: returns `IMetaData | null`.
  - Canonical envelope classification now treats a response as failure only when `metaData.error` is non-empty after normalization.
  - Updated `handleRemoteError` and `handleUnknownError` to consume the sad-path helper without changing their outward response shapes.
  - Updated login and registration actions to branch on extracted remote error instead of envelope presence.

## Ecosystem Audit
- `bazzarify-vendor`
  - Confirmed misuse in auth actions and shared feedback helper. Fixed.
- `bazzarify-app`
  - Existing auth and password-reset flows already branch directly on `response.data.metaData.error` value.
  - No equivalent helper misuse found in the audited paths.
- `bazzarify-consumer`
  - Current route handlers and JSON-response utilities largely pass through backend envelope semantics or read `metaData.error` directly.
  - No equivalent envelope-presence-as-error helper found in the audited paths.

## Behavioral Contract To Preserve
- Canonical backend envelopes are present on both success and failure.
- Success baseline:
  - `metaData.error = ""`
  - `metaData.errorCode = 20000`
- Remote failure classification must depend on metadata values, not the existence of `metaData`.

## Verification Notes
- Static audit completed across vendor, mobile, and consumer boundary/helper code.
- `bunx tsc --noEmit` passed in `/Users/apache/techbizz/bazzarify-vendor`.
