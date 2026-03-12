# Remote Error Contract Clarification Analysis

Date: 2026-03-13

## Problem Statement
- Vendor remote feedback handling treated canonical response-envelope presence as if it had failure meaning.
- The backend contract always returns `data + metaData`, so any client helper that interprets envelope presence as error presence is semantically incorrect.
- Workspace memory documented the envelope shape, but not the rule for classifying success vs failure from that envelope.

## Confirmed Facts
- Backend and memory anchors already establish the canonical envelope shape:
  - `data: { message, payload }`
  - `metaData: { error, executionTime, errorCode }`
- Success baseline uses:
  - `metaData.error = ""`
  - `metaData.errorCode = 20000`
- Vendor helper `normalizeRemoteFeedback(...)` was named like a general envelope normalizer but was being used as a failure gate in vendor auth actions.
- In vendor auth actions, successful responses still reached the helper because successful responses also include `metaData`.
- Mobile and consumer audited paths mostly branch directly on `metaData.error` value rather than envelope presence.

## Root Cause Analysis
- The implementation gap was not absence of the response contract; it was a missing interpretation rule.
- Helper naming encouraged misuse:
  - `normalizeRemoteFeedback` sounded like a general remote-response normalizer
  - callers used it for outcome classification
- Because the canonical envelope exists on both happy and sad paths, envelope presence has no diagnostic value for success/failure classification.
- The brain lacked an explicit anti-trap rule stating that remote failure must be classified by metadata values, not metadata existence.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.feedback.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.index.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/login.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/register.ts`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/distilled/api-contracts-and-canonicalization.md`

## Intended Correction
- Rename the vendor helper so its sad-path-only intent is explicit.
- Make the helper return no feedback for canonical success envelopes.
- Update vendor callers to branch on extracted remote error, not on envelope presence.
- Persist the missing behavioral rule in the workspace brain so future feedback work does not repeat the mistake.

## Audit Conclusion
- Concrete bug found and fixed in vendor.
- No equivalent helper misuse found in the audited mobile and consumer boundary/helper paths.
