# LAST_SCAN

- **timestamp:** 2026-08-17
- **purpose:** Sibling repository refresh and brain drift reconciliation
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

- Backend: PHP 8.5+, Laravel 13.x, Laravel Octane 2.x on FrankenPHP
- Vendor: Next.js 16.2.4, React 19.2.5, TypeScript 6.0.2, Zod 4.3.6, Tailwind 4.2.2
- Consumer: Next.js 16.3.1, React 19.2.8, TypeScript 7.0.2, Zod 4.4.3, Tailwind 4.3.3
- Mobile: Expo SDK 54.0.36, React Native 0.81.5, React 19.1.0, TypeScript 5.9.3, Zod 4.3.6
- Infra: Docker Compose + FrankenPHP service

## Sibling checkout state (observed)

All five sibling worktrees were clean after refresh. The checked-out branches and commits are:

- Backend `cosmetic`: `6bdec07e96981ef1ba3470364acadac6aa4e3725`
- Docker `bazzarify-config`: `1f1342ccbd47b8c9a3270f03ad77dd778e680536`
- Vendor `cosmetic`: `d0b562e0599e7d59f6202e68e89c5525bd8c151a`
- Consumer `cosmetic`: `c4424d71fd18edb862f5cc1ecad267b7a937fa0a`
- Mobile `cosmetic`: `24ac7d28de3bade38cce552af4ea30e91c51ad7d`

Remote refs were fetched for all five repositories. Backend and vendor additionally expose the fetched remote branch `origin/codex/vendor-onboarding-state-machine`; neither checkout was switched from `cosmetic`.

## Notes

- No in-repo `.cursor/` (preserved anti-shadow rule).
- Historical `REPORTS/TASK-*` may still cite pre-tighten paths; redirects exist for key entrypoints.
- Bulk REPORTS archival deferred to a future DIGEST task.
- Do not rewrite sibling absolute paths for local portability; `CORE/SOURCE_OF_TRUTH.md` remains the sole path authority.
