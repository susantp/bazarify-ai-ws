# Problem Statement
Add a memory note that formalizes the mobile route-domain model.

## Confirmed Facts
- Existing invariants already encode the structural rule, but they do not explain the practical distinction in one short place.

## Assumptions
- The note should be concise and operational rather than historical.

## Root Cause Analysis
Confusion arises when “guest-visible” is mistaken for “guest-owned”.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/route-domain-model.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Solution Strategy
- Define `public`, `guest`, and `private`.
- Add route placement heuristics and examples.
- Tie the explanation back to the account-tab case.

## Side Effects
- None on runtime behavior.

## Verification Steps
- Re-read the note for alignment with `MEMORY/invariants.md`.
