# Task Implementation

## Title
Next generated cache recovery rule

## Changes Applied
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`

## Implementation Notes
- Added a `Generated Cache Recovery` section to the vendor runtime runbook.
- The runbook now states that `.next/` is disposable generated output.
- The runbook now prefers narrow cleanup first, followed by `bunx next typegen .` regeneration.
- The runbook also allows deleting all of `.next/` when generated state is broadly inconsistent.

## Documentation Impact
- The brain now preserves this operational lesson for future vendor verification work.
