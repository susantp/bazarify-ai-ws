# Engineering Principles

These principles guide solution quality in this workspace.

## Principles
- Optimize for user continuity, not just technical correctness.
- Put auth boundaries where user ownership begins, not where it is easiest to code.
- Keep backend as business authority; frontend improves experience, not rule ownership.
- Keep backend as the default owner of core marketplace logic. Frontend layers may coordinate and present, but they should not accumulate lasting ownership of totals, fee logic, inventory math, vendor attribution, or similar domain rules.
- Prefer one clear authority for transitions, contracts, and side effects.
- Avoid parallel systems when an existing domain already exists.
- Treat temporary fixes as debt unless they align with the preferred architecture.
- When inventing, keep the invention aligned with product purpose and invariant boundaries.
- Prefer battle-tested industry patterns before inventing custom mechanisms.
- Choose the smallest effective solution that remains durable under expected change.
- Use `KISS`, `DRY`, and `SOLID` as judgment tools, not slogans:
  - `KISS` to remove unnecessary complexity
  - `DRY` to eliminate wasteful duplication without over-abstracting
  - `SOLID` to keep responsibilities and dependencies coherent when structure changes
- Refresh assumptions against current authoritative documentation when framework or platform behavior is solution-critical.
- Prefer strict typing where the stack supports it; avoid unnecessary `any`-style escape hatches and weakly defined interfaces.
- Name variables, functions, types, and constants so their purpose is visible in code without requiring surrounding guesswork.
- Write code so the code itself describes the intention; comments should clarify non-obvious reasoning, not compensate for vague structure.
- Do not solve issues with patch-shaped code that fights the long-term product and architecture direction.
- Keep module boundaries honest: UI, transport, orchestration, domain, and persistence responsibilities should be separable in both naming and implementation.
- Prefer framework-agnostic or framework-light core logic where practical so business behavior is easier to reason about, test, and evolve.
- Use framework features where they are the right edge owner, but do not let framework convenience become the architecture.
- When extending an existing product surface, preserve its established design system, brand tokens, and interaction language instead of introducing one-off visual treatment.
- When runtime failures are hidden behind generic fallback UI, reveal the real error with boundary-local diagnostics before redesigning or patching behavior.
- Generic user messaging and precise developer diagnostics should coexist. For boundary failures, log the exact schema/contract path and type mismatch or envelope problem instead of stopping at a generic exception string.
- Shared fetch boundaries should be the first place that canonical response envelopes are interpreted. Do not force each screen to rediscover that an envelope carried an error, and do not let hidden envelope failures collapse into indefinite loaders.
- Shared fetch boundaries must emit stable, developer-friendly diagnostics for transport, envelope, and schema failures. Generic UX copy is fine for users, but logs should preserve the exact endpoint, failure stage, status, and contract details.
- When form validation is field-keyed upstream, preserve it end-to-end and render it where users can act on it; do not degrade actionable validation into a toast-only summary.
- For user-entered numeric inputs, preserve editing ergonomics at the input boundary and normalize explicitly at computation boundaries instead of coercing eagerly or letting strings leak into business logic.
- Treat idempotency as a first-class design check for mutation surfaces that users, clients, jobs, gateways, or retries may call more than once. Prefer the smallest durable mechanism:
  - natural resource/state replay first
  - scoped idempotency tokens only when the domain truly needs them
  - no blanket framework for every endpoint
- Treat public/runtime error visibility as an operational requirement. If a failure can reach a real user or operator, leave a developer-trackable trail with stable markers and structured context instead of relying on memory or one-off reproduction.
- Do not let mobile/web clients invent canonical actor identifiers for persisted user-facing features. If anonymous actor continuity is needed, backend should mint the actor id and clients should only replay it.
- When the same backend field assumption is mirrored across proxy and app schemas, fix the contract drift once at every mirror point in the same slice. Do not leave one layer strict and another relaxed, and do not rediscover the same schema failure repeatedly.
- Mobile schemas must mirror the contract of the consumer boundary they actually call. Do not tighten mobile against backend-only fields that the consumer layer has not yet adopted, or runtime drift will reappear as app-only schema failures.

## Anti-Patterns
- Redirect patching instead of structural ownership.
- Client-side business authority.
- Silent contract drift.
- Feedback that is technically accurate but hard for users to act on.
- Local convenience that weakens cross-repo coherence.
- Premature abstraction introduced “just in case”.
- Clever custom patterns where a proven simple pattern would work.
- Solving today’s issue by adding complexity that tomorrow’s team must undo.
- Vague names that hide business meaning or ownership.
- Weak typing that makes contracts and intent ambiguous.
- Local patches that technically work but leave the code harder to reason about.
- “Modular” folders with tightly coupled behavior and unclear ownership.
- Domain logic embedded directly in controllers, screens, hooks, or transport adapters when it should be extracted.
- Framework APIs shaping core business decisions when those decisions should belong to the domain model.
- UI or BFF layers recomputing or redefining canonical business totals when backend could project them directly.
- Treating a generic runtime fallback message as sufficient diagnosis.
- Flattening structured validation into a generic summary that forces users to guess which field failed.
- Treating raw numeric form strings as domain values or comparing them directly in business logic.
- Non-idempotent mutation endpoints where duplicate retries can create duplicate orders, payments, imports, fulfillments, or similar side effects.
- Public-facing runtime failures that only show generic copy and leave no developer-trackable evidence.

## Source References
- `KNOWLEDGE/product-purpose.md`
- `KNOWLEDGE/architecture-direction.md`
- `KNOWLEDGE/INVARIANTS.md`
