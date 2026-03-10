# Vendor Runtime Command Analysis

## Problem Statement
- Record the canonical vendor runtime command so future agents use the correct local dev server for runtime verification instead of relying only on static checks.

## Confirmed Facts
- Existing brain memory mentions `bun run dev` in older reports, but does not clearly state the current canonical runtime verification command and port.
- The user clarified that vendor runtime verification should be done from inside the vendor repository with:
  - `bun dev --port 3001`
- This matters because many vendor issues require browser/runtime verification rather than only `tsc` and lint.

## Assumptions
- Port `3001` is the intended local vendor runtime port for this workspace.
- The most useful brain update is a runbook plus change-log note, not repeated duplication across unrelated files.

## Root Cause Analysis
- The brain had partial vendor runtime hints, but not a strong operational rule.
- That leaves future agents too likely to stop at static verification or use inconsistent local dev commands.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Solution Strategy
- Add a dedicated vendor runtime verification runbook.
- Record the command and when it should be used.

## Side Effects
- Future runtime-sensitive vendor work should be more consistently verified.

## Verification Steps
- Re-read the runbook and change-log after patching.
