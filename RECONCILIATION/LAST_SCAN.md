# LAST_SCAN

## Calibration refresh — 2026-09-22

- **Execution context:** Local Codex. Fetched `origin` for all five configured
  sibling repositories before resolving current authority.
- **Brain — CONFIRMED:** clean `main` at `adbd424`.
- **Backend — CONFIRMED:** clean `release-next` at `1081041`, matching
  `origin/release-next`. The latest change removes Laravel Cloud's unavailable
  Composer `ext-http` platform requirement; this is a deployment fix, not a
  product-flow change.
- **Vendor — CONFIRMED:** clean `release-next` at `84a2ffc`, matching origin.
  The latest authoring change moves progress into side navigation. The next
  recorded follow-up is data-driven field navigation: expand fields beneath
  the active step, keep the list visible while scrolling, and synchronize field
  clicks with form focus.
- **Consumer — CONFIRMED:** clean `release-next` at `d251e5e`, matching the
  fetched release ref.
- **Mobile — CONFIRMED:** clean story branch `mobile-design-system/main` at
  `68a04a9`, matching origin. Slice One is the current owned design-system
  foundation; future slices remain on that story branch before promotion.
- **Infra — DRIFT / OPERATOR STATE:** tracked checkout is at `b1c6963` on
  `bazzarify-config`, matching origin, with local untracked operator files in
  `mysql/` and `nginx/sites/main-site.conf`. They were not changed.

### Original workstream recovered

The original product work was the resumable vendor product-authoring flow:

1. Persist a private create/edit draft and current step.
2. Save explicitly and resume the exact step and values later.
3. Keep category-driven authoring, media staging, review tickets/comments,
   approval finalization, and separate administrator publication boundaries.
4. Keep approved products non-public at `PENDING` until an authorized publish.
5. Make the vendor UI modular and progressively navigable without introducing
   a standalone state-machine framework.

That product-authoring program is promoted through backend and vendor
`release-next`. Its immediate UI continuation is the side-navigation follow-up
in `REPORTS/TASK-product-authoring-side-navigation-followup-note.md`.

The mobile design-system audit/refactor is a separate continuation: owned typed
React Native tokens/components, bounded NativeWind removal, and React Native
Web compatibility. Slice One is complete on its story branch; it is separate
from the Composer fix.

### Unresolved

- Laravel Cloud's post-push deployment job/status is not observable from the
  available local Git/runtime tools; the backend push is the configured deploy
  handoff.
- Infra's untracked operator files remain intentionally outside Git scope.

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
