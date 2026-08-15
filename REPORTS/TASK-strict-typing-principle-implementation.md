# Task Report

## Title
Persist strict typing as a global brain principle

## Gap identified

`CORE/DIRECTIVES.md` already required “strict typing,” but the rule was only a slogan. The brain did not define what strict means across PHP, TypeScript, React Native, transport boundaries, runtime validation, escape hatches, or verification.

## Brain changes

- Linked the binding engineering-quality directive to the canonical invariant.
- Added `Strict Typing and Type Boundary Discipline` to `KNOWLEDGE/INVARIANTS.md`.
- Defined strict-mode preservation, explicit internal types, untrusted-boundary validation, assertion restrictions, PHP `declare(strict_types=1)`, TypeScript strictness, reuse of existing patterns, and required verification.

## Existing patterns confirmed

- The backend already uses `declare(strict_types=1)` in the vendor/auth modules and typed DTO/application boundaries.
- The vendor and mobile TypeScript configurations already use `strict: true`.
- Existing Zod envelope and payload schemas provide the established runtime-validation pattern for TypeScript consumers.

## Verification

- `git diff --check` passes.
- No sibling application code or type-check configuration was changed; this slice only persisted the global brain rule and its report.

## Follow-up correction

- The Bun validator initially relied on ambient `Bun` types without declaring them to the brain TypeScript project, producing the editor error `Cannot find name 'Bun'`.
- Added `@types/bun`, strict `tsconfig.json` with `types: ["bun"]`, local TypeScript tooling, and `node_modules/` ignore coverage.
- Narrowed `Bun.YAML.parse` results through an explicit `YamlMapping` guard; `bun run typecheck` and the validator now pass.
