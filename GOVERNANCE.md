# Governance

This governance layer extends the existing repository brain in place. It does not replace the current memory system.

## Core Rules
- Agents must analyze before implementing.
- Non-trivial tasks require persisted reports in `REPORTS/`.
- Architecture invariants in `MEMORY/invariants.md` must be respected before, during, and after changes.
- Agents must evaluate side effects across repositories, contracts, auth boundaries, and operational runbooks before changing anything structural.
- Agents should prefer battle-tested, industry-standard approaches when they fit the problem and constraints.
- Solutions should aim for the smallest effective change that is durable, understandable, and aligned with product direction.
- Code should express intent clearly. Prefer strict typing, meaningful names, and structures that make responsibilities obvious without relying on excessive explanation.
- Do not stop at making behavior pass; implementation shape should remain maintainable, readable, and consistent with the app’s direction.
- Prefer real modularity over folder-deep modularity. Module boundaries should reflect responsibility boundaries, not just file placement.
- Keep framework-specific concerns near the edges of the system when practical. Domain/core logic should not depend on framework details unless the problem genuinely requires it.
- Separation of concerns must be visible in the implementation: transport, UI, state coordination, domain logic, and persistence concerns should not be casually mixed.
- Apply established engineering heuristics where relevant:
  - `KISS` over unnecessary complexity
  - `DRY` without forcing premature abstraction
  - `SOLID` when designing or reshaping responsibilities
- Avoid over-engineering. Do not introduce abstraction, indirection, or future-proofing that is not justified by the current problem.
- For framework, library, or platform-sensitive work, agents must verify against current authoritative documentation when the relevant behavior may have changed or when stale assumptions would create risk.
- Deprecated APIs, packages, framework features, and code paths must not be introduced or reinforced in governed work when a supported replacement exists for the current stack. Treat deprecations as migration work to complete, not warnings to ignore.
- In boolean short-circuit expressions (`||`, `&&`), order conditions cheapest-to-most-expensive so the short-circuit path is hit as early as possible. Preferred order: simple variable/null checks first, then property access, then side-effect-free method calls, then function calls, then I/O or expensive computations last. Violating this order in governed code should be treated as a code quality issue, not a style preference.
- Cleanup must occur before completion. Temporary artifacts, stale notes, and superseded task scratch files must not be left behind.
- Repo-tracked backend code changes in the main `frankenphp` backend must include a containerized Pint formatter run before closeout. Treat a missing Pint run as incomplete backend lifecycle discipline, not an optional polish step.
- Non-trivial completed task slices should be committed with meaningful messages when repository state allows a clean boundary; commit history is part of the system's evolution record.
- When a task is too broad, cross-cutting, risky, or difficult to verify cleanly as one unit, agents should default to chunking it into smaller governed slices rather than forcing one large implementation pass.
- Once a slice has completed the Verification phase, agents MUST present the outcome to the user (diffs touched, tests/type-checks run, any live-smoke result, any follow-up risk) and await explicit go-ahead before entering Cleanup, Commit, or Documentation Update phases. "Explicit" means a concrete affirmative from the user in the same session ("commit it", "ship it", "go ahead", "do the cleanup", or an equivalent); silence, a new unrelated question, or a generic "thanks" does not count. Trivial single-file fixes whose verification is self-evident (one-character typo, a comment fix) MAY close out without the gate; anything that ships a new file, a new invariant, a cross-repo change, a new dependency, or edits the brain requires the gate.
- The Verification-to-Commit gate applies symmetrically: code commits, brain reconciliation commits, and stray-plan cleanup all wait behind the same user sign-off. Agents must not split these so that verification-gated work (code) waits while non-gated work (plan deletion, brain writes) ships first.
- Architecture updates require corresponding documentation updates when behavior, contracts, ownership, or operating assumptions change.
- When a runtime surface only exposes a generic fallback error, agents should add narrow logs at the true failure boundary first (page/bootstrap, transport/action, local error boundary) before making speculative fixes.
- User-facing errors may stay generic, but developer-facing diagnostics must be specific. At the knowable failure boundary, logs should include the surface marker, contract/schema name when relevant, failing field path, expected vs received shape/type, and compact request or payload context sufficient to identify the fix.
- When a backend or upstream contract returns field-keyed validation errors, agents must preserve that structure across transport layers, wire it into actionable inline form feedback, and clear the relevant field error when the user repairs that input instead of leaving stale validation visible until the next submit.
- User-entered numeric form values may stay stringly at the input boundary, including decimals, but agents must normalize them explicitly before frontend computation and again at backend request boundaries. Do not let string-form numeric input leak into domain logic.
- When the governed model uses soft delete, product and UI language must reflect that reality. Do not label a soft delete flow as irreversible deletion unless the implementation is truly destructive; prefer explicit trash/archive wording.
- Core business logic belongs at the backend boundary by default. Pricing, totals, fees, attribution, inventory, fulfillment, authorization decisions, sellability, and other domain rules must be implemented in backend authority first; consumer, vendor, and mobile may only orchestrate, mirror, or present that logic.
- When a task reveals core logic living outside backend authority, agents should treat that as architectural drift and, when feasible, move or re-project that logic back to backend instead of reinforcing it in UI/BFF layers.
- For retry-prone mutations or externally repeated actions, agents should evaluate idempotency explicitly. Apply lightweight idempotent boundaries where duplicate execution would create harmful side effects, prefer natural domain/resource identifiers and persisted state transitions before introducing generic idempotency-key infrastructure, and avoid over-engineering idempotency where repeats are harmless or impossible.
- Public/runtime failures must become developer-visible. When an error can reach a user, operator, or public surface, the system should emit a trackable diagnostic record with stable markers and enough structured context to debug safely later. Generic user messaging is acceptable; invisible failures are not.
- Existing historical memory under `MEMORY/behavioral-inconsistencies/` is immutable. Evolve history by addendum or new versioned report, never destructive rewrite.
- Distilled knowledge under `MEMORY/distilled/` summarizes repeated findings and must always reference its source reports; it is a navigation aid, not a replacement for historical evidence.

## Workspace Scope
- This repository is the governance and memory workspace for the Bazarify ecosystem.
- Sibling repositories contain the application code and runtime surfaces.
- Governance decisions here must be informed by current sibling repository structure, entry points, and build/test systems.

### Sibling Repository Layout
Canonical authority for sibling git roots and code subpaths. All other brain files must reference this anchor instead of restating paths; agents must NOT infer sibling locations from repo-name guessing (e.g. there is no `bazarify-backend` repo — the backend lives inside `bazzarify-docker`).

| Sibling (git root) | Absolute path | Role | Code subpath(s) of note |
| --- | --- | --- | --- |
| `bazzarify-docker` | `/Users/apache/techbizz/bazzarify-docker` | Docker orchestration repo that also hosts the Laravel/PHP backend source tree. The repo root is NOT the backend; it also holds `docker-compose-dev.yaml`, infra configs, and other service sources. | Backend source: `/Users/apache/techbizz/bazzarify-docker/src/backend` (Laravel modules under `Modules/*`, DTOs under `app/DTOs/*`, bootstrap at `bootstrap/app.php`). Compose file: `/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml`. |
| `bazzarify-vendor` | `/Users/apache/techbizz/bazzarify-vendor` | Next.js 15+ / React 19+ / TypeScript / Zod v4 vendor portal. | Repo root is the Next.js app. |
| `bazzarify-consumer` | `/Users/apache/techbizz/bazzarify-consumer` | Next.js consumer storefront (TypeScript / React). Proxies to the backend; it is NOT the backend. | Repo root is the Next.js app. |
| `bazzarify-app` | `/Users/apache/techbizz/bazzarify-app` | React Native / Expo consumer mobile app (TypeScript + native Kotlin/Swift). | Repo root is the Expo app. |

Rules for use:
- "Backend repo" is ambiguous terminology — prefer "the backend source tree (`bazzarify-docker/src/backend`)" when referring to Laravel code, and "the `bazzarify-docker` repo" when referring to infra/compose/orchestration.
- A sibling listed here without a code subpath means the git root IS the code root.
- Adding a new sibling (or a new code subpath inside an existing sibling) requires updating this table in the same change that introduces the reference.

## Source Of Truth Hierarchy
1. `GOVERNANCE.md`
2. Active task reports in `REPORTS/`
3. `MEMORY/invariants.md`
4. `MEMORY/change-log.md`
5. `MEMORY/distilled/`
6. `MAP/behavior-map.md`
7. `MEMORY/runbooks/`
8. Other memory notes in `MEMORY/`
9. Code comments
10. Session memory

## Integration Rule
- When a new governance document would duplicate an existing invariant, anchor, runbook, or incident record, reference the existing file instead of restating it.

## Authorship Home (Single Source Of Truth Per Rule)
Authoritative content lives in exactly one file per rule class: invariant statements in `MEMORY/invariants.md`, triage / diagnostic flows in `MEMORY/runbooks/<topic>.md`, enforcement checklists in `MEMORY/skills/<id>/SKILL.md`. `AGENTS.md` references these homes by anchor only and MUST NEVER restate rule bodies; other documents (distilled summaries, maps, READMEs) link to the authoritative home instead of duplicating it. When a new rule is introduced, it is written once in its authoritative home and referenced elsewhere by a one-line anchor — never broadcast as parallel paragraphs across multiple files. Duplication is the regression; deduplication back to the authoritative home is always the correct fix.
