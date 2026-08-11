# Distilled Knowledge

This directory stores stable domain knowledge distilled from recurring findings across `MEMORY/behavioral-inconsistencies/` and task reports in `REPORTS/`.

## Purpose
- Reduce memory fragmentation by summarizing repeated patterns.
- Preserve the raw incident and implementation history as the authoritative record.
- Give future agents a fast entrypoint into known domain behaviors before they read deep incident history.

## Authority Rules
- Distilled files summarize patterns. They do not replace raw reports, invariants, anchors, runbooks, or change history.
- Every distilled conclusion must reference the source reports it was derived from.
- When a source report evolves, update the relevant distilled file instead of rewriting historical incident records.

## Recommended Usage
1. Read the required bootstrap files from `AGENTS.md`.
2. Open the relevant distilled domain file for the task.
3. Follow the source references into raw reports only where deeper evidence is needed.

## Current Domains
- `auth-and-session-lifecycle.md`
- `frontend-state-and-routing.md`
- `api-contracts-and-canonicalization.md`
- `spring-boot-admin-vendor-migration.md`
- `vendor-store-and-product-ownership.md`
- `verification-and-runtime-stability.md`
- `backend-laravel-model-conventions.md`
- `vendor-onboarding-state-machine-roadmap.md`
