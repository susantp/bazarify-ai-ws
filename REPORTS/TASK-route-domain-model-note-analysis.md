# Problem Statement
Future agents and contributors need a concise architectural explanation of why `public`, `guest`, and `private` route domains are not the same thing in the mobile app.

## Confirmed Facts
- `MEMORY/invariants.md` already defines the Capability Ownership Rule:
  - public routes are always mounted
  - guest auth routes mount only when `authStatus = guest`
  - private routes mount only when `authStatus = authenticated`
- `MEMORY/distilled/frontend-state-and-routing.md` already states that route capability is structural, not reactive.
- Recent mobile auth work showed practical confusion around guest account entry being routed into the guest stack instead of remaining inside the public tab domain.

## Assumptions
- The best place for this clarification is a focused additive memory note, not a rewrite of existing invariants.

## Root Cause Analysis
The term “guest” is easy to overload. In practice:
- some guest-visible screens are public capabilities
- some guest-only screens are auth-entry flows

Without an explicit note, agents can incorrectly treat “visible to guests” as equivalent to “belongs in the guest route group”.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/route-domain-model.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Solution Strategy
- Add a concise memory note that defines each domain, gives placement rules, and names representative examples.
- Cross-reference existing invariants instead of duplicating them wholesale.

## Side Effects
- None on application behavior; this is documentation-only.

## Verification Steps
- Ensure the note is consistent with existing invariants and distilled routing/auth memory.
