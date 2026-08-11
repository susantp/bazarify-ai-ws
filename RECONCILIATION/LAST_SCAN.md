# LAST_SCAN

- **timestamp:** 2026-08-11
- **purpose:** Post brain-architecture tighten authority and path-consistency audit
- **brain structure:** **observed** on this checkout

## Brain structure summary (observed)

```text
AGENTS.md, HELP.md, INDEX.md, GOVERNANCE.md (redirect)
CORE/   DIRECTIVES, TASK_LIFECYCLE, CONTEXT_ROUTER, SOURCE_OF_TRUTH,
        ROUTE_MAP_{BACKEND,VENDOR,CONSUMER,MOBILE,INFRA,ARCHITECTURE},
        ARCHITECTURE_CHECKLIST, RECONCILIATION_PROTOCOL, DIGESTION_PROTOCOL,
        LIFECYCLE.md (redirect)
TEMPLATES/  ANALYZE_ONLY, PLAN_ONLY, APPLY, CLOSE_TASK, DIGEST
KNOWLEDGE/  INVARIANTS, principles, direction, product, route-domain, distilled, product-sku
MEMORY/     ACTIVE_CONTEXT, DO_NOT_REPEAT, change-log, behavioral-inconsistencies, .memory-baseline
SKILLS/     canonical skill packages (moved from MEMORY/skills)
RUNBOOKS/   ops triage (moved from MEMORY/runbooks)
MAP/        behavior-map.md
INDEX/      README redirect → INDEX.md
INDEXES/    skills.md
REFERENCE/  GOVERNANCE.md (explanations only)
REPORTS/    task artifacts (archival policy unchanged; no bulk archive this pass)
```

## Sibling identity

Authority: `CORE/SOURCE_OF_TRUTH.md`.
Status on this machine: **observed** — all five configured sibling roots resolve to independent git roots. The canonical paths, remotes, and roles remain authored only in `CORE/SOURCE_OF_TRUTH.md`.

## Languages / frameworks (siblings)

Status: **observed** from live manifests and repository structure on this machine.

- Backend: Laravel 12.x, Laravel Octane 2.x; PHP runtime remains governed by SOURCE_OF_TRUTH
- Vendor: Next.js 16.2.4, React 19.2.5, TypeScript 6.0.2, Zod 4.3.6, Tailwind 4.2.2
- Consumer: Next.js 16.3.0, React 19.2.8, TypeScript 6.0.3, Zod 4.3.6
- Mobile: Expo SDK 54.0.36, React Native 0.81.5, React 19.1.0, TypeScript 5.9.3, Zod 4.3.6
- Infra: Docker Compose + FrankenPHP service

## Notes

- No in-repo `.cursor/` (preserved anti-shadow rule).
- Historical `REPORTS/TASK-*` may still cite pre-tighten paths; redirects exist for key entrypoints.
- Bulk REPORTS archival deferred to a future DIGEST task.
- Do not rewrite sibling absolute paths for local portability; `CORE/SOURCE_OF_TRUTH.md` remains the sole path authority.
