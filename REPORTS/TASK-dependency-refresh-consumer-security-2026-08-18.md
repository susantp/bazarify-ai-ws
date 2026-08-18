# Consumer Dependency Security Refresh — 2026-08-18

## Scope

Refresh the Bazzarify consumer dependency tree using the established Bun workflow, remove reported vulnerabilities without applying vendor-only changes blindly, and preserve the consumer application's behavior.

## Initial inventory

- Repository: `bazzarify-consumer`, branch `cosmetic`.
- Runtime: Bun `1.3.14`.
- Initial working tree was clean.
- `bunx npm-check-updates --target minor --format group` reported:
  - `@biomejs/biome` `2.5.8 -> 2.5.9`;
  - `@hookform/resolvers` `^5.8.0 -> ^5.9.1`;
  - `next-openapi-gen` `^1.7.3 -> ^1.8.0`.
- `bun install --frozen-lockfile` passed before changes.
- The repository contains both `bun.lock` and `package-lock.json`; Bun is the active package manager and the npm lockfile remains unchanged.

## Initial audit findings

`bun audit --json` identified vulnerable transitive paths in the Babel/ESLint toolchain, minimatch and brace-expansion, Scalar/radix-vue (`defu`, `unhead`), AJV (`fast-uri`), flat-cache (`flatted`), PostCSS (`nanoid`), and tinyglobby/micromatch (`picomatch`). `bun pm why` is used to trace each path before changing its owner or applying a narrowly scoped override.

## Remediation plan

1. Apply the reviewed patch/minor inventory updates.
2. Refresh compatible transitive versions through parent ranges and narrowly scoped Bun overrides where the existing lock is stale.
3. Use minimatch patches only where the dependency range cannot select the fixed brace-expansion release directly.
4. Verify with `bun audit --json`, frozen install, formatting, lint, TypeScript, focused tests if present, production build, and `git diff --check`.
5. Commit the consumer manifest, Bun lockfile, and any security patch files together; do not alter the unrelated npm lockfile.

## Verification evidence

- `bunx npm-check-updates --target minor --format group`: applied the reported Biome, Hook Form resolver, and OpenAPI generator patch/minor updates.
- `bun audit --json`: returned `{}` after the refresh.
- `bun install --frozen-lockfile`: passed with no lockfile changes after the final manifest was settled.
- Resolved security versions include `@babel/core@7.29.7`, `brace-expansion@1.1.18`, `defu@6.1.7`, `fast-uri@3.1.5`, `flatted@3.4.2`, `nanoid@3.3.18`, `picomatch@2.3.2` and `4.0.5`, and `unhead@2.1.17`.
- `bun run format:check`: passed after enabling Biome Tailwind parsing and formatting the existing Tailwind stylesheet mechanically.
- `bun run lint`: passed on the supported ESLint 9/typescript-eslint toolchain.
- `bunx tsc --noEmit`: passed on TypeScript 6.0.3; TypeScript 7 is not currently supported by the installed typescript-eslint API and has removed the repository's `baseUrl` compiler option.
- `bun run build`: completed on Next.js 16.3.1 with the repository's existing `instant = false` opt-outs and `cacheComponents: true`. Next emitted a non-fatal prerender warning for the existing Android-download route's fetch; the route remains dynamic in the build output.
- `git diff --check`: passed in the consumer repository and brain repository during the Verification Gate review.

## Residual-risk policy

No advisory is accepted merely because it is transitive or development-only. If a path cannot be safely upgraded without a broader compatibility decision, stop at the Verification Gate and record the exact owner, impact, and required follow-up.
