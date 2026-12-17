# DIRECTIVES

Binding rules for all agents. Single source of truth for obligations. When in doubt, this file wins.

For explanations and history: `REFERENCE/GOVERNANCE.md`. Sibling identity: `CORE/SOURCE_OF_TRUTH.md`. Resolve paths with `python3 scripts/workspace.py <key>` from the AI checkout.

## Structural Invariants (Meta-Rules)

- New binding rules go ONLY in this file as one-liners. Never add obligations to REFERENCE/, TEMPLATES/, or route maps.
- REFERENCE/ explains WHY. It never introduces new obligations.
- TEMPLATES/ describe mode-specific BEHAVIOR and point here for rules.
- Route maps point to docs and code anchors. They never embed new rules.
- One rule = one location. If the same constraint appears twice, keep it here only.
- Authorship homes: invariants detail in `KNOWLEDGE/INVARIANTS.md`, runbooks in `RUNBOOKS/`, skill checklists in `SKILLS/`. Do not restate those bodies in `AGENTS.md`.

## Workspace & Brain

- Start all Bazarify AI work in the `bazarify-ai-ws` checkout (also called `brain`). Open this checkout as the AI project. If the session started in the parent directory or a sibling, stop and reopen the AI checkout before proceeding. Run scoped commands, tests and Git operations in verified siblings as needed. Keep bootstrap registrations inside the AI checkout.

- This repository is the governance and memory workspace for the Bazarify ecosystem; siblings hold application code.
- Never invent sibling paths — consult `CORE/SOURCE_OF_TRUTH.md` → Local checkout paths. Before searching or editing a sibling, recheck its key with the resolver. If verification fails, stop work on that sibling and report the key, configured path and failure. Never scan for alternatives or use another checkout based on its name or origin.
- "Backend" always means the Laravel `backend` sibling, never `bazzarify-docker`, never `bazzarify-consumer`, never Spring Boot `bazarify-backend`.
- Do not create tool-specific planning directories or shadow systems (`.cursor/`, `.cursor/plans/`, `.ai/`, `.tmp/`).
- Brain is the original source of truth for engineering design, investigation, triage, plan, and verification artifacts; persist them in `REPORTS/` under the task lifecycle. Do not export or mirror these artifacts to Google Drive as part of agent work; the user handles any Drive copy manually.
- macOS `.DS_Store` files are disposable workspace metadata: ignore them, delete untracked instances during cleanup, and never commit them.
- Prefer references to authoritative files over duplicating content into new documents.
- Historical memory under `MEMORY/behavioral-inconsistencies/` is immutable; evolve by addendum or new versioned report only.
- Distilled knowledge under `KNOWLEDGE/distilled/` must reference source reports; it is navigation, not evidence replacement.
- Do not modify application code unless the task explicitly requires sibling code work.
- Runtime startup must use the target sibling's declared `package.json` scripts; pass port overrides through those scripts and do not invent parallel startup commands. See `RUNBOOKS/local-sibling-runtime.md`.
- JavaScript/TypeScript sibling scripts and tests use Bun only (`bun run`, `bunx`, `bun:test`, and Bun APIs); do not use Node.js commands/modules, npm/npx, or Node-compatible test/assertion substitutes.

## Task Lifecycle

- Analyze before implementing.
- Non-trivial tasks that change code or brain state require persisted reports in `REPORTS/`. Exception: read-only `ANALYZE_ONLY` audits (no code/brain writes) may skip `REPORTS/` and `MEMORY/ACTIVE_CONTEXT.md` updates — see `TEMPLATES/ANALYZE_ONLY.md` → Read-only audit exception.
- Follow `CORE/TASK_LIFECYCLE.md` seven phases; do not skip phases (read-only audits still load the kernel + route, then stop at findings).
- Classify mode and load matching `TEMPLATES/` file after the kernel.
- Classify route via `CORE/CONTEXT_ROUTER.md` and load only the matching route map.
- Check route-relevant `MEMORY/DO_NOT_REPEAT.md` entries during Intake.
- Check `MEMORY/.memory-baseline` for sibling drift context during Intake.
- On `calibrate`, run `CORE/RECONCILIATION_PROTOCOL.md` against the routed sibling set before reasoning; connected-GitHub/chat mode inspects authoritative upstream refs directly, local Codex mode fetches and reconciles each relevant local clone before edits/commits, and authority is resolved contextually rather than by newest timestamp, default branch, or report recency alone.
- Capture active task state in `MEMORY/ACTIVE_CONTEXT.md` unless the read-only audit exception applies.
- Broad / risky work defaults to chunked slices with per-chunk lifecycles.
- Verification Gate: after Verification, present outcomes and STOP until explicit same-session user affirmative before Cleanup, Commit, or Documentation Update. Symmetric across code, brain reconcile, and plan cleanup.
- Cleanup before completion; no temporary artifacts left behind.
- Architecture / contract / ownership changes require documentation updates in the same task.
- On `Persist feature semantics: <feature>`, inspect the completed feature and verified behavior, then add or update one concise `MAP/behavior-map.md` entry with `Intent`, `Must preserve`, `Implementation`, and `Proof`; update existing entries instead of duplicating them and omit temporary implementation details.
- Before modifying existing behavior, search `MAP/behavior-map.md` for relevant persisted feature semantics and preserve the recorded `Must preserve` behavior unless the task explicitly requires changing it.

## Engineering Quality

- The user selects agents and models and initiates agent handoffs manually. Do not automatically spawn subagents. Model names in handoffs and research suggestions in skills provide context for a user-led handoff.
- Ground implementation plans in the code with exact paths, checks, acceptance criteria and delivery gates. Validate and record the evidence. Review it against the plan and rerun a check only to resolve a concrete uncertainty.
- When a coding standards review is requested, scope it to the exact diff and acceptance criteria. Report concrete correctness, SOLID, KISS, DRY and complexity findings with file references and the smallest practical correction.

- Prefer battle-tested, industry-standard approaches that fit constraints.
- Smallest effective durable change; avoid over-engineering and premature abstraction.
- Prefer real modularity (responsibility boundaries) over folder-deep modularity.
- Keep framework-specific concerns at system edges; domain logic stays framework-light when practical.
- Visible separation: transport, UI, state coordination, domain, persistence must not casually mix.
- For multi-section UI surfaces, choose tabs as the default organization when they improve task discovery; otherwise use the most intuitive accessible information architecture based on the content hierarchy.
- Consumer and vendor web page surfaces use the shared responsive Tailwind container pattern by default; mobile uses platform-native width and inset conventions rather than inheriting the web container literally.
- Apply KISS, DRY (without premature abstraction), and SOLID when reshaping responsibilities.
- Strict typing, meaningful names, and intent-clear structure are binding; apply the cross-stack rules in `KNOWLEDGE/INVARIANTS.md` under `Strict Typing and Type Boundary Discipline`.
- Verify framework/library/platform-sensitive work against current authoritative docs when drift risk exists.
- Deprecated APIs/packages/features must not be introduced when a supported replacement exists — treat as migration work (`SKILLS/deprecation-migration`).
- In `||` / `&&`, order conditions cheapest-to-most-expensive.
- Inline comments encode non-obvious intent/trade-offs only; never narrate what code does.

## Product & Domain Authority

- Core business logic belongs at the backend boundary by default (pricing, totals, fees, attribution, inventory, fulfillment, authorization, sellability).
- Consumer, vendor, and mobile may orchestrate, mirror, or present — not own — core domain rules.
- The sibling role boundary is binding: `bazzarify-consumer` is the consumer proxy/BFF and schema layer; `bazzarify-app` owns the native buyer UI and Android/iOS runtime. Validate buyer product/cart/checkout/order behavior through Android/iOS native runs (or a deliberately supported native simulator), never by treating the consumer proxy root or Expo web target as the buyer application. Consumer verification covers proxy routes and response contracts.
- Soft-delete language must match soft-delete reality (trash/archive, not irreversible delete wording).
- Numeric form inputs may stay stringly at the UI boundary but must be normalized before frontend computation and again at backend request boundaries.
- Preserve field-keyed validation errors across transport; wire into inline form feedback; clear per-field on repair.
- Evaluate idempotency for retry-prone mutations; prefer natural domain identifiers before generic idempotency-key infrastructure.
- Respect detailed invariants in `KNOWLEDGE/INVARIANTS.md` before, during, and after changes.

## Contracts, Diagnostics, Delivery

- Envelope + payload-leaf Zod parity across TypeScript siblings (`SKILLS/api-envelope-contract`).
- Any backend API shape edit requires a same-slice producer/consumer audit across vendor, consumer, and mobile schemas; verify the live response before tightening a field, and use an explicit nullable/optional rollout shape only when an older producer can still be served.
- Every React list, mapped collection, and table-column definition requires stable, unique structural keys; a repeated data-field key is not a valid substitute for a unique rendered-child identity.
- Edge layers must never emit bare non-envelope JSON for governed API responses.
- Client/server identifier format parity (UUID generators, idempotency keys).
- Public/runtime failures must emit developer-visible diagnostics with stable markers; generic user messaging is OK, invisible failures are not.
- When only a generic fallback is visible, add narrow logs at the true failure boundary before speculative fixes.
- Backend code changes in `backend` require containerized Pint before closeout; invoke Compose from the infra root with both env files and pass the changed PHP paths explicitly because the FrankenPHP image has no Git binary. See `CORE/ROUTE_MAP_BACKEND.md` (docs-only slices exempt).
- Persistent-worker (Octane/FrankenPHP) edits are not live until reload — follow `RUNBOOKS/octane-reload.md`.
- Run Session Residue audit (`SKILLS/residue-cleanup/SKILL.md`) before closeout.

## Git & Closeout

- Non-trivial completed slices should be committed with meaningful messages when state allows a clean boundary.
- Commit messages describe behavioral/architectural change, not file activity lists.
- Cross-repo: run git operations from each sibling's own root (`CORE/SOURCE_OF_TRUTH.md`).
- When the user says “commit and push” without asking for GitHub/PR work, use normal Git commands (`git add`, `git commit`, and `git push`) from the repository root; do not invoke GitHub connectors, `gh`, or a publishing/PR workflow.
- In this managed shell, request `require_escalated` before the first GitHub network command; the default sandbox has no network access, so do not probe there before escalating.
- In phase-based work, follow `RUNBOOKS/git-branch-promotion.md`: wait for explicit approval before each local feature-to-story or story-to-`release-next` merge, push only the merged destination branch, and reconcile local, tracking, and live remote refs before claiming promotion; never push a source branch directly to a destination ref.
- Never commit unless the user explicitly asks or signs off the Verification Gate (or says close task with commit intent).
