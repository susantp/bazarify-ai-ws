---
name: deprecation-migration
description: Enforce zero-tolerance for deprecated APIs across every Bazarify sibling repository (backend, bazzarify-vendor, bazzarify-consumer, bazzarify-app, bazzarify-docker, and any future sibling regardless of language or framework). Use whenever a diagnostic surfaces a `@deprecated` symbol (TypeScript TS6387, ESLint `deprecation/deprecation`, PHPStan `deprecatedMethod`, PHP `E_USER_DEPRECATED`, Laravel framework deprecations, JSDoc `@deprecated`, Kotlin/Swift `@Deprecated`) or when a task touches a file that uses deprecated APIs. This skill is mandatory — not best-effort.
---

# Deprecation Migration

Deprecated APIs are not optional cleanup. They are merge-blocking correctness signals. This skill exists because agents in this brain have repeatedly shipped deprecated usage (Zod v4 `ZodError.prototype.flatten()`, among others) despite binding deprecation discipline in `CORE/DIRECTIVES.md` / `KNOWLEDGE/INVARIANTS.md`, producing silent failures in production (e.g. schema error logs serializing as `{}` and burying real bugs).

## Scope

This skill binds every Bazarify sibling repository, not just the one where a given deprecation was first observed. The triggering bug that motivated the skill was in `bazzarify-vendor` (Zod v4), but the rule is scope-symmetric across the ecosystem:

- `bazzarify-vendor` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x / Tailwind 4.x vendor portal.
- `backend` — Laravel/PHP backend sibling (git root at `/Users/apache/techbizz/bazzarify-docker/src/backend`, remote `susantp/ecommerce.git`). Stack: PHP 8.4+, Laravel 12.x, Laravel Octane 2.x on FrankenPHP. Serves both the vendor and admin API surfaces. Peer sibling to the TS/mobile siblings, NOT a subpath of `bazzarify-docker`.
- `bazzarify-docker` — docker orchestration + compose sibling; co-locates the `backend` repo at `src/backend/` purely as a working-tree convenience. Owns infra (`docker-compose-dev.yaml`, service configs). Authoritative layout: `CORE/SOURCE_OF_TRUTH.md` -> Sibling Repository Layout.
- `bazzarify-consumer` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x storefront.
- `bazzarify-app` — Expo SDK 54.x / React Native 0.81.x / React 19.x / TypeScript 5.9.x / Zod 4.x mobile app (native Kotlin/Swift modules).
- Any future Bazarify sibling regardless of language or framework — the diagnostic class its language server, linter, or compiler emits becomes the authoritative merge-blocker, and its stack gets a new section in the per-stack migration map below on first encounter.

A deprecation observed in one repo never gives other repos a pass on their own deprecations. If you edit a file in any of the siblings above and your tooling flags a deprecation, this skill applies.

## Core rule

- Any language-server / type-checker / linter / runtime deprecation warning in a diff is a blocker. Fix before shipping.
- Never author, copy-paste, or preserve a deprecated symbol in new code. If the stack exposes a supported replacement, the replacement is mandatory.
- If you see a strikethrough in an editor or a `@deprecated` JSDoc / annotation, treat it as if the call will be removed in the next release — because that is the contract of the tag.

## Mandatory pre-merge checklist

1. **Run the type checker with no deprecation suppression.** TypeScript: `tsc --noEmit` must be clean of `TS6387` ("deprecated symbol used"). Do not silence via `// @ts-expect-error` or `// @ts-ignore`.
2. **Grep the diff for deprecated-symbol signatures.** For each stack the repo uses, run the quick-recipe below against your changed files and confirm zero matches.
3. **Confirm the replacement from primary source.** Open the upstream changelog / docs for the library's current major version (not StackOverflow, not training data) and record the replacement path in the per-stack migration map below. Extend the map if the replacement is not already listed.
4. **Migrate every deprecated call site in a touched file.** If your task edits `foo.ts` and that file has 8 calls to a deprecated symbol, migrate all 8 — not just the line you added. Partial migrations leave a time-bomb for the next agent.
5. **Verify the replacement actually produces useful output.** Deprecated functions sometimes return hollow values at runtime (e.g. `ZodError.flatten()` returning `{}` in certain Zod v4 paths, Laravel `Str::plural` + inflector edge cases). Exercise the path once (manual smoke or test) and confirm the replacement surfaces the signal the deprecated call was suppressing.

## Quick detection recipes

```bash
# TypeScript — run from repo root
./node_modules/.bin/tsc --noEmit 2>&1 | rg TS6387

# Diff-scoped grep against known-deprecated Zod v4 instance methods
git diff --name-only | xargs rg -n '\.error\.(flatten|format)\b|ZodError\.prototype\.flatten'

# PHP — find deprecated symbol uses in the diff
git diff --name-only | xargs rg -n '@deprecated|trigger_error\(.*E_USER_DEPRECATED'

# Laravel — check package migration notes before upgrading
composer outdated --direct --strict
```

## Per-stack migration maps (extend; do not delete entries)

### Zod v4 (applies to every sibling using `zod@4.x`)

| Deprecated | Replacement | Notes |
| --- | --- | --- |
| `parsed.error.flatten()` | `z.flattenError(err)` (drop-in) or **`z.prettifyError(err)`** for logs | `prettifyError` returns a path-grouped human-readable string; in practice the single best log format for schema failures in server actions. |
| `parsed.error.format()` | `z.treeifyError(err)` | Hierarchical/tree error representation. |
| `parsed.error.errors` | `parsed.error.issues` | Flat list of `$ZodIssue`. |
| `new ZodError(issues).addIssue(...)` | Construct a new error with the combined issues array | Mutation of issues array is deprecated. |

Import path is always `import { z } from "zod"`; these are named exports of the top-level namespace.

Canonical log pattern used across the ecosystem:

```ts
import { z } from "zod";

const parsed = Schema.safeParse(input);
if (!parsed.success) {
  console.error("[marker]", z.prettifyError(parsed.error));
  throw new Error("Schema validation failed.");
}
```

Never log `parsed.error` directly and never log `parsed.error.flatten()`. Both are brittle (the former loses structure across process boundaries, the latter is deprecated and has produced `{}` in production logs in this ecosystem).

### Laravel / PHP (applies to `backend`)

| Deprecated | Replacement | Notes |
| --- | --- | --- |
| `$request->get('x')` | `$request->input('x')` | Symfony `ParameterBag::get` is deprecated in favor of Laravel's `InteractsWithInput::input`. See `MEMORY/change-log.md` 2026-04-14. |
| `bcrypt($plain)` in app code | `Hash::make($plain)` | Facade route is current, `bcrypt()` is a thin helper that is discouraged for new code. |
| Doctrine inflector functions imported directly | `Str::` facade / `Illuminate\Support\Pluralizer` | Laravel wraps the correct inflector by default. |

Cross-reference `SKILLS/laravel-simplifier/SKILL.md` for the Laravel-specific `@throws` and deprecation-audit checklist.

### Next.js 16+ / React 19+

| Deprecated | Replacement | Notes |
| --- | --- | --- |
| Sync `cookies()` / `headers()` / `params` / `searchParams` in route handlers and Server Components | `await cookies()` / `await headers()` / `await params` | Sync access still compiles but logs runtime deprecation warnings in Next 15+. Must be migrated. |
| `getStaticProps` / `getServerSideProps` in new code | App Router Server Components + `fetch()` + `cache`/`next.revalidate` | Pages Router data methods are not deleted but must not be introduced in new code. |

### React Native / Expo

See `SKILLS/upgrading-expo/SKILL.md` for SDK-specific deprecations (legacy Async Storage path, expo-module replacements, etc.). Extend this table when encountering a new deprecation during an Expo upgrade.

## When to extend the map

When you encounter a deprecated symbol that is **not** in the tables above:

1. Resolve it in the current PR (do not ship the deprecated call).
2. Add a row to the relevant per-stack table with the upstream-documented replacement.
3. Reference the upstream source (link to changelog entry / docs / source permalink) in the row "Notes" column.
4. Update `MEMORY/change-log.md` with a one-line note so the next agent sees the new entry exists.

This turns every deprecation encounter into a brain upgrade, so the same class of bug cannot recur.

## Common antipatterns

- **Silencing the diagnostic.** `// @ts-expect-error deprecated` or `// eslint-disable-next-line deprecation/deprecation` is not a fix; it hides the signal and leaves a time-bomb for the next major upgrade. Only acceptable when upstream has genuinely no replacement and the usage is scheduled for removal in the same milestone — document both in the inline comment.
- **Partial migration.** Changing one call site because you touched it and leaving the rest in the same file. Cross-site inconsistency confuses the next reader and invites the same bug to reappear.
- **Deprecated logger calls.** Using `ZodError.flatten()` in an error logger may silently log `{}` instead of the actual issues, burying the real failure. The diagnostic is not a cosmetic nit — it is a reliability signal.
- **Trusting transitive knowledge.** "I remember `flatten()` returning `{fieldErrors, formErrors}`" — version drift makes memory unreliable. Consult the actual library source or its current major-version changelog every time.
- **Shipping the deprecated symbol to the brain.** If you write an example in a report or skill using a deprecated symbol, future agents will copy it. All brain examples must use the current replacement.

## Related brain references

- `KNOWLEDGE/INVARIANTS.md` → "Deprecated API Discipline (2026-04-20)" — the hard invariant this skill enforces.
- `CORE/DIRECTIVES.md` → Deprecated APIs must not be introduced; treat as migration work via this skill.
- `CORE/CONTEXT_ROUTER.md` → Skill Routing — proactive deprecation trigger.
- `SKILLS/laravel-simplifier/SKILL.md` → Laravel-specific deprecation + `@throws` audit.
- `SKILLS/nextjs-best-practices/SKILL.md` → Server/Client boundary + active-state checklists; extend here for Next/React deprecations when encountered.
- `MEMORY/change-log.md` → append a one-line entry whenever this map grows.

## Searchable terms for recall

`deprecation`, `deprecated API`, `TS6387`, `@deprecated`, `E_USER_DEPRECATED`, `migration signal`, `supported replacement`, `zod flatten`, `prettifyError`, `flattenError`, `treeifyError`, `ZodError.issues`, `request->get`, `bcrypt`, `cookies async`, `params async`.
