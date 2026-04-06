# Task Implementation

## Title
Expo skills install and auto-routing

## Changes Applied
- Added canonical brain-owned packages under `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/` for:
  - `building-native-ui`
  - `expo-api-routes`
  - `expo-cicd-workflows`
  - `expo-deployment`
  - `expo-dev-client`
  - `expo-module`
  - `expo-tailwind-setup`
  - `expo-ui-jetpack-compose`
  - `expo-ui-swift-ui`
  - `native-data-fetching`
  - `upgrading-expo`
  - `use-dom`
- Retained upstream package support files:
  - `references/*.md` where present
  - `scripts/*` for `expo-cicd-workflows`
- Added Cursor mirror packages under `/Users/apache/.cursor/skills/`
- Added Codex mirror packages under `/Users/apache/.codex/skills/`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/agent-skills-registry.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/skill-deployment.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`

## Implementation Notes
- Treated `https://github.com/expo/skills` as an upstream package of multiple skills rather than trying to collapse it into one synthetic local skill.
- Installed the Expo plugin skill set from `plugins/expo/skills/` as direct package mirrors so the upstream skill bodies, references, and helper scripts remain intact.
- Skipped `init_skill.py` because this was not a new skill authored from scratch; it was an upstream package import into the existing brain-owned skill system.
- Added one routing rule in `AGENTS.md` for Expo-specific task classes while leaving the broader `react-native-best-practices` rule in place for generic polish and performance work.
- Applied the minimum portability fixes required by the local validator:
  - removed unsupported `version:` frontmatter keys from imported skills
  - normalized `expo-ui-jetpack-compose` and `expo-ui-swift-ui` frontmatter names to kebab-case
  - quoted the Expo UI skill descriptions so the YAML frontmatter parses correctly
