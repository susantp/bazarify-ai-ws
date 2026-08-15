# Agent Skills Registry

Canonical registry for reusable cross-tool skills owned by this brain workspace.

## Authority
- Canonical skill payloads: `SKILLS/<skill-id>/SKILL.md` (some skills include supporting files under `SKILLS/<skill-id>/references/`).
- Cursor and Codex copies are mirrors, never authority.
- `AGENTS.md` routes to the canonical brain copy, not a tool-local path.
- Provenance, derivation notes, mirror paths, and mirror verification dates live in `RUNBOOKS/skill-deployment.md`.
- Older reports and change-log entries may mention retired `MEMORY/...` paths; those are historical records, not active skill authority or routing.

## Update Rule
When a brain-owned skill is added, changed, renamed, or re-routed: update `SKILLS/<id>/SKILL.md`, this registry, `RUNBOOKS/skill-deployment.md`, `AGENTS.md` routing (if task-routing behavior changed), and record in `MEMORY/change-log.md`.

## Registered Skills

| id | scope | canonical path | trigger |
|---|---|---|---|
| `laravel-simplifier` | Laravel/PHP cleanup, simplification, polish, review of recently modified code without behavior change. Also carries a universal PHP `@throws` audit checklist applied on every PHP edit. | `SKILLS/laravel-simplifier/SKILL.md` | Sibling Laravel/PHP task focused on simplification, polish, or review of modified code while preserving behavior; on every PHP edit for the `@throws` audit. |
| `react-native-best-practices` | React Native / Expo best-practices review, performance work, polish, review of recently modified app code without behavior change. | `SKILLS/react-native-best-practices/SKILL.md` | Sibling React Native / Expo task focused on best practices, performance, or non-behavioral cleanup / polish. |
| `nextjs-best-practices` | Next.js best-practices review, performance, App Router / server-client boundary work, polish. Also owns the Server/Client Boundary Audit, Shared Component API Contracts, React Child Key Discipline, and Navigation Information Architecture checklists applied on every `.tsx` edit. | `SKILLS/nextjs-best-practices/SKILL.md` | Sibling Next.js task focused on best practices / performance / polish; on every `.tsx` edit for the boundary + shared-component audits; on any navigable-surface edit for the navigation IA audit. |
| `deprecation-migration` | Zero-tolerance enforcement for deprecated APIs across every Bazarify codebase (TypeScript, PHP/Laravel, Next.js, React Native/Expo). Maintains per-stack migration maps agents consult and extend. | `SKILLS/deprecation-migration/SKILL.md` | Any diagnostic surfacing a deprecation (TS `TS6387`, ESLint `deprecation/deprecation`, PHPStan `deprecatedMethod`, PHP `E_USER_DEPRECATED`, Laravel framework deprecations, JSDoc / Kotlin / Swift `@deprecated`); touching a file that already uses deprecated symbols; major-version library upgrade. |
| `api-envelope-contract` | Client-side Zod schemas for the shared Bazarify envelope (`data + metaData`) must reflect the widest runtime shape the backend can emit; covers every TypeScript sibling that parses the envelope. Pre-merge checklist + PHP -> Zod mapping. | `SKILLS/api-envelope-contract/SKILL.md` | Adding, widening, narrowing, or debugging a Zod schema that parses a Bazarify backend response; schema-validation failure at `metaData.*` or `data.payload`; `z.prettifyError(...)` output pointing into `metaData.*`. |
| `residue-cleanup` | Zero-residue policy at task close across every sibling repository. Detects orphaned schemas / types / helpers / components / pages, dead aliases, unpaired `REPORTS/TASK-*`, unowned `TODO` / `FIXME`, placeholder routes. | `SKILLS/residue-cleanup/SKILL.md` | Before closing any task in any sibling repository; proactively mid-task when a rewrite replaces a planned-consumer call site with inline logic. |
| `shadcn-ui` | Install, compose, and customize shadcn/ui primitives via the shadcn CLI as the source of truth. Covers `components.json`, theming, registry authoring, MCP integration. | `SKILLS/shadcn-ui/SKILL.md` | Sibling Next.js / React repo with `components.json` adds / upgrades / edits any file under `@/components/ui/*`; composes a new primitive; onboards shadcn in a new repo; touches theming / CSS variables / base colors / icon library managed by shadcn. |
| `solid` | SOLID-oriented refactoring, TDD, clean-code review, testing strategy, debugging, architecture / design guidance in TypeScript codebases. | `SKILLS/solid/SKILL.md` | Sibling TypeScript work about SOLID refactoring, code quality, tests, debugging, or architecture / design. |
| `building-native-ui` | Expo Router native UI (stacks, tabs, modals, presentation semantics, native tabs). | `SKILLS/building-native-ui/SKILL.md` | Expo Router UI work in a sibling Expo repo. |
| `expo-api-routes` | Expo Router API routes + EAS Hosting. | `SKILLS/expo-api-routes/SKILL.md` | Expo Router API route authoring / debugging in a sibling Expo repo. |
| `expo-cicd-workflows` | EAS workflow YAML for Expo CI/CD. | `SKILLS/expo-cicd-workflows/SKILL.md` | CI/CD / workflow edits under `.eas/workflows/` in a sibling Expo repo. |
| `expo-deployment` | Deploying Expo apps (iOS / Android / web / API routes). | `SKILLS/expo-deployment/SKILL.md` | Expo deployment work for a sibling Expo repo. |
| `expo-dev-client` | Build and distribute Expo dev clients (local + TestFlight). | `SKILLS/expo-dev-client/SKILL.md` | Dev-client build / distribution tasks in a sibling Expo repo. |
| `expo-module` | Expo native modules and views via the Expo Modules API (Swift, Kotlin, TypeScript). | `SKILLS/expo-module/SKILL.md` | Authoring / editing native modules for a sibling Expo repo. |
| `expo-tailwind-setup` | Tailwind CSS v4 + react-native-css + NativeWind v5 setup for Expo. | `SKILLS/expo-tailwind-setup/SKILL.md` | Tailwind setup / upgrade in a sibling Expo repo. |
| `expo-ui-jetpack-compose` | `@expo/ui/jetpack-compose` (Jetpack Compose views and modifiers). | `SKILLS/expo-ui-jetpack-compose/SKILL.md` | Jetpack Compose usage in a sibling Expo repo. |
| `expo-ui-swift-ui` | `@expo/ui/swift-ui` (SwiftUI views and modifiers). | `SKILLS/expo-ui-swift-ui/SKILL.md` | SwiftUI usage in a sibling Expo repo. |
| `native-data-fetching` | Fetch / React Query / SWR / error handling / caching / offline / Expo Router data loaders. | `SKILLS/native-data-fetching/SKILL.md` | Any network request / API call / data fetching in a sibling Expo repo. |
| `upgrading-expo` | Expo SDK version upgrades and dependency remediation. | `SKILLS/upgrading-expo/SKILL.md` | Expo SDK upgrades in a sibling Expo repo. |
| `use-dom` | Expo DOM components (run web code in a webview on native; as-is on web). | `SKILLS/use-dom/SKILL.md` | Incremental web -> native migration / DOM component usage in a sibling Expo repo. |
| `clickup-story` | Repository-aware ClickUp story, work-item, bug, and lifecycle management with acceptance criteria, hierarchy, metadata, due dates, and completion evidence. | `SKILLS/clickup-story/SKILL.md` | Creating or updating ClickUp stories, tasks, tickets, bugs, user stories, child work items, due dates, statuses, bodies, comments, or closure. |
