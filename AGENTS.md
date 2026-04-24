# Agent Bootstrap

This repository is the operational brain for the Bazarify ecosystem. Extend it in place. Do not replace `INDEX/`, `MAP/`, `MEMORY/`, `TASK.md`, `last_commit.txt`, or `MEMORY/.memory-baseline`.

## Required Read Order

1. `INDEX/README.md`
2. `GOVERNANCE.md`
3. `CORE/LIFECYCLE.md`
4. `MEMORY/invariants.md`
5. `MAP/behavior-map.md`
6. `TASK.md`

## Operating Rules

Authoritative content lives in exactly one home per rule: invariant statements in `MEMORY/invariants.md`, triage flows in `MEMORY/runbooks/<topic>.md`, enforcement checklists in `MEMORY/skills/<id>/SKILL.md`. This file references those homes by anchor only and MUST NEVER restate rule bodies. Every link below resolves to a section heading in the target file.

### Workspace Discipline
- `INDEX/`, `MAP/`, `MEMORY/`, `TASK.md`, `last_commit.txt`, and `MEMORY/.memory-baseline` are authoritative brain components.
- This workspace governs multiple sibling repositories; inspect this repository and siblings before any governance or memory update.
- Sibling repository paths and code-subpath distinctions (e.g. the Laravel backend lives inside `bazzarify-docker` at `src/backend/`, not at the repo root) are authored exactly once in `GOVERNANCE.md` -> `Sibling Repository Layout`. Never infer a sibling path from its name; consult that table.
- Planning, analysis, implementation, verification, and cleanup artifacts persist to `REPORTS/` when a persisted report is required.
- After bootstrap, consult the matching file under `MEMORY/distilled/` when the task maps to a recurring domain, then follow source references into raw reports as needed.
- Do not create tool-specific planning directories or shadow systems (`.cursor/`, `.cursor/plans/`, `.ai/`, `.tmp/`).
- Prefer references to existing authoritative files over duplicating content into new documents.
- Do not modify application code from this workspace task unless the task explicitly requires code work in a sibling repository.
- When the user explicitly frames a turn as discussion, respond concisely for a senior-engineer audience: decision points, tradeoffs, implementation consequences; skip layman-style exposition.

### Verification Gate (applies every task)
- Verification-to-Commit sign-off — `CORE/LIFECYCLE.md` -> `Verification Gate`. Symmetric across code commits, brain reconciliation, and stray-plan cleanup; nothing ships without explicit same-session user sign-off.
- Trivial closeouts (one-character typo, comment-only edit) may skip the gate; introducing a file, invariant, dependency, cross-repo change, or brain edit always requires it.

### Contract & API Discipline
- Envelope + payload-leaf Zod parity -> `MEMORY/invariants.md` -> `API Contract Parity`; `MEMORY/skills/api-envelope-contract/SKILL.md`; `MEMORY/runbooks/envelope-schema-debugging.md`.
- Edge-layer envelope parity (middleware never emits bare non-envelope JSON) -> `MEMORY/invariants.md` -> `Edge-Layer Envelope Parity`.
- Client/server identifier format parity (UUID generators, idempotency keys) -> `MEMORY/invariants.md` -> `Client/Server Identifier Format Parity`.
- Persistent-worker reload parity (Octane/FrankenPHP edits not live until `octane:reload`) -> `MEMORY/invariants.md` -> `Persistent-Worker Reload Parity`; `MEMORY/runbooks/octane-reload.md`.

### Backend Delivery Discipline
- Binary-endpoint middleware allowlist parity -> `MEMORY/invariants.md` -> `Binary-Endpoint Middleware Allowlist Parity`; `MEMORY/runbooks/binary-downloads.md`.
- Binary response discipline under Octane (`response()->download`, not `streamDownload`) -> `MEMORY/invariants.md` -> `Binary Response Discipline Under Octane`; `MEMORY/runbooks/binary-downloads.md`.
- `backend` sibling is the Laravel/PHP application repo (canonical path and remote in `GOVERNANCE.md` -> `Sibling Repository Layout`); `bazzarify-docker` is the infra sibling that owns the compose file and co-locates `backend` at `src/backend/`. Runtime command execution targets the `frankenphp` service via the infra sibling's compose file: `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ...` (fallback: `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`). Source/git operations (`git status`, `git log`, commits, hooks) target the `backend` sibling directly. `bazzarify-consumer` is a proxy, not the backend.
- Fail-closed user contract for multi-step writes (crash-interleaving verification) -> `MEMORY/invariants.md` -> `User-Visible Atomicity`.
- Config-key convention conformance: grep the relevant config/module for sibling entries before adding a new key; a key absent from every sibling requires written justification in the task report.
- PHP `@throws` audit on every PHP edit (not just polish) -> `MEMORY/skills/laravel-simplifier/SKILL.md` -> PHPDoc Conventions.
- Server-side guards that block on pre-existing state (concurrency lock, ownership mismatch, rate limit, "already pending") must expose the blocking entity's identity in the error payload OR be reachable from an on-screen UI that lets the user act on that state. No silent auto-heal on retry -> `MEMORY/invariants.md` -> `User-Visible Atomicity`.

### Frontend Discipline
- SSR render determinism (no browser-only APIs or non-determinism in render-time helpers) -> `MEMORY/invariants.md` -> `SSR Render Determinism`; `MEMORY/runbooks/ssr-determinism.md`.
- Next.js server/client boundary audit on every `.tsx` edit -> `MEMORY/skills/nextjs-best-practices/SKILL.md` -> Server And Client Boundaries.
- Shared component reserved-key discipline (never collide with auto-injected `key:` literals; choose declarative OR helper, never both) -> `MEMORY/skills/nextjs-best-practices/SKILL.md` -> Shared Component API Contracts.
- Navigation information architecture (object-action IA; no verb-labeled top-level entries) -> `MEMORY/invariants.md` -> `Navigation Information Architecture`; `MEMORY/skills/nextjs-best-practices/SKILL.md` -> Navigation Information Architecture.
- Sparse-variant edit parity + variant editor eight-rule contract -> `MEMORY/invariants.md` -> `Sparse-Variant Edit Parity`, `Variant Editor Parity`; `MEMORY/runbooks/variant-editor-contracts.md`.
- Tenant-scoped summary envelope (dashboard/overview surfaces) -> `MEMORY/invariants.md` -> `Tenant-Scoped Summary Envelope`; `MEMORY/runbooks/dashboard-envelope.md`.

### Input & Taxonomy Discipline
- Validation rule affordance parity (surface cross-row/field/entity rules inline) -> `MEMORY/invariants.md` -> `Validation Rule Affordance Parity`; `MEMORY/runbooks/validation-affordance.md`.
- Live-catalog sample parity (templates/examples query live models, not hardcoded constants) -> `MEMORY/invariants.md` -> `Live-Catalog Sample Parity`; `MEMORY/runbooks/taxonomy-template-parity.md`.

### Diagnostics
- Diagnostic log serialization (stringify at call site; no `console.error(obj)` at RSC boundaries; no double-log of the same schema event) -> `MEMORY/invariants.md` -> `Diagnostic Log Serialization`; `MEMORY/runbooks/diagnostic-logging.md`.

### Session Hygiene
- Session residue cleanup before task close -> `MEMORY/invariants.md` -> `Session Residue Discipline`; `MEMORY/skills/residue-cleanup/SKILL.md`.
- Deprecated API zero tolerance (cross-stack, cross-sibling) -> `MEMORY/invariants.md` -> `Deprecated API Discipline`; `MEMORY/skills/deprecation-migration/SKILL.md`.
- Short-circuit condition ordering (cheapest-to-most-expensive in `||`/`&&`) -> `GOVERNANCE.md` -> Short-Circuit Condition Ordering.
- Inline comment discipline: comments earn their place by encoding non-obvious intent/trade-offs/constraints; never narrate what code does, restate method names, or cite invariants by name alone. Applies to every sibling regardless of language.

### Skill Routing (proactive)
Skills apply without waiting for explicit user request. Canonical copies in `MEMORY/skills/`; Cursor and Codex mirrors are not authority. Registry: `MEMORY/agent-skills-registry.md`.
- Laravel/PHP polish of recently modified code -> `MEMORY/skills/laravel-simplifier/SKILL.md`.
- React Native/Expo polish, performance, or review of recent edits -> `MEMORY/skills/react-native-best-practices/SKILL.md`.
- Expo Router UI / API routes / data fetching / EAS / dev clients / SDK upgrades / modules / Tailwind / DOM / UI packages -> matching skill under `MEMORY/skills/` (`building-native-ui`, `expo-api-routes`, `expo-cicd-workflows`, `expo-deployment`, `expo-dev-client`, `expo-module`, `expo-tailwind-setup`, `expo-ui-jetpack-compose`, `expo-ui-swift-ui`, `native-data-fetching`, `upgrading-expo`, `use-dom`).
- Next.js best practices / performance / polish -> `MEMORY/skills/nextjs-best-practices/SKILL.md`.
- shadcn/ui primitive install/upgrade/edit (CLI is the source of truth; never hand-author `@/components/ui/*`) -> `MEMORY/skills/shadcn-ui/SKILL.md`.
- SOLID refactoring / TDD / code quality / testing / debugging / architecture decisions in TypeScript siblings -> `MEMORY/skills/solid/SKILL.md`.

## Bootstrap Intent
- `INDEX/README.md` is the memory-first entrypoint.
- `GOVERNANCE.md` defines cross-agent operating policy and the source-of-truth hierarchy.
- `CORE/LIFECYCLE.md` defines the seven-phase task lifecycle and the verification gate, reporting format, cleanup expectations, and workflow variants.
- `CORE/ARCHITECTURE_CHECKLIST.md` and `CORE/RECONCILIATION_PROTOCOL.md` cover structural review and cross-repo reconciliation.
- `MEMORY/` remains the historical and operational memory authority.
