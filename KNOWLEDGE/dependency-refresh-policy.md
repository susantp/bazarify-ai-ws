# JavaScript Dependency Refresh Policy

## Scope

This policy applies to the `bazzarify-vendor`, `bazzarify-consumer`, and `bazzarify-app` siblings. It records the agreed inventory and verification tools; it does not authorize blanket upgrades.

## Repository workflows

- Vendor and consumer: use Bun as the package runtime and run `bunx npm-check-updates --target minor --format group` before planning upgrades.
- Vendor and consumer: run `bun audit --json` before and after security work. Trace advisories with `bun pm why <package>` and remove unused vulnerable dependencies where practical.
- Vendor and consumer: preserve the lockfile, run `bun install --frozen-lockfile` after dependency changes, then run formatting, lint, TypeScript, focused tests, and the production build.
- Mobile: use `bunx expo-doctor` for Expo/native compatibility checks; do not treat npm-check-updates output as permission to upgrade Expo or React Native majors.

## Upgrade rules

- Apply security fixes first, separating direct runtime dependencies, direct development dependencies, and transitive dependency paths.
- Use patch/minor updates by default. Review major and zero-major ecosystem upgrades separately because they can change framework or editor behavior.
- Do not suppress an audit result merely because it is transitive or development-only; document the dependency path and either upgrade, remove, replace, or explicitly accept it with owner approval.
- Retain `package.json` and the lockfile in the same commit. Record the audit result and verification evidence in the relevant brain report.

## Current reference

On 2026-08-18, npm-check-updates reported vendor patch/minor opportunities and consumer updates (`@biomejs/biome`, `@hookform/resolvers`, and `next-openapi-gen`). The vendor security refresh and the consumer security refresh are complete; mobile remains a separate Expo compatibility task.

The vendor security pass completed on 2026-08-18. It removed unused `module-generator` and Quill editor dependencies, upgraded the affected Axios, Next.js, UUID, Tailwind, and related toolchain packages, and pinned the vulnerable nested `brace-expansion` paths through the Bun lockfile and minimatch patches. `bun audit --json` returned `{}`, `bun install --frozen-lockfile` completed without changes, and vendor format, ESLint, TypeScript, and production-build checks passed. This does not authorize applying the remaining npm-check-updates inventory wholesale; consumer updates still require their own compatibility and security verification.

The consumer security pass also completed on 2026-08-18. It applied the three npm-check-updates patch/minor updates, pinned vulnerable transitive paths through reviewed Bun overrides and a minimatch patch, and aligned ESLint/TypeScript with the currently supported Next/typescript-eslint toolchain. `bun audit --json` returned `{}`, frozen install, Biome formatting, ESLint, TypeScript, and the Next production build passed. The build retains one non-fatal warning from the pre-existing dynamic Android-download route during Cache Components prerendering; it remains dynamic in the output and requires a separate runtime-focused follow-up if the warning is to be eliminated.
