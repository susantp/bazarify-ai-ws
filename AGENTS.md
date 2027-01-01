# AGENT INSTRUCTIONS

This repository is the operational brain for the Bazarify ecosystem. Extend it in place.

---

## Mandatory AI entry point

Start all Bazarify AI work in the `bazarify-ai-ws` checkout (also called `brain`). Open this checkout as the AI project. If the session started in the parent directory or a sibling, stop and reopen the AI checkout before proceeding. Run scoped commands, tests and Git operations in verified siblings as needed.

## Repository Layout

```text
<workspace>/             ← default parent, any name
├── bazarify-ai-ws/       ← AI bootstrap (also brain/), governance, memory (THIS REPO)
├── infra/                ← Compose/infra repository
└── src/
    ├── backend/          ← Laravel API repository
    ├── consumer/         ← Next.js consumer BFF repository
    ├── vendor/            ← Next.js vendor portal repository
    └── mobile/            ← Expo mobile repository
```

Read `CORE/SOURCE_OF_TRUTH.md` for roles and origins. Resolve local roots with `python3 scripts/workspace.py <key>` from the AI checkout. Never guess paths. Before searching or editing a sibling, recheck its key with the resolver. If verification fails, stop work on that sibling and report the key, configured path and failure. Never scan for alternatives or use another checkout based on its name or origin.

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

### Resume from a Brain checkpoint

Recognize requests to continue from the saved Brain checkpoint by intent.
Allow variations in wording, word order, capitalization, punctuation and
minor typos. Examples include “take a look brain has checkpoint to resume”,
“checkpiont is in brain resume” and “pick up where we left off in Brain”.
A question about a checkpoint alone does not request resumption.

Use this saved prompt after loading the mandatory kernel.

> Check the current Brain revision against upstream main when available.
> Flag stale or divergent state without overwriting local work. Read the
> newest checkpoint in [Active Context](MEMORY/ACTIVE_CONTEXT.md) and its
> linked verification report. Carry forward pending decisions and limits.
> Verify workspace identities on this machine and recheck live references
> before relying on recorded results. Skip completed work.
>
> In a side chat, use the current parent conversation to ask Luna to resume
> the checkpoint’s read-only next step and review the result as Astra.
> In the main chat, perform that read-only step directly. If the parent
> is unavailable, report the handoff gap. Never reuse a previous thread ID
> or temporary checkout. If a blocker repeats without new evidence, stop
> retrying and report the evidence and decision needed.
>
> Summarize what is complete, what remains blocked, and the next decision.
> This phrase alone authorizes no writes, pushes, merges, deployments,
> service starts, settings changes, deletions, or full-history scans.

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
