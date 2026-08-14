# Persist Feature Semantics Shorthand — Analysis

## Problem statement

Future agents need a short, repeatable instruction for persisting verified product behavior without creating a parallel memory system.

## Confirmed facts

- `AGENTS.md` is the always-loaded brain entrypoint.
- `CORE/DIRECTIVES.md` is the binding-rule authority.
- `MAP/behavior-map.md` is the existing behavior-semantic map.
- The brain already requires route-specific behavior anchors and does not need a new registry.

## Assumptions

- The shorthand should trigger only after a feature is completed and verified.
- Existing behavior-map entries should be evolved in place when they cover the feature.

## Root cause analysis

The current kernel tells agents to consult the behavior map but does not define a compact persistence command or a standard semantic field set.

## Affected modules

- `AGENTS.md`
- `CORE/DIRECTIVES.md`
- `MAP/behavior-map.md` workflow

## Solution strategy

Expose the shorthand in `AGENTS.md`, keep its obligations in `CORE/DIRECTIVES.md`, and retain `MAP/behavior-map.md` as the sole destination for persisted feature semantics.

## Side effects

No application behavior, sibling repository, API contract, or route behavior changes.

## Verification steps

- Confirm the shorthand and standing preservation rule are visible from `AGENTS.md`.
- Confirm the detailed binding rule is present only in `CORE/DIRECTIVES.md`.
- Confirm no new semantic registry or duplicate memory hierarchy is introduced.
