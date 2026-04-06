# Skill Deployment Runbook

Date: 2026-04-04

## Scope
- This runbook governs deployment of brain-owned reusable skills into tool-local skill folders.
- It applies to shared ecosystem skills that should work across Cursor and Codex.

## Canonical Authority
- Canonical registry: `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md`
- Canonical skill payloads:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/laravel-simplifier/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/react-native-best-practices/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/nextjs-best-practices/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/solid/SKILL.md`

## Deployment Rule
- The brain-owned copy is authoritative.
- Tool-local files are mirrors only.
- `AGENTS.md` should route to the brain-owned copy, not to a tool-local path.
- If a skill includes supporting files such as `references/*.md`, mirror the full skill directory, not just `SKILL.md`.

## Mirror Targets

### Cursor
- `/Users/apache/.cursor/skills/laravel-simplifier/SKILL.md`
- `/Users/apache/.cursor/skills/react-native-best-practices/SKILL.md`
- `/Users/apache/.cursor/skills/nextjs-best-practices/SKILL.md`
- `/Users/apache/.cursor/skills/solid/SKILL.md`

### Codex
- `/Users/apache/.codex/skills/laravel-simplifier/SKILL.md`
- `/Users/apache/.codex/skills/react-native-best-practices/SKILL.md`
- `/Users/apache/.codex/skills/nextjs-best-practices/SKILL.md`
- `/Users/apache/.codex/skills/solid/SKILL.md`

## Update Workflow
1. Update the canonical brain copy under `MEMORY/skills/`.
2. Update `MEMORY/agent-skills-registry.md` if provenance, scope, trigger, or deployment state changed.
3. Mirror the updated file into Cursor and Codex.
4. Verify mirror contents match the canonical copy.
5. Update `MEMORY/change-log.md` and the relevant task report.

## Verification Rule
- Verification should compare each tool-local mirror against the canonical brain copy.
- For package-style skills, verification should compare all mirrored files under the skill directory, not only `SKILL.md`.
- If a mirror diverges, re-copy the brain-owned version instead of editing the mirror by hand.

## Current Skills
- `laravel-simplifier`
- `react-native-best-practices`
- `nextjs-best-practices`
- `solid`
