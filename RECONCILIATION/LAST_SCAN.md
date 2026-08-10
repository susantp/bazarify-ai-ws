# LAST_SCAN

- **timestamp:** 2026-08-10
- **purpose:** Post brain-architecture tighten (Sellthru-style harness; sibling paths frozen) + authority cleanup
- **brain structure:** **observed** on this checkout (`/Users/roblinguser/misc/bazarify-ai-ws`)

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
Status on this machine: **carried-forward/unverified** — authored absolute paths under `/Users/apache/techbizz/...` are not present here; values below are cited from SOURCE_OF_TRUTH, not re-observed.

| Sibling | Absolute path | Status |
|---|---|---|
| `backend` | `/Users/apache/techbizz/bazzarify-docker/src/backend` | carried-forward/unverified |
| `bazzarify-docker` | `/Users/apache/techbizz/bazzarify-docker` | carried-forward/unverified |
| `bazzarify-vendor` | `/Users/apache/techbizz/bazzarify-vendor` | carried-forward/unverified |
| `bazzarify-consumer` | `/Users/apache/techbizz/bazzarify-consumer` | carried-forward/unverified |
| `bazzarify-app` | `/Users/apache/techbizz/bazzarify-app` | carried-forward/unverified |

## Languages / frameworks (siblings)

Status: **carried-forward/unverified** (from authored SOURCE_OF_TRUTH / prior scans; not verified via live manifests on this machine).

- Backend: PHP 8.4+, Laravel 12.x, Octane/FrankenPHP
- Vendor/Consumer: Next.js 16.x, React 19.x, TypeScript, Zod, Tailwind
- Mobile: Expo SDK 54.x, React Native 0.81.x
- Infra: Docker Compose + FrankenPHP service

## Notes

- No in-repo `.cursor/` (preserved anti-shadow rule).
- Historical `REPORTS/TASK-*` may still cite pre-tighten paths; redirects exist for key entrypoints.
- Bulk REPORTS archival deferred to a future DIGEST task.
- Do not rewrite sibling absolute paths for local portability; re-scan as `observed` only when those roots are reachable.
