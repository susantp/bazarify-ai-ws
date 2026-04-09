# Problem Statement
Persist the new global error-ownership rule in the brain.

## Confirmed Facts
- The rule belongs in shared architectural memory, not in one repository-specific codebase.

## Assumptions
- Updating invariants and behavior anchors is the correct implementation surface for this slice.

## Root Cause Analysis
- Without a persisted rule, the same controller/framework leakage risk will recur in new Spring code, existing Laravel code, and TypeScript BFFs.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`
- `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`

## Solution Strategy
- Add the invariant and anchor.
- Update task tracking and memory change log.

## Side Effects
- Future architectural reviews can cite one canonical rule instead of ad hoc explanation.

## Verification Steps
- Read the final invariant and anchor wording in place and confirm they remain aligned.
