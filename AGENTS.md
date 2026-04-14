# Agent Bootstrap

This repository is the operational brain for the Bazarify ecosystem. Extend it in place. Do not replace `INDEX/`, `MAP/`, `MEMORY/`, `TASK.md`, `last_commit.txt`, or `MEMORY/.memory-baseline`.

## Required Read Order

1. `INDEX/README.md`
2. `GOVERNANCE.md`
3. `CORE/TASK_LIFECYCLE.md`
4. `MEMORY/invariants.md`
5. `MAP/behavior-map.md`
6. `TASK.md`

## Operating Rules

- Treat `INDEX/`, `MAP/`, `MEMORY/`, `TASK.md`, `last_commit.txt`, and `MEMORY/.memory-baseline` as authoritative existing brain components.
- This workspace governs multiple sibling repositories. Inspect this repository and the sibling Bazarify application repositories before making governance or memory updates.
- Planning, analysis, implementation, verification, and cleanup artifacts must be written to `REPORTS/` when a persisted report is required.
- After the required bootstrap read order, consult the relevant file in `MEMORY/distilled/` when the task maps to a recurring domain, then follow its source references into raw reports as needed.
- Do not create tool-specific planning directories or shadow systems such as `.cursor/`, `.cursor/plans/`, `.ai/`, or `.tmp/`.
- Prefer references to existing authoritative files over duplicating content into new documents.
- Do not modify application code from this workspace task unless the task explicitly requires code work in a sibling repository.
- When the user explicitly frames a turn as discussion, respond concisely for a senior-engineer audience: focus on decision points, tradeoffs, and implementation consequences without layman-style exposition.
- Never introduce or preserve deprecated APIs, libraries, framework features, or code paths when a supported replacement is available for the current stack. Treat deprecation warnings as required migration signals, not optional cleanup.
- Order conditions in boolean short-circuit expressions cheapest-to-most-expensive (`||`, `&&`): null/variable checks first, property access second, method calls third, function calls and I/O last. Treat wrong ordering as a code quality issue to fix, not an optional style preference.
- Brain-owned reusable skills are canonicalized in `MEMORY/agent-skills-registry.md` and `MEMORY/skills/`; Cursor and Codex local copies are mirrors, not authority.
- When a task in a sibling Laravel/PHP repository is about simplifying, polishing, or reviewing recently modified code without changing behavior, proactively read and apply the canonical brain skill at `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/laravel-simplifier/SKILL.md` without waiting for the user to request it explicitly.
- When a task in a sibling React Native/Expo repository is about best practices, performance, polishing, or reviewing recently modified app code without changing intended behavior, proactively read and apply the canonical brain skill at `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/react-native-best-practices/SKILL.md` without waiting for the user to request it explicitly.
- When a task in a sibling Expo repository is about Expo Router UI, API routes, native data fetching, EAS deployment/workflows, dev clients, SDK upgrades, Expo modules, Tailwind setup, DOM components, or Expo UI packages, proactively read and apply the matching canonical brain skill under `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/` without waiting for the user to request it explicitly.
- When a task in a sibling Next.js repository is about best practices, performance, polishing, or reviewing recently modified app code without changing intended behavior, proactively read and apply the canonical brain skill at `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/nextjs-best-practices/SKILL.md` without waiting for the user to request it explicitly.
- When a task in a sibling TypeScript codebase is about SOLID-oriented refactoring, TDD, code quality, testing strategy, debugging, or architecture/design decisions, proactively read and apply the canonical brain skill at `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/solid/SKILL.md` without waiting for the user to request it explicitly.
- When a task needs command execution inside the real core backend container, treat backend as `bazzarify-docker`/`frankenphp`, not the `bazzarify-consumer` proxy repository. Prefer running backend commands through `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ...` so the command works from any current directory. If `BAZZARIFY_DEV_PATH` is unavailable in the shell, fall back to the absolute compose path `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`.

## Bootstrap Intent

- `INDEX/README.md` provides the current memory-first entrypoint.
- `GOVERNANCE.md` defines cross-agent operating policy.
- `CORE/` defines lifecycle, reporting, cleanup, source-of-truth, architecture review, and reconciliation expectations.
- `MEMORY/` remains the historical and operational memory authority.