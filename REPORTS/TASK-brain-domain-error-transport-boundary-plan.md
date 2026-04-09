# Problem Statement
Define how the new global error-ownership rule should be expressed in the brain so it applies across frameworks and repositories.

## Confirmed Facts
- The workspace uses `MEMORY/invariants.md` for normative cross-repo architectural rules.
- `MEMORY/behavior-anchors.md` captures practical anchor phrasing for recurring application behavior.

## Assumptions
- A concise invariant plus a behavior anchor is sufficient for this rule; no new distilled domain file is required yet.

## Root Cause Analysis
- The rule needs two levels:
  - normative requirement in invariants
  - quick operational reminder in behavior anchors

## Affected Modules
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/change-log.md`

## Solution Strategy
- Add a new invariant under contract/transport guidance:
  - domain/application errors are canonical for business failures
  - transport/framework layers project them into protocol-specific forms
  - framework errors should not be the source of business semantics
- Add a matching behavior anchor with implementation language that works across Laravel, Spring, consumer/vendor BFFs, and future services.

## Side Effects
- The brain will now explicitly discourage domain logic in controller advice, fetch helpers, or framework exception classes.

## Verification Steps
- Verify the wording is technology-agnostic and applies equally to PHP, TypeScript BFFs, Java/Spring, and future services.
