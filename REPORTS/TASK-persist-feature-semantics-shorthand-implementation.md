# Persist Feature Semantics Shorthand — Implementation

## Problem statement

Define a durable shorthand for recording verified feature behavior and require agents to preserve existing behavior-map semantics before making changes.

## Confirmed facts

- The existing brain already owns behavior semantics in `MAP/behavior-map.md`.
- Binding workflow obligations belong in `CORE/DIRECTIVES.md`.

## Assumptions

- No feature-specific semantic entry is needed for this governance-only change.

## Root cause analysis

There was no explicit shorthand or standard required field set for persisted feature semantics.

## Affected modules

- `AGENTS.md`
- `CORE/DIRECTIVES.md`
- `MEMORY/ACTIVE_CONTEXT.md`
- `MEMORY/change-log.md`
- `REPORTS/`

## Solution strategy

Added the shorthand as an always-loaded anchor, added the binding workflow and preservation rule to the directives authority, and recorded the brain evolution in the existing lifecycle artifacts.

## Side effects

No runtime or sibling application changes.

## Verification steps

- Run targeted searches for the shorthand, field names, and duplicate semantic registries.
- Review the diff for scope and authorship-home compliance.

## Verification result

- `git diff --check` passed.
- `rg` confirmed the shorthand, directive field names, and behavior-map anchors.
- No application code or sibling repository files changed.
- No duplicate semantic registry was introduced.
