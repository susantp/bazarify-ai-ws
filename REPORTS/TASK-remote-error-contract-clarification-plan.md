# Remote Error Contract Clarification Plan

Date: 2026-03-13

## Summary
- Correct vendor remote-error classification at the shared-helper layer.
- Rename the helper to reflect sad-path extraction intent.
- Audit sibling application repositories for the same semantic misuse pattern.
- Update workspace memory with the missing response-envelope classification rule.

## Implementation Plan
1. Refactor vendor shared feedback helper.
   - Rename `normalizeRemoteFeedback` to `extractRemoteErrorFeedback`.
   - Change the helper contract to return `IMetaData | null`.
   - For canonical envelopes, return `null` when `metaData.error` normalizes to empty.
2. Align vendor shared wrappers and auth actions.
   - Update `handleRemoteError` and `handleUnknownError` to use the renamed helper.
   - Update vendor login and registration actions to branch on extracted remote error rather than helper output assumed to always exist.
3. Audit other repositories.
   - Inspect mobile and consumer boundary/helper code for any equivalent envelope-presence-as-error logic.
   - Change non-vendor code only if the same bug class is actually present.
4. Update the workspace brain.
   - Add the missing invariant that canonical envelopes exist on both success and failure.
   - Add the missing classification rule that remote failure must be determined from metadata values, not from `metaData` presence.
5. Verify and close out.
   - Run vendor TypeScript check.
   - Record implementation, verification, and cleanup artifacts in `REPORTS/`.

## Verification Strategy
- `bunx tsc --noEmit` in `/Users/apache/techbizz/bazzarify-vendor`
- Targeted search to confirm old helper name is removed from vendor source
- Static audit across mobile and consumer for the same semantic misuse

## Constraints
- No backend envelope contract changes.
- No fake auth/session behavior.
- Preserve unrelated local user changes in sibling repositories.
