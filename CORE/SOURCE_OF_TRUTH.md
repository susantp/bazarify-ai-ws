# Source Of Truth

Canonical authorities for sibling identity and conflict resolution.

**Authorship of sibling roots:** the table below is the only place that *authors* sibling absolute paths, remotes, and roles. Other files must not invent alternate roots or duplicate this full table.

**Citation:** route maps, `MAP/behavior-map.md`, and runbooks may *cite* the exact absolute strings from this table for code anchors and commands. Prefer naming the sibling key (`backend`, `bazzarify-vendor`, …) plus a pointer here when a narrative reference is enough.

**Portability:** these absolute paths are operator-machine identity for the Bazarify workspace. They are intentionally not relative. A checkout on another machine may not contain those paths; do not “fix” them to the local clone path unless the organization relocates the sibling table.

## Sibling Repository Layout

Canonical authority for sibling git repositories. Agents must NOT infer sibling locations from repo-name guessing.

The backend is its own Git repository under the workspace `src/` tree; it is not part of the infra repository. Infra and backend remain independent Git roots with independent remotes, branches, and histories. When the term `backend` is used anywhere, it refers to the `backend` sibling below, not to `bazzarify-docker`. Any enumeration of all siblings MUST include the backend as a peer with the others.

| Sibling (git root) | Absolute path | Remote | Role |
| --- | --- | --- | --- |
| `brain` | `/Users/apache/techbizz/bazzarify/brain` | `git@github.com:susantp/bazarify-ai-ws.git` | Operational Brain: governance, durable architecture knowledge, active context, runbooks, and reports for the Bazarify workspace. |
| `backend` | `/Users/apache/techbizz/bazzarify/src/backend` | `git@github.com:susantp/ecommerce.git` | Laravel/PHP backend serving both vendor and admin API surfaces. Stack: PHP 8.5+, Laravel 13.x, Laravel Octane 2.x on FrankenPHP. Modules under `Modules/*`, DTOs under `app/DTOs/*`, bootstrap at `bootstrap/app.php`. This is THE backend repo; no other sibling is the backend. |
| `bazzarify-docker` | `/Users/apache/techbizz/bazzarify/infra` | `git@github.com:techbizz-nepal/deployment.git` | Docker orchestration / compose repo. Owns the active Compose file and infra configs. Touching `bazzarify-docker` is infra work, never backend application work. |
| `bazzarify-vendor` | `/Users/apache/techbizz/bazzarify/src/vendor` | `git@github.com:susantp/bazzarify-vendor.git` | Vendor portal. Stack: Next.js 16.x (App Router) / React 19.x / TypeScript 6.x / Zod 4.x / Tailwind 4.x. |
| `bazzarify-consumer` | `/Users/apache/techbizz/bazzarify/src/consumer` | `git@github.com:susantp/bazzarify-consumer.git` | Consumer proxy/BFF and response-schema boundary for the native buyer app. Stack: Next.js 16.3.1 / React 19.2.8 / TypeScript 7.0.2 / Zod 4.4.3 / Tailwind 4.3.3. Proxies to `backend`; it is NOT the backend or the primary buyer UI. |
| `bazzarify-app` | `/Users/apache/techbizz/bazzarify/src/mobile` | `git@github.com:susantp/bazzarify-app.git` | Consumer mobile app. Stack: Expo SDK 57.x / React Native 0.86.x / React 19.2.x / TypeScript 6.x / Zod 4.x + native Kotlin/Swift modules. |

Rules for use:
- "Backend" always means the `backend` sibling above (`/Users/apache/techbizz/bazzarify/src/backend`, remote `susantp/ecommerce.git`), never `bazzarify-docker`.
- Any list of siblings (enumerations in invariants, skills, runbooks, change-log entries) MUST include `backend` alongside `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, and `bazzarify-docker`. Omitting `backend` from such a list is a brain defect.
- Git operations (`git status`, `git log`, commits, hooks, `core.hooksPath`) for backend work target the `backend` repo at `/Users/apache/techbizz/bazzarify/src/backend`, not `bazzarify-docker`. The two repos have independent branches and remotes.
- Runtime command execution starts from the infra sibling root and loads both Compose interpolation files in order: `cd /Users/apache/techbizz/bazzarify/infra && docker compose --env-file .env --env-file env/.infra/.env -f <compose-file> <command> [service...]`. The root `.env` supplies the stack configuration; `env/.infra/.env` supplies infra overrides. The latter is incomplete by itself. Inspect the active Compose file for branch-specific service names before execution.
- Adding a new sibling requires updating this table in the same change that introduces the reference.

## Workspace layout migration

On 2026-09-14 the repositories were moved from their former independent locations into `/Users/apache/techbizz/bazzarify/{brain,infra,src/*}`. Git history, refs, remotes, and repository-local untracked files were preserved; no compatibility symlinks were created. The implementation checkpoint, rollback mapping, preserved files, and verification evidence are in `REPORTS/TASK-workspace-layout-migration-implementation.md`.

Historical reports and immutable behavioral memory intentionally retain old paths when those paths are part of their original evidence. They describe the environment at the time and are not current operational path authorities.

## Conflict Hierarchy

When authorities disagree, resolve in this order:

1. `CORE/DIRECTIVES.md`
2. Active task reports in `REPORTS/`
3. `KNOWLEDGE/INVARIANTS.md`
4. `MEMORY/change-log.md`
5. `KNOWLEDGE/distilled/`
6. `MAP/behavior-map.md`
7. `RUNBOOKS/`
8. Other notes in `MEMORY/` / `KNOWLEDGE/`
9. Code comments
10. Session memory

## Authorship Home

Authoritative content lives in exactly one file per rule class:
- Binding obligations → `CORE/DIRECTIVES.md` (one-liners)
- Detailed invariant statements → `KNOWLEDGE/INVARIANTS.md`
- Triage / diagnostic flows → `RUNBOOKS/<topic>.md`
- Enforcement checklists → `SKILLS/<id>/SKILL.md`

`AGENTS.md` references these homes by anchor only and MUST NEVER restate rule bodies. Distilled summaries, maps, and READMEs link to the authoritative home instead of duplicating it.
