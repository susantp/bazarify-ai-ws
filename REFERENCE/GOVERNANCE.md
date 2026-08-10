# Governance (Reference)

Explanatory companion to the binding kernel. **Does not introduce new obligations.**

Binding rules: `CORE/DIRECTIVES.md`.
Sibling paths: `CORE/SOURCE_OF_TRUTH.md`.
Lifecycle: `CORE/TASK_LIFECYCLE.md`.
Routing: `CORE/CONTEXT_ROUTER.md`.

## Intent

This brain governs the Bazarify ecosystem without replacing sibling application repositories. Agents extend the brain in place; they do not invent parallel memory or planning systems.

## Why Authorship Home Exists

Duplicated rule paragraphs drift. Each rule class has one home (directives one-liners, invariant detail, runbook triage, skill checklists). Everywhere else uses one-line anchors. Deduplication back to the home is always the correct fix when drift appears.

## Why Sibling Paths Are Frozen Here Once

Agents repeatedly guessed `bazzarify-docker` as “the backend” or omitted `backend` from sibling enumerations. The absolute path table in `CORE/SOURCE_OF_TRUTH.md` is the only authored identity. Do not relocate those strings unless the organization actually moves repositories.

## Why Verification Gate Exists

Code commits, brain reconciliation, and plan cleanup used to ship unevenly. The gate forces a same-session human affirmative after Verification so cleanup and docs cannot race ahead of reviewed outcomes.

## Why No In-Repo `.cursor/`

Tool-specific shadows (`.cursor/`, `.ai/`, `.tmp/`) create competing planning authorities. Skills may be mirrored under the operator’s home tool directories; those mirrors are never authority. Canonical skills live in `SKILLS/`.

## Historical Note

Prior to the 2026-08 brain tighten, binding rules and the sibling table lived in root `GOVERNANCE.md`, skills under `MEMORY/skills/`, runbooks under `MEMORY/runbooks/`, and durable knowledge under `MEMORY/`. Those locations are retired; use the conflict hierarchy in `CORE/SOURCE_OF_TRUTH.md`.
