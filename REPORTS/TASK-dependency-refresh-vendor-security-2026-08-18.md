# Vendor Dependency Security Refresh — 2026-08-18

## Scope

Refresh the vendor dependency tree as part of the product-authoring implementation, remove the reported vulnerabilities, and persist a repeatable Bun workflow for vendor and consumer repositories. Native Expo maintenance remains governed by `bunx expo-doctor`.

## Inventory and decisions

- Ran `bunx npm-check-updates --target minor --format group` for vendor and consumer.
- Used the inventory as a review queue, not as blanket permission for major or zero-major upgrades.
- Traced advisories with `bun audit --json` and `bun pm why`.
- Removed unused `module-generator` and the unused Quill-based rich-text editor integration.
- Upgraded direct affected packages, including Axios, Next.js, UUID, Tailwind, and the matching Next lint configuration.
- Applied secure nested `brace-expansion` versions through the Bun lockfile and minimatch patches.

## Verification evidence

- `bun audit --json`: `{}`
- `bun install --frozen-lockfile`: passed with no lockfile changes.
- Installed nested versions: `brace-expansion@1.1.18` and `brace-expansion@5.0.9`.
- `bun run format:check`: passed.
- `bun run lint`: passed.
- `bunx tsc --noEmit`: passed after the production build generated Next type files.
- `bun run build`: passed on Next.js 16.3.1.
- `git diff --check`: passed.

## Follow-up boundaries

- Consumer package updates remain inventory-only until consumer-specific tests and build checks are run.
- Mobile uses `bunx expo-doctor`; npm-check-updates output is not sufficient for Expo or React Native upgrades.
- Future dependency work must preserve manifest/lockfile consistency and record audit evidence in brain.
