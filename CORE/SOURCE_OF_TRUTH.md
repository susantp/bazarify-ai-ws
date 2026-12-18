# Source Of Truth

Canonical authorities for sibling identity and conflict resolution.

## Local checkout paths

The sibling table below owns repository roles and Git origins. Its second column maps each role to a key in `workspace.json`. Run `python3 scripts/workspace.py` from the AI checkout to list resolved paths and status. Pass a key such as `backend` to print only a verified Git root. Missing checkouts and mismatched origins fail individual lookups. Never substitute a guessed directory.

The checkout containing the resolver is always `brain`, regardless of its folder name. `workspaceRoot` is relative to that checkout and defaults to its parent. All other repository paths are relative to the workspace root. Absolute paths and `~` are supported. An optional ignored `workspace.local.json` beside the defaults overrides only supplied keys, for example:

```json
{"repositories": {"backend": "../../other-projects/ecommerce"}}
```

Use Python 3.9+ and Git. In documentation, `$BACKEND`, `$INFRA`, `$BRAIN`, `$MOBILE`, `$VENDOR` and `$CONSUMER` mean verified roots. Before running shell examples, set only the needed variables from the AI checkout. Stop on any failed lookup.

```sh
INFRA="$(python3 scripts/workspace.py infra)" && cd "$INFRA"
```

## Sibling Repository Layout

Canonical authority for sibling git repositories. Agents must NOT infer sibling locations from repo-name guessing.

The backend is its own Git repository at the `backend` key; it is not part of the infra repository. Infra and backend remain independent Git roots with independent remotes, branches, and histories. When the term `backend` is used anywhere, it refers to the `backend` sibling below, not to `bazzarify-docker`. Any enumeration of all siblings MUST include the backend as a peer with the others.

| Sibling (git root) | Workspace key | Remote | Role |
| --- | --- | --- | --- |
| `brain` | `brain` | `git@github.com:susantp/bazarify-ai-ws.git` | Operational Brain: governance, durable architecture knowledge, active context, runbooks, and reports for the Bazarify workspace. |
| `backend` | `backend` | `git@github.com:susantp/ecommerce.git` | Laravel/PHP backend serving both vendor and admin API surfaces. Stack: PHP 8.5+, Laravel 13.x, Laravel Octane 2.x on FrankenPHP. Modules under `Modules/*`, DTOs under `app/DTOs/*`, bootstrap at `bootstrap/app.php`. This is THE backend repo; no other sibling is the backend. |
| `bazzarify-docker` | `infra` | `git@github.com:techbizz-nepal/deployment.git` | Docker orchestration / compose repo. Owns the active Compose file and infra configs. Touching `bazzarify-docker` is infra work, never backend application work. |
| `bazzarify-vendor` | `vendor` | `git@github.com:susantp/bazzarify-vendor.git` | Vendor portal. Stack: Next.js 16.x (App Router) / React 19.x / TypeScript 6.x / Zod 4.x / Tailwind 4.x. |
| `bazzarify-consumer` | `consumer` | `git@github.com:susantp/bazzarify-consumer.git` | Consumer proxy/BFF and response-schema boundary for the native buyer app. Stack: Next.js 16.3.1 / React 19.2.8 / TypeScript 7.0.2 / Zod 4.4.3 / Tailwind 4.3.3. Proxies to `backend`; it is NOT the backend or the primary buyer UI. |
| `bazzarify-app` | `mobile` | `git@github.com:susantp/bazzarify-app.git` | Consumer mobile app. Stack: Expo SDK 57.x / React Native 0.86.x / React 19.2.x / TypeScript 6.x / Zod 4.x + native Kotlin/Swift modules. |

Rules for use:
- "Backend" always means the `backend` sibling above (`$BACKEND`, remote `susantp/ecommerce.git`), never `bazzarify-docker`.
- Any list of siblings (enumerations in invariants, skills, runbooks, change-log entries) MUST include `backend` alongside `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, and `bazzarify-docker`. Omitting `backend` from such a list is a brain defect.
- Git operations (`git status`, `git log`, commits, hooks, `core.hooksPath`) for backend work target the `backend` repo at `$BACKEND`, not `bazzarify-docker`. The two repos have independent branches and remotes.
- Compose execution starts from the infra sibling root. The standard setup loads `.env` then `env/.infra/.env` in that order; the local ignored-overlay setup may instead use `.env` followed by `docker-compose-dev.yaml`, `.env.local.d/compose.yaml`, and `.env.local.d/api.yaml`. These are distinct configurations: use the local startup and service-selection details in `RUNBOOKS/local-sibling-runtime.md` and verify which config owns any running containers before starting services. Never assume ignored files exist in a fresh clone.
- Adding a new sibling requires updating this table and workspace.json in the same change that introduces the reference.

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
