# Problem Statement
The workspace needs an explicit cross-repository rule for error ownership so future edits do not let controllers, framework handlers, or transport helpers become the source of business-error semantics.

## Confirmed Facts
- Existing invariants already govern response envelopes, validation-error preservation, and transport-layer error classification, but they do not yet state that domain/application errors must be the canonical source of business failures.
- Current workspace guidance already distinguishes transport boundaries from domain mutation boundaries:
  - `MEMORY/invariants.md` has a transport-boundary rule for external input normalization.
  - `GOVERNANCE.md` requires separation of concerns between transport, state coordination, domain logic, and persistence.
- Existing reports show repeated failure modes when framework/transport layers distort or flatten canonical backend error semantics:
  - field-keyed validation flattening
  - authorization exceptions becoming HTTP 500
  - envelope errors degrading into false-success loaders

## Assumptions
- The user wants this rule to apply generally across Bazarify repos and future stacks, not just the new Spring backend.

## Root Cause Analysis
- Without an explicit rule, teams tend to let the framework edge invent or reshape business failures because it is the easiest place to throw exceptions or attach messages.
- That causes drift:
  - business meaning leaks into controllers/BFF/helpers
  - transport wording becomes canonical by accident
  - domain logic and error semantics become harder to reuse or test outside the framework edge

## Affected Modules
- Brain workspace authority:
  - `MEMORY/invariants.md`
  - `MEMORY/behavior-anchors.md`
  - `MEMORY/change-log.md`
  - `TASK.md`
  - `REPORTS/**`

## Solution Strategy
- Add an invariant that:
  - business failures originate as domain/application-owned error types
  - framework/transport layers only translate those into HTTP/envelope/UI-safe responses
  - domain layers must not depend on framework error classes or transport status semantics
- Add a behavior anchor so future agents can apply the rule quickly.

## Side Effects
- Future backend and BFF work will be pushed toward explicit domain error classes and adapter mappers.
- Framework-native exceptions may still exist for infrastructure faults, but business semantics must not start there.

## Verification Steps
- Confirm no existing invariant already states this exact ownership rule.
- Ensure the new rule complements, rather than duplicates, transport-boundary and canonical-envelope rules.
