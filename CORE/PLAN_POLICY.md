# Plan Policy

Planning must happen after analysis and before non-trivial implementation.

## Planning Requirements
- Plans must be grounded in inspected repository facts, not assumptions alone.
- Plans must identify repositories in scope across the Bazarify ecosystem.
- Plans must call out contract boundaries, auth boundaries, persistence boundaries, and operational runbooks when relevant.
- Plans must define how success will be verified.
- Plans must be persisted to `REPORTS/` for non-trivial tasks.

## Prohibitions
- Do not keep authoritative task plans only in ephemeral session memory.
- Do not create alternate planning systems outside `REPORTS/`.
- Do not proceed with structural changes until architecture review is completed against `CORE/ARCHITECTURE_CHECKLIST.md`.
