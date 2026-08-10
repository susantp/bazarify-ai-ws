---
name: residue-cleanup
description: Enforce a zero-residue policy at task close across every Bazarify sibling repository (backend, bazzarify-vendor, bazzarify-consumer, bazzarify-app, bazzarify-docker, and any future sibling). Use before closing any task to confirm that no orphaned schemas, types, helpers, components, pages, backward-compat aliases, session-authored `TODO`/`FIXME` without an owner, or unpaired `REPORTS/TASK-*` artifacts remain. This skill is mandatory — symmetric in enforcement weight to `deprecation-migration`.
---

# Residue Cleanup

Residue is session-authored code that outlives the call site that motivated it. It is a correctness defect, not a stylistic concern: orphaned symbols turn silent when the rewrite that was supposed to consume them took an inline path instead, and the next agent can no longer tell whether the orphan is "the canonical shape" or "dead code the last agent forgot". This skill exists because the bulk-import + navigation-IA session in `bazzarify-vendor` closed with three concrete residues (an unused `ProductImportActiveImportErrorSchema`, an unused `TMenuItem` alias, and an unpaired chunk-7 verification report) despite the intent to close clean — the brain needed an explicit pre-merge procedure, not just a general operating rule.

## Scope

This skill binds every Bazarify sibling repository, regardless of the stack where the triggering session lived:

- `bazzarify-vendor` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x / Tailwind 4.x vendor portal.
- `backend` — Laravel/PHP backend sibling (git root at `/Users/apache/techbizz/bazzarify-docker/src/backend`, remote `susantp/ecommerce.git`). Stack: PHP 8.4+, Laravel 12.x, Laravel Octane 2.x on FrankenPHP. Serves both vendor and admin API surfaces. Peer sibling, not a subpath of `bazzarify-docker`.
- `bazzarify-docker` — docker orchestration + compose sibling; co-locates the `backend` repo at `src/backend/` for dev convenience. Owns infra files only. Authoritative layout: `CORE/SOURCE_OF_TRUTH.md` -> Sibling Repository Layout.
- `bazzarify-consumer` — Next.js 16.x / React 19.x / TypeScript 6.x / Zod 4.x storefront.
- `bazzarify-app` — Expo SDK 54.x / React Native 0.81.x / React 19.x / TypeScript 5.9.x / Zod 4.x mobile app (native Kotlin/Swift modules).
- Any future Bazarify sibling regardless of language or framework — residue is a cross-language defect class, and its detection recipe goes into the per-stack map below on first encounter.

## Core Rule

A task closes clean or it does not close. A symbol introduced during the session that ends without a consumer outside its declaring file is a merge-blocker: either wire it into the call site that motivated it, or delete it in the same PR. Backward-compat aliases with zero non-self consumers, unpaired `REPORTS/TASK-*` artifacts, placeholder routes (`path: "#"`), stub files, and session-authored `TODO`/`FIXME` without an owner + issue link all fall under the same rule.

## Pre-Merge Checklist (run before closing any task in any sibling)

1. **New-symbol consumer scan.** For every exported symbol added in the session, confirm at least one call site outside the declaring file imports it.
   ```bash
   git diff --name-only --diff-filter=AM HEAD | xargs rg -l '<new-symbol-name>' | rg -v '<declaring-file-path>'
   ```
   Zero matches outside the declaring file is a defect — consume or delete.

2. **Unused-locals / unused-params scan (TypeScript siblings).** On session-touched paths only:
   ```bash
   ./node_modules/.bin/tsc --noEmit --noUnusedLocals --noUnusedParameters --pretty false 2>&1 \
     | rg '<session-touched-paths>' | rg 'TS6133|TS6196'
   ```
   Any new `TS6133` (unused local) or `TS6196` (unused type) on a file touched this session is a blocker. Pre-existing hits on untouched files are out of scope — note them separately.

3. **Report-pairing audit.** For any `REPORTS/TASK-<slug>-*.md` touched or added in the session:
   ```bash
   ls REPORTS/TASK-<slug>-*.md
   ```
   Confirm the implementation/verification pair is complete, OR confirm a single artifact's filename honestly reflects its content (e.g. rename a standalone `-verification.md` to `-runtime-probe.md` when the content is observation-only).

4. **Backward-compat alias audit.** Every `export type X = Y` (TypeScript), `class_alias()` / `use X as Y` (PHP), `typealias X = Y` (Kotlin), or `typealias X = Y` (Swift) introduced or touched this session must have at least one consumer outside its declaring file. Zero consumers = delete.
   ```bash
   rg '^export type <alias-name>' src/
   rg '<alias-name>' src/ --type ts | rg -v '<declaring-file-path>'
   ```

5. **Session-authored TODO/FIXME audit.**
   ```bash
   git diff HEAD -- <session-touched-paths> | rg '^\+' | rg 'TODO|FIXME'
   ```
   Any new `TODO` / `FIXME` without an owner name (`// TODO(owner):`) and a tracked issue link (`// TODO(owner): BZ-1234 - ...`) is residue. File the issue or do the work.

6. **Placeholder / stub scan.** Search the session-touched paths for `path: "#"`, `TODO: wire up`, `FIXME: replace`, empty function bodies added during the session, or commented-out code blocks. Each is a merge-blocker unless explicitly scoped into a follow-up task with a linked issue.

All six checks pass = task may close. Any check fails = fix in the same PR.

## Per-Stack Detection Recipes

### TypeScript (`bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`)

- `tsc --noEmit --noUnusedLocals --noUnusedParameters` is the authoritative signal for `TS6133` / `TS6196` on touched files.
- `ts-prune` or `knip` can surface orphaned exports project-wide when available.
- `rg '^export' -- <declaring-file>` to enumerate exports, then grep each across `src/` to confirm external consumers.

### PHP / Laravel (`backend`)

- PHPStan detects unused `private` methods/properties (`noUnusedPrivateMethods`, via `phpstan-strict-rules`).
- `rg '@deprecated|@internal'` for session-authored alias annotations with zero consumers.
- Laravel-specific residue: orphaned routes (declared but not hit by any controller action), orphaned migrations (committed but never run), unused form-request classes, unused middleware entries in `Kernel.php`. Cross-check each session-added class against its registration/usage.

### Next.js (`bazzarify-vendor`, `bazzarify-consumer`)

- Page/route orphans: every file under `app/**/page.tsx` must be reachable from at least one navigation link, breadcrumb, or redirect. A page with no referring link is residue unless intentionally unlisted and documented.
- Server actions: every `"use server"` action added in the session must be invoked from a client or server component touched in the same PR.
- Client components: every `"use client"` added in the session must import at least one client-only API (event handlers, hooks). If it doesn't, it's likely a `"use client"` stub and should be removed.

### React Native / Expo (`bazzarify-app`)

- Orphaned screen components: every screen added to `app/` must be wired into the router (Expo Router file-system convention) or a tab/stack navigator. Unregistered screens are residue.
- Orphaned native modules: Swift/Kotlin modules declared via Expo Modules API but never invoked from JS are residue; see `expo-module` skill for scaffolding vs. shipping distinction.
- Asset residue: images/fonts/json added to `assets/` but never required by the bundler.

### Future sibling (any language/framework)

On first residue encounter in a new sibling, append a per-stack recipe section to this skill describing the authoritative detection command (compiler flag, linter rule, or static-analysis tool) that equals the recipes above.

## Common Antipatterns

- **"Future-proof schema"** nobody imports. Zod/Yup/class-validator schemas declared "for later" that never got wired in. Consume or delete.
- **Placeholder pages with `path: "#"`** in navigation configs left from an earlier UX draft. Each is a broken link in production.
- **Parallel type aliases with 0 consumers** — `export type TMenuItem = TMenuLink` when every call site already uses `TMenuLink`.
- **Unpaired reports** — `TASK-X-verification.md` without a `TASK-X-implementation.md`, or vice versa.
- **Session-authored `// TODO:` without owner or issue link.** Unowned TODOs rot and become indistinguishable from shipped decisions.
- **`"use client"` stubs** with no client-only API usage (leftover from a bail-out of a boundary refactor).
- **Abandoned hook files** (`hooks/useFoo.ts` exporting `useFoo` that nothing imports).
- **Commented-out code blocks** committed "just in case."
- **Laravel form-request classes** declared but never wired into a controller/route.

## Related Brain References

- `CORE/TASK_LIFECYCLE.md` — implementation/verification pairing expectations; Phase 6 requires this skill before closeout.
- `KNOWLEDGE/INVARIANTS.md#session-residue-discipline-2026-04-20` — the binding invariant this skill operationalizes.
- `KNOWLEDGE/INVARIANTS.md#deprecated-api-discipline-2026-04-20` — the parallel enforcement model this skill is scope-symmetric to.
- `SKILLS/deprecation-migration/SKILL.md` — same enforcement weight; residue and deprecated usage are both merge-blocking signals.
- `CORE/DIRECTIVES.md` → Contracts, Diagnostics, Delivery — Session Residue audit before closeout.
- `CORE/CONTEXT_ROUTER.md` → Skill Routing — proactive trigger for this skill at task close.

## Commit-Time Reminder

If the pre-merge checklist was not run, the task is not closed. Note the run output (or the "no new exports introduced" negative result) in the verification report for the task. A verification report that does not acknowledge the residue audit is itself incomplete.
