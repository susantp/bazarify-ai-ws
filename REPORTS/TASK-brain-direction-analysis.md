# Problem Statement
The brain already holds incidents, invariants, and task history, but it needs a clearer living layer for product purpose, architectural direction, engineering intent, and explicit self-update triggers.

## Confirmed Facts
- Current memory is strong on operational history and architecture corrections.
- Recent work has materially shifted mobile direction toward a public-shell auth-entry model.
- There is not yet one concise place that states:
  - what the app is for
  - what user experience it should optimize for
  - what architectural direction is preferred
  - when the brain must refresh itself

## Assumptions
- These should be additive memory documents, not replacements for invariants or change history.

## Root Cause Analysis
Without a product-direction layer, the brain can become reactive and archival instead of directional. Agents can know what broke before without clearly knowing what the system is trying to become.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/product-purpose.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/architecture-direction.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Solution Strategy
- Add concise direction notes for product purpose, architecture direction, and engineering principles.
- Add an explicit self-update policy that tells the brain when it must update itself after work.

## Side Effects
- None on runtime behavior; this is governance/memory improvement.

## Verification Steps
- Re-read notes for consistency with current invariants and recent architecture trajectory.
