# AGENT INSTRUCTIONS

This repository is the operational brain for the Bazarify ecosystem. Extend it in place.

---

## Repository Layout

```text
bazzarify/               ← single local project root
├── brain/                ← AI bootstrap, governance, memory (THIS REPO)
├── infra/                ← Compose/infra repository
└── src/
    ├── backend/          ← Laravel API repository
    ├── consumer/         ← Next.js consumer BFF repository
    ├── vendor/            ← Next.js vendor portal repository
    └── mobile/            ← Expo mobile repository
```

Exact absolute paths and remotes: `CORE/SOURCE_OF_TRUTH.md` only. Never invent paths.

Do not add durable planning artifacts or tool-shadow dirs (`.cursor/`, `.ai/`, `.tmp/`) here.

---

## Mandatory Kernel (read before every task)

1. `AGENTS.md` ← you are here
2. `CORE/DIRECTIVES.md` — binding rules
3. `CORE/TASK_LIFECYCLE.md` — 7-phase lifecycle + Verification Gate
4. `CORE/CONTEXT_ROUTER.md` — classify route, load route map

Then: classify mode → load matching `TEMPLATES/` file → work.

---

## Work Routing

- Brain/docs/governance/reports → this repo
- Backend application → `backend` sibling (git root in SOURCE_OF_TRUTH)
- Infra/compose/FrankenPHP runtime → `bazzarify-docker`
- Vendor UI → `bazzarify-vendor`
- Consumer BFF → `bazzarify-consumer` (proxy, not backend)
- Mobile → `bazzarify-app`
- Cross-repo → inspect/verify/commit each repo from its own root

---

## Key Phrases

- `/help` or `help` → read only `HELP.md`, skip kernel
- `close task` → `TEMPLATES/CLOSE_TASK.md` (after Verification Gate)
- `digest` → `CORE/DIGESTION_PROTOCOL.md` + `TEMPLATES/DIGEST.md`
- `Persist feature semantics: <feature>` → follow the feature-semantics rule in `CORE/DIRECTIVES.md` and persist the concise result in `MAP/behavior-map.md`.

Before modifying existing behavior, follow the persisted-feature-semantics preservation rule in `CORE/DIRECTIVES.md`.

---

## Skill Routing

Skills apply proactively. Canonical copies in `SKILLS/`; Cursor/Codex mirrors are not authority. Registry: `INDEXES/skills.md`. Full trigger table: `CORE/CONTEXT_ROUTER.md`.

- ClickUp story/task/ticket/user-story creation or lifecycle updates → `SKILLS/clickup-story/SKILL.md`.

---

## Bootstrap Intent

- Binding obligations live only in `CORE/DIRECTIVES.md`.
- Sibling identity lives only in `CORE/SOURCE_OF_TRUTH.md`.
- Explanations live in `REFERENCE/GOVERNANCE.md` (no new rules).
- Durable product/architecture knowledge lives in `KNOWLEDGE/`.
- Episodic state/history lives in `MEMORY/`.
