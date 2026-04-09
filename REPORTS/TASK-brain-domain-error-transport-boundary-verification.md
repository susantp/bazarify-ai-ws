# Problem Statement
Verify that the new rule is coherent with the existing brain and does not conflict with current response-envelope or transport-boundary guidance.

## Confirmed Facts
- Existing invariants already require preserving canonical error envelopes and field-keyed validation across transport layers.
- Existing governance already prefers clear separation between transport and domain logic.

## Assumptions
- Documentation-only verification is sufficient for this rule slice.

## Root Cause Analysis
- The main risk is contradictory wording that would blur whether validation/auth/transport faults are domain-owned or framework-owned.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`

## Solution Strategy
- Verify the new rule says:
  - business semantics start in domain/application errors
  - transport/framework layers translate them
  - infrastructure/runtime faults may still be framework/transport level when they are not business semantics

## Side Effects
- The rule sharpens error-boundary reviews in future code changes.

## Verification Steps
- Re-read the updated invariant and behavior anchor beside existing envelope/validation/transport rules.
- Confirm no duplicate or contradictory rule language remains.
