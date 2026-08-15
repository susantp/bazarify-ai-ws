# Brain-Owned Skill Copies

This directory stores the canonical reusable skill payloads owned by this brain workspace.

## Rules
- Each skill lives at `SKILLS/<skill-id>/SKILL.md`.
- Skills may also include supporting files such as `references/*.md` under the same skill directory.
- These copies are authoritative for future agent routing in this workspace.
- Tool-local copies in Cursor or Codex are mirrors only.
- Canonical registry and provenance live in `INDEXES/skills.md`.
- Deployment and re-sync steps live in `RUNBOOKS/skill-deployment.md`.
- Brain-local skill metadata validation runs with `bun run validate:skill -- SKILLS/<skill-id>` and uses Bun's built-in YAML parser; Python/PyYAML is not required.
