# Plan Policy

Planning must happen after analysis and before non-trivial implementation.

## Planning Requirements
- Plans must be grounded in inspected repository facts, not assumptions alone.
- Plans must identify repositories in scope across the Bazarify ecosystem.
- Plans must call out contract boundaries, auth boundaries, persistence boundaries, and operational runbooks when relevant.
- Plans should justify why the proposed approach is the simplest durable solution, not just the first possible fix.
- Plans should explicitly call out when an abstraction is necessary versus when a direct change is better.
- Plans should identify when framework/library/platform documentation needs to be checked because solution correctness depends on current behavior.
- Plans must define how success will be verified.
- Plans must be persisted to `REPORTS/` for non-trivial tasks.
- Plans should explicitly decide whether the work is a single clean slice or should be chunked. Large or high-risk work should default to chunked execution.

## Prohibitions
- Do not keep authoritative task plans only in ephemeral session memory.
- Do not create alternate planning systems outside `REPORTS/`.
- Do not proceed with structural changes until architecture review is completed against `CORE/ARCHITECTURE_CHECKLIST.md`.
