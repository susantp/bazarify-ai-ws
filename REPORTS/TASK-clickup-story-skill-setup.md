# Task Report

## Title
Add governed ClickUp story skill to the brain

## Implementation Summary

- Added the canonical `clickup-story` skill under `SKILLS/clickup-story/`.
- Added `agents/openai.yaml` metadata for product discovery and implicit routing.
- Added `KNOWLEDGE/CLICKUP_WORKFLOW.md` covering ClickUp hierarchy, List ownership, repository/release boundaries, reconciliation, closure, and connector safety.
- Registered the skill in `INDEXES/skills.md`, `AGENTS.md`, and `CORE/CONTEXT_ROUTER.md`.
- Added provenance and mirror verification to `RUNBOOKS/skill-deployment.md` and recorded the change in `MEMORY/change-log.md`.

## Confirmed Facts and Adaptations

- The supplied attachment was truncated, so the canonical skill preserves its visible intent and reconstructs the missing completion/response guidance from the active brain workflow.
- The active connector's descriptors remain authoritative; the skill does not hard-code guessed ClickUp API arguments.
- The existing brain uses `SKILLS/`, `INDEXES/`, `RUNBOOKS/`, and `KNOWLEDGE/` as the canonical touchpoints; the supplied references to absent legacy paths were adapted to these locations.

## Verification

- Frontmatter structure and required skill metadata were checked locally.
- Cursor and Codex `SKILL.md` and `agents/openai.yaml` mirrors compare byte-for-byte with the canonical files.
- The upstream validator could not execute because its Python environment lacks `PyYAML`; the brain now provides an equivalent Bun-native validator using `Bun.YAML.parse` instead of adding a Python dependency.
