# LAST_SCAN

- **timestamp:** 2026-08-10
- **purpose:** Post brain-architecture tighten (Sellthru-style harness; sibling paths frozen)

## Brain structure summary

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

## Sibling identity (unchanged)

| Sibling | Absolute path |
|---|---|
| `backend` | `/Users/apache/techbizz/bazzarify-docker/src/backend` |
| `bazzarify-docker` | `/Users/apache/techbizz/bazzarify-docker` |
| `bazzarify-vendor` | `/Users/apache/techbizz/bazzarify-vendor` |
| `bazzarify-consumer` | `/Users/apache/techbizz/bazzarify-consumer` |
| `bazzarify-app` | `/Users/apache/techbizz/bazzarify-app` |

Authority: `CORE/SOURCE_OF_TRUTH.md`.

## Languages / frameworks (siblings)

- Backend: PHP 8.4+, Laravel 12.x, Octane/FrankenPHP
- Vendor/Consumer: Next.js 16.x, React 19.x, TypeScript, Zod, Tailwind
- Mobile: Expo SDK 54.x, React Native 0.81.x
- Infra: Docker Compose + FrankenPHP service

## Notes

- No in-repo `.cursor/` (preserved anti-shadow rule).
- Historical `REPORTS/TASK-*` may still cite pre-tighten paths; redirects exist for key entrypoints (`GOVERNANCE.md`, `TASK.md`, `CORE/LIFECYCLE.md`, `MEMORY/invariants.md`, `INDEX/README.md`).
- Bulk REPORTS archival deferred to a future DIGEST task.
- Sibling absolute paths are operator-machine identity (`/Users/apache/techbizz/...`); this checkout may not contain them. Do not rewrite the table for local portability.
