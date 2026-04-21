# Agent Skills Registry

This file is the canonical registry for reusable cross-tool skills owned by this brain workspace.

## Authority
- Canonical skill payloads live under `MEMORY/skills/<skill-id>/SKILL.md`.
- Some skills also include supporting files such as `references/*.md` under `MEMORY/skills/<skill-id>/`.
- Tool-local skill files in Cursor or Codex are mirrors, not sources of truth.
- Upstream repositories remain provenance references, not runtime authority.
- `AGENTS.md` should route to the canonical brain copy, not a tool-local path.

## Update Rule
- When a brain-owned skill is added, changed, renamed, or re-routed:
  - update the canonical copy in `MEMORY/skills/`
  - update this registry
  - update `MEMORY/runbooks/skill-deployment.md` if deployment steps or targets changed
  - update `AGENTS.md` if task-routing behavior changed
  - record the change in `MEMORY/change-log.md`

## Registered Skills

### `laravel-simplifier`
- Scope:
  - Laravel and PHP cleanup, simplification, polish, and review of recently modified code without intended behavior change
- Trigger pattern:
  - use when sibling Laravel/PHP work is focused on simplification, polish, or review of modified code while preserving behavior
- Upstream source:
  - package: `https://github.com/laravel/agent-skills/tree/main/laravel`
  - source file: `https://raw.githubusercontent.com/laravel/agent-skills/main/laravel/agents/laravel-simplifier.md`
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/laravel-simplifier/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/laravel-simplifier/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/laravel-simplifier/SKILL.md`
- Derivation note:
  - concise local adaptation of the upstream Laravel agent file, normalized into portable `SKILL.md` format and stripped of tool-specific `model` and `CLAUDE.md` assumptions
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-04
  - Codex: installed and verified against the brain copy on 2026-04-04

### `react-native-best-practices`
- Scope:
  - React Native and Expo best-practices review, performance work, polish, and review of recently modified app code without intended behavior change
- Trigger pattern:
  - use when sibling React Native/Expo work is focused on best practices, performance, or non-behavioral cleanup/polish
- Upstream source:
  - package: `https://github.com/callstackincubator/agent-skills/tree/main/skills/react-native-best-practices`
  - source file: `https://raw.githubusercontent.com/callstackincubator/agent-skills/main/skills/react-native-best-practices/SKILL.md`
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/react-native-best-practices/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/react-native-best-practices/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/react-native-best-practices/SKILL.md`
- Derivation note:
  - concise local adaptation of Callstack's upstream React Native optimization skill, reduced to a portable core guide for Cursor and Codex reuse
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-04
  - Codex: installed and verified against the brain copy on 2026-04-04

### `nextjs-best-practices`
- Scope:
  - Next.js best-practices review, performance work, App Router/server-client boundary work, polish, and review of recently modified app code without intended behavior change
- Trigger pattern:
  - use when sibling Next.js work is focused on best practices, performance, or non-behavioral cleanup/polish
- Upstream source:
  - package: `https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices`
  - source file: `https://raw.githubusercontent.com/vercel-labs/agent-skills/main/skills/react-best-practices/SKILL.md`
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/nextjs-best-practices/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/nextjs-best-practices/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/nextjs-best-practices/SKILL.md`
- Derivation note:
  - concise local adaptation of Vercel's React and Next.js performance skill, narrowed into a Next.js-focused portable skill for cross-tool reuse
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-04
  - Codex: installed and verified against the brain copy on 2026-04-04

### `deprecation-migration`
- Scope:
  - Enforce zero-tolerance for deprecated APIs across every Bazarify codebase (TypeScript, PHP/Laravel, Next.js, React Native/Expo); includes per-stack migration maps (currently Zod v4, Laravel/PHP, Next.js 15+, Expo) that agents must consult and extend
- Trigger pattern:
  - use proactively when any diagnostic surfaces a deprecation warning (TypeScript `TS6387`, ESLint `deprecation/deprecation`, PHPStan `deprecatedMethod`, PHP `E_USER_DEPRECATED`, JSDoc/annotation `@deprecated`), when touching a file that already uses deprecated symbols, or when upgrading a library's major version
- Upstream source:
  - locally authored; no single upstream canonical equivalent
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/deprecation-migration/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/deprecation-migration/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/deprecation-migration/SKILL.md`
- Derivation note:
  - authored in response to repeated agent-side authorship of deprecated Zod v4 `ZodError.flatten()` calls despite the generic rule in `AGENTS.md`; formalizes the pre-merge checklist and maintains a per-stack map that agents both consult and extend
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-20
  - Codex: installed and verified against the brain copy on 2026-04-20

### `api-envelope-contract`
- Scope:
  - Enforce that client-side Zod schemas for the shared Bazarify API envelope (`{ data: { message, payload }, metaData: { error, errorCode, executionTime } }`) reflect the widest possible runtime shape the backend can emit — including every branch of the global exception handler at `bazzarify-docker/src/backend/bootstrap/app.php` and every path of `MetaDataDTO` (`bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php`). Applies to every Bazarify TypeScript sibling that consumes the envelope (`bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling)
- Trigger pattern:
  - use whenever adding, widening, narrowing, or debugging a Zod schema that parses a response from the Bazarify backend, especially when a schema-validation failure surfaces at `metaData.*` or `data.payload`, or whenever a `z.prettifyError(...)` output points at a path inside `metaData.*`
- Upstream source:
  - locally authored; no single upstream canonical equivalent
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/api-envelope-contract/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/api-envelope-contract/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/api-envelope-contract/SKILL.md`
- Derivation note:
  - authored after `[product-import-active-schema]` failed at runtime with `"Invalid input at metaData.error"` because the client `MetaDataSchema.error` union only covered the happy-path `string | Record<string, string>` while the backend at runtime emits `string | Record<string, unknown> | null` (Laravel `ValidationException` → `Record<string, string[]>`; business-rule errors like `assertNoActiveImportForStore` → mixed-value records). Codifies the pre-merge contract-cross-check and records the authoritative runtime shape
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-20
  - Codex: installed and verified against the brain copy on 2026-04-20

### `residue-cleanup`
- Scope:
  - Enforce a zero-residue policy at task close across every Bazarify sibling repository (`bazzarify-vendor`, `bazzarify-docker`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling regardless of language or framework); detect orphaned schemas/types/helpers/components/pages, backward-compat aliases with zero non-self consumers, unpaired `REPORTS/TASK-*` artifacts, session-authored `TODO`/`FIXME` without owner, and placeholder routes/stubs introduced during the session
- Trigger pattern:
  - use before closing any task in any sibling repository; also use proactively mid-task when a rewrite replaces a planned-consumer call site with inline logic, leaving the originally-intended schema/type/helper without a consumer
- Upstream source:
  - locally authored; no single upstream canonical equivalent
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/residue-cleanup/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/residue-cleanup/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/residue-cleanup/SKILL.md`
- Derivation note:
  - authored after the bulk-import + navigation-IA session in `bazzarify-vendor` closed with three concrete residues (unused `ProductImportActiveImportErrorSchema`, unused `TMenuItem` alias, unpaired chunk-7 verification report) despite the intent to close clean; formalizes a pre-merge checklist scope-symmetric to the `deprecation-migration` enforcement model
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-20
  - Codex: installed and verified against the brain copy on 2026-04-20

### `shadcn-ui`
- Scope:
  - Install, compose, and customize shadcn/ui components in sibling Next.js/React repositories using the shadcn CLI as the source of truth; also covers `components.json`, theming, registry authoring, and the shadcn MCP/skills integration
- Trigger pattern:
  - use when a task in a sibling Next.js/React repo with a `components.json` adds, upgrades, or edits any primitive under `@/components/ui/*`, composes a new shadcn primitive, onboards shadcn in a new repo, or touches theming/CSS variables/base colors/icon library related to shadcn
- Upstream source:
  - docs: `https://ui.shadcn.com/docs/skills`
  - CLI docs: `https://ui.shadcn.com/docs/cli`
  - MCP docs: `https://ui.shadcn.com/docs/mcp`
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/shadcn-ui/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/shadcn-ui/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/shadcn-ui/SKILL.md`
- Derivation note:
  - locally authored distillation of shadcn/ui's official CLI-first workflow and skills/MCP integration guidance, normalized into the portable `SKILL.md` format used by sibling repos
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-20
  - Codex: installed and verified against the brain copy on 2026-04-20

### `solid`
- Scope:
  - SOLID-oriented refactoring, TDD, clean-code review, testing strategy, debugging, and architecture/design guidance for sibling TypeScript codebases in this ecosystem
- Trigger pattern:
  - use when sibling TypeScript repo work is about SOLID refactoring, code quality, tests, debugging, or architecture/design decisions
- Upstream source:
  - package: `https://github.com/ramziddin/solid-skills/tree/main/skills/solid`
  - source file: `https://raw.githubusercontent.com/ramziddin/solid-skills/main/skills/solid/SKILL.md`
- Canonical brain copy:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/solid/SKILL.md`
- Cursor mirror:
  - `/Users/apache/.cursor/skills/solid/SKILL.md`
- Codex mirror:
  - `/Users/apache/.codex/skills/solid/SKILL.md`
- Derivation note:
  - exact upstream package mirror with supporting reference docs retained under each skill directory's `references/`
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-04
  - Codex: installed and verified against the brain copy on 2026-04-04

### Expo upstream package (`expo/skills`)
- Scope:
  - Expo-specific implementation guidance for sibling Expo repositories covering native UI, Expo Router API routes, network/data fetching, EAS deployment and workflows, dev clients, SDK upgrades, Expo native modules, Tailwind setup, DOM components, and Expo UI packages
- Trigger pattern:
  - use when sibling Expo work maps to one of the imported upstream Expo skill domains and the task is implementation, setup, debugging, deployment, or upgrade guidance rather than generic React Native best-practice polish
- Upstream source:
  - package: `https://github.com/expo/skills/tree/main/plugins/expo/skills`
  - plugin readme: `https://github.com/expo/skills/tree/main/plugins/expo`
- Canonical brain copies:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/building-native-ui/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-api-routes/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-cicd-workflows/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-deployment/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-dev-client/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-module/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-tailwind-setup/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-ui-jetpack-compose/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/expo-ui-swift-ui/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/native-data-fetching/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/upgrading-expo/SKILL.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/skills/use-dom/SKILL.md`
- Cursor mirrors:
  - `/Users/apache/.cursor/skills/building-native-ui/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-api-routes/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-cicd-workflows/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-deployment/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-dev-client/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-module/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-tailwind-setup/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-ui-jetpack-compose/SKILL.md`
  - `/Users/apache/.cursor/skills/expo-ui-swift-ui/SKILL.md`
  - `/Users/apache/.cursor/skills/native-data-fetching/SKILL.md`
  - `/Users/apache/.cursor/skills/upgrading-expo/SKILL.md`
  - `/Users/apache/.cursor/skills/use-dom/SKILL.md`
- Codex mirrors:
  - `/Users/apache/.codex/skills/building-native-ui/SKILL.md`
  - `/Users/apache/.codex/skills/expo-api-routes/SKILL.md`
  - `/Users/apache/.codex/skills/expo-cicd-workflows/SKILL.md`
  - `/Users/apache/.codex/skills/expo-deployment/SKILL.md`
  - `/Users/apache/.codex/skills/expo-dev-client/SKILL.md`
  - `/Users/apache/.codex/skills/expo-module/SKILL.md`
  - `/Users/apache/.codex/skills/expo-tailwind-setup/SKILL.md`
  - `/Users/apache/.codex/skills/expo-ui-jetpack-compose/SKILL.md`
  - `/Users/apache/.codex/skills/expo-ui-swift-ui/SKILL.md`
  - `/Users/apache/.codex/skills/native-data-fetching/SKILL.md`
  - `/Users/apache/.codex/skills/upgrading-expo/SKILL.md`
  - `/Users/apache/.codex/skills/use-dom/SKILL.md`
- Derivation note:
  - near-exact upstream package mirror copied from Expo's `plugins/expo/skills/` tree with supporting `references/` and `scripts/` directories retained where present; frontmatter was minimally normalized where required for local skill validation compatibility
- Mirror status:
  - Cursor: installed and verified against the brain copy on 2026-04-06
  - Codex: installed and verified against the brain copy on 2026-04-06
