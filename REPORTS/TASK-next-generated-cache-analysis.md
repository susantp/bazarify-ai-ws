# Task Analysis

## Title
Next generated cache recovery rule

## Problem Statement
Vendor verification recently encountered stale Next-generated metadata inside `.next/` that blocked route typing and typecheck work. The brain did not yet record whether deleting that generated state is safe or how future agents should recover cleanly.

## Confirmed Facts
- The blocking state was inside `.next/`, which is generated output rather than source application code.
- Vendor route typing was successfully regenerated with `bunx next typegen .` after clearing stale generated state.
- Vendor runtime verification already has a dedicated runbook in `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`.

## Assumptions
- This rule is most useful in the vendor runbook because the observed failure mode was in the Next.js vendor repo.
- The rule should stay operational, not architectural, because it concerns generated cache recovery rather than product behavior.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Solution Strategy
- Add a narrow recovery section to the vendor runtime runbook.
- Make clear that `.next/` may be safely deleted when stale generated state blocks verification.
- Prefer minimal cleanup first and regeneration via `bunx next typegen .` where applicable.

## Side Effects
- Future agents have explicit permission to remove stale generated artifacts without hesitating over whether source-of-truth code is being altered.
- The rule remains scoped to generated cache recovery and should not be misused as a substitute for real debugging.
