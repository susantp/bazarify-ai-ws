# Context Router

## Principle

Agents must not blindly read the whole brain. After loading the mandatory kernel (`AGENTS.md` → `CORE/DIRECTIVES.md` → `CORE/TASK_LIFECYCLE.md` → this file):

1. Classify the task route from the table below.
2. Load only the matching route-map file (and named expansions).
3. Expand only when evidence requires it. Record expansions in the task report.

Read `CORE/SOURCE_OF_TRUTH.md` for roles and origins. Resolve local roots with `python3 scripts/workspace.py <key>` from the AI checkout. Never guess paths.

---

## Route Table

| Route | Use When | Route Map |
|---|---|---|
| `backend-api` | Laravel/PHP, Modules, Octane, DTOs, backend tests | `CORE/ROUTE_MAP_BACKEND.md` |
| `vendor-ui` | Next.js vendor portal UI/actions/routes | `CORE/ROUTE_MAP_VENDOR.md` |
| `consumer-ui` | Next.js consumer BFF/storefront | `CORE/ROUTE_MAP_CONSUMER.md` |
| `mobile` | Expo / React Native `bazzarify-app` | `CORE/ROUTE_MAP_MOBILE.md` |
| `infra` | Docker compose, FrankenPHP runtime ops, infra configs | `CORE/ROUTE_MAP_INFRA.md` |
| `contracts` | Envelope/Zod parity, API contract work | `CORE/ROUTE_MAP_BACKEND.md` + consumer/vendor maps as needed; `SKILLS/api-envelope-contract` |
| `auth` | Sanctum, tokens, sessions, login/logout | Owner sibling map + `MAP/behavior-map.md` → Auth Boundary Behavior |
| `brain-governance` | Brain docs, workflow, memory, skills, reports | `CORE/ROUTE_MAP_ARCHITECTURE.md` |
| `architecture-change` | New pattern, invariant, ownership move, major refactor | `CORE/ROUTE_MAP_ARCHITECTURE.md` + `CORE/ARCHITECTURE_CHECKLIST.md` |
| `incident-bugfix` | Bugs, regressions, production incidents | Start with affected owner route map; `MEMORY/DO_NOT_REPEAT.md`; `MEMORY/behavioral-inconsistencies/` |
| `digestion` | Extract knowledge from reports, archive | `CORE/DIGESTION_PROTOCOL.md`; `TEMPLATES/DIGEST.md` |
| `testing-validation` | Tests, lint, smoke, runtime verification | Owner route map + matching `RUNBOOKS/` |

---

## Mid-Conversation Re-Routing

When the active work surface changes route (sibling switch, brain→code, contract→UI):

1. Re-classify using this table.
2. Load the new route map before further edits.
3. Note the re-route in the task report.

---

## Skill Routing (proactive)

Skills apply without waiting for an explicit user request. Canonical copies in `SKILLS/`; Cursor/Codex mirrors are not authority. Registry: `INDEXES/skills.md`.

| Trigger | Skill |
|---|---|
| Laravel/PHP polish / `@throws` audit | `SKILLS/laravel-simplifier/SKILL.md` |
| React Native / Expo polish or performance | `SKILLS/react-native-best-practices/SKILL.md` |
| Expo Router UI / API / EAS / modules / Tailwind / DOM | matching skill under `SKILLS/` |
| Next.js best practices / `.tsx` boundary audits | `SKILLS/nextjs-best-practices/SKILL.md` |
| shadcn/ui primitives | `SKILLS/shadcn-ui/SKILL.md` |
| SOLID / TDD / TS architecture | `SKILLS/solid/SKILL.md` |
| Envelope Zod schemas | `SKILLS/api-envelope-contract/SKILL.md` |
| Deprecations | `SKILLS/deprecation-migration/SKILL.md` |
| Task close residue | `SKILLS/residue-cleanup/SKILL.md` |
| ClickUp story/task lifecycle | `SKILLS/clickup-story/SKILL.md` + `KNOWLEDGE/CLICKUP_WORKFLOW.md` |
