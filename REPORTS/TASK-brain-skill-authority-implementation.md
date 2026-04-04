# Task Implementation

## Title
Brain-owned skill authority

## Changes Applied
- Added `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md`
- Added `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/README.md`
- Added canonical brain-owned skill copies:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/laravel-simplifier/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/react-native-best-practices/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/nextjs-best-practices/SKILL.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/brain-self-update-policy.md`
- Added `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/skill-deployment.md`
- Installed Codex mirrors:
  - `/Users/apache/.codex/skills/laravel-simplifier/SKILL.md`
  - `/Users/apache/.codex/skills/react-native-best-practices/SKILL.md`
  - `/Users/apache/.codex/skills/nextjs-best-practices/SKILL.md`

## Implementation Notes
- Moved skill authority from tool-local Cursor paths into canonical brain-owned copies under `MEMORY/skills/`.
- Added a registry that records:
  - trigger patterns
  - upstream provenance
  - canonical paths
  - Cursor mirror paths
  - Codex mirror paths
  - derivation notes
  - mirror verification status
- Repointed `AGENTS.md` skill-routing rules to the canonical brain-owned skill copies instead of `~/.cursor/skills/...`.
- Extended the brain self-update policy so future skill inventory/content/deployment changes update the registry, canonical copy, deployment runbook, and change log together.
- Added a dedicated skill deployment runbook so Cursor and Codex mirrors are treated as deployments, not authority.
