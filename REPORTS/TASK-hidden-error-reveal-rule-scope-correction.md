# Hidden Error Reveal Rule Scope Correction

Date: 2026-03-22

## Correction
- The hidden-error reveal rule is global across Bazarify runtime surfaces.
- It should not be owned as vendor-only knowledge.

## Global Rule
- When a runtime surface only shows a generic fallback error, add narrow logs first at:
  - page/bootstrap boundary
  - transport/action/fetch boundary
  - local error boundary
- Reload once and use runtime logs as the primary signal before making deeper structural assumptions.

## Surface-Specific Usage
- Runbooks like the vendor runtime runbook should only carry the surface-shaped example and operational details.
