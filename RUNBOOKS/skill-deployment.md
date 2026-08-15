# Skill Deployment Runbook

Date: 2026-04-06 (initial); updated 2026-04-24 (absorbed mirror metadata and derivation notes from the registry compression).

## Scope
Governs deployment of brain-owned reusable skills into tool-local skill folders. Applies to shared ecosystem skills that work across Cursor and Codex.

## Canonical Authority
- Canonical registry (id + scope + trigger table): `INDEXES/skills.md`.
- Canonical skill payloads: `SKILLS/<skill-id>/SKILL.md` (with `references/` where present).

## Deployment Rule
- Brain-owned copy is authoritative; tool-local files are mirrors only.
- `AGENTS.md` routes to the brain-owned copy, not to a tool-local path.
- For skills with supporting files (`references/*.md`, `scripts/`, reference material), mirror the full skill directory — not only `SKILL.md`.

## Mirror Targets

Every registered skill mirrors to both Cursor and Codex at a matching path. The deployment shape is uniform per tool:

- Cursor: `/Users/apache/.cursor/skills/<skill-id>/SKILL.md`
- Codex:  `/Users/apache/.codex/skills/<skill-id>/SKILL.md`

Skill ids currently deployed (registry is the source of truth; add to both this list and the registry together):

- `laravel-simplifier`
- `react-native-best-practices`
- `nextjs-best-practices`
- `deprecation-migration`
- `api-envelope-contract`
- `residue-cleanup`
- `shadcn-ui`
- `solid`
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
- `clickup-story`

## Update Workflow
1. Update the canonical brain copy under `SKILLS/<skill-id>/`.
2. Update `INDEXES/skills.md` if scope or trigger changed.
3. Update `RUNBOOKS/skill-deployment.md` (this file) if deployment targets or derivation notes changed.
4. Mirror the updated files into `~/.cursor/skills/<skill-id>/` and `~/.codex/skills/<skill-id>/`.
5. Verify mirror contents match the canonical copy byte-for-byte.
6. Update `MEMORY/change-log.md` and the relevant task report.

## Verification Rule
- Verification compares each tool-local mirror against the canonical brain copy.
- For package-style skills, verify all mirrored files under the skill directory, not only `SKILL.md`.
- If a mirror diverges, re-copy the brain-owned version rather than editing the mirror by hand.

## Provenance And Derivation

Compact provenance per skill — mirror install / verification dates follow the mirrored-on column. When a skill is re-derived or its upstream moves, update both provenance and the mirror verification date in the same change.

| id | upstream | derivation note | mirrored on |
|---|---|---|---|
| `laravel-simplifier` | `github.com/laravel/agent-skills/tree/main/laravel` (source `agents/laravel-simplifier.md`) | Concise local adaptation of the upstream Laravel agent file, normalized into portable `SKILL.md` format and stripped of tool-specific `model` and `CLAUDE.md` assumptions. | Cursor + Codex: 2026-04-04. |
| `react-native-best-practices` | `github.com/callstackincubator/agent-skills/tree/main/skills/react-native-best-practices` | Concise local adaptation of Callstack's upstream React Native optimization skill, reduced to a portable core guide for Cursor and Codex reuse. | Cursor + Codex: 2026-04-04. |
| `nextjs-best-practices` | `github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices` | Concise local adaptation of Vercel's React and Next.js performance skill, narrowed into a Next.js-focused portable skill for cross-tool reuse. | Cursor + Codex: 2026-04-04. |
| `deprecation-migration` | Locally authored; no single upstream canonical equivalent. | Authored in response to repeated agent-side authorship of deprecated Zod v4 `ZodError.flatten()` calls despite the generic rule in `AGENTS.md`; formalizes the pre-merge checklist and maintains a per-stack map that agents both consult and extend. | Cursor + Codex: 2026-04-20. |
| `api-envelope-contract` | Locally authored; no single upstream canonical equivalent. | Authored after `[product-import-active-schema]` failed at runtime with `Invalid input at metaData.error` because the client `MetaDataSchema.error` union only covered the happy-path `string \| Record<string, string>` while the backend emits `string \| Record<string, unknown> \| null` (Laravel `ValidationException` -> `Record<string, string[]>`; business-rule errors with mixed-value records). Codifies the pre-merge contract-cross-check and records the authoritative runtime shape. | Cursor + Codex: 2026-04-20. |
| `residue-cleanup` | Locally authored; no single upstream canonical equivalent. | Authored after the bulk-import + navigation-IA session in `bazzarify-vendor` closed with three concrete residues (unused `ProductImportActiveImportErrorSchema`, unused `TMenuItem` alias, unpaired chunk-7 verification report) despite the intent to close clean; formalizes a pre-merge checklist scope-symmetric to the `deprecation-migration` enforcement model. | Cursor + Codex: 2026-04-20. |
| `shadcn-ui` | `ui.shadcn.com/docs/skills`, `ui.shadcn.com/docs/cli`, `ui.shadcn.com/docs/mcp` | Locally authored distillation of shadcn/ui's official CLI-first workflow and skills/MCP integration guidance, normalized into the portable `SKILL.md` format used by sibling repos. | Cursor + Codex: 2026-04-20. |
| `solid` | `github.com/ramziddin/solid-skills/tree/main/skills/solid` | Exact upstream package mirror with supporting reference docs retained under each skill directory's `references/`. | Cursor + Codex: 2026-04-04. |
| `building-native-ui`, `expo-api-routes`, `expo-cicd-workflows`, `expo-deployment`, `expo-dev-client`, `expo-module`, `expo-tailwind-setup`, `expo-ui-jetpack-compose`, `expo-ui-swift-ui`, `native-data-fetching`, `upgrading-expo`, `use-dom` | `github.com/expo/skills/tree/main/plugins/expo/skills` (plugin readme: `github.com/expo/skills/tree/main/plugins/expo`) | Near-exact upstream package mirror copied from Expo's `plugins/expo/skills/` tree with supporting `references/` and `scripts/` directories retained where present; frontmatter minimally normalized for local skill validation compatibility. | Cursor + Codex: 2026-04-06. |
| `clickup-story` | User-provided ClickUp story skill content | Adapted into the brain-owned canonical format and paired with `KNOWLEDGE/CLICKUP_WORKFLOW.md`; active ClickUp MCP descriptors remain authoritative for tool details. | Cursor + Codex: 2026-08-15. |
