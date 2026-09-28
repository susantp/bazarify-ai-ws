# Architectural Invariants

Last initialized: 2026-02-16
Last slimmed: 2026-04-24. Triage recipes, curl/xxd diagnostics, PHP -> Zod mapping tables, and pre-merge checklists have moved to `RUNBOOKS/` and `SKILLS/`. Rule statements remain canonical here. Section headings are stable anchors referenced from `AGENTS.md`.

## Ownership
- `api` owns business-critical mutation logic, RBAC, validation, persistence, pricing/totals, status transitions, and token issuance.
- `consumer`, `vendor`, and `mobile` orchestrate and validate at boundaries only.

## Deployment And Bootstrap Ownership (2026-08-18)
- Backend domain rules, database readiness checks, and seed/bootstrap commands belong to the backend repository.
- Docker/infra may orchestrate when a backend command runs, but must not own or embed backend business logic.
- Deployment must complete required backend bootstrap commands successfully before exposing the API.
- Serving containers must start the application only; deployment-only initialization must not run on every container or persistent-worker restart.
- Bootstrap contracts must remain valid when Docker is replaced by CI/CD, Kubernetes, a VM, or another deployment platform.

## Allowed Communication
- `mobile -> consumer`
- `consumer -> api`
- `vendor -> api` (server-side only)
- `vendor -> redis` (session-user cache)

## Forbidden Patterns
- Direct `mobile -> api` for consumer flows.
- Client-side vendor code calling backend with secrets.
- Frontend/BFF ownership of business-critical mutation logic.
- Dummy/hardcoded auth token defaults.
- Environment-sensitive auth credential overrides.
- Committed runtime secrets.

## Contract And Envelope
- Backend DTO + FormRequest + controller are canonical; consumer/vendor/mobile schemas mirror them.
- Preserve envelope `data + metaData` end-to-end on both success and failure; classify remote failure from canonical metadata values (primarily non-empty `metaData.error`), not envelope existence.
- Field-keyed validation errors survive exception rendering and transport layers; UI binds them to visible field/section feedback and clears each on the relevant input-repair boundary.
- Business failure semantics originate from domain/application-owned error types; framework adapters translate them to protocol-native responses but do not own business error meaning.
- Core marketplace logic is backend-owned. UI/BFF/mobile may not become lasting owners of pricing, totals, fees, inventory, attribution, status transitions, or authorization; when drift appears, move it back to backend authority and re-project through contracts.
- When a UI exposes a non-obvious control over a backend-owned concept, include concise helper copy separating actor-controlled intent from backend-computed behavior.
- User-entered numeric inputs may be string-form only at input/transport edges; normalize explicitly before frontend computation and at backend boundaries.
- Retry-prone backend mutations with non-trivial side effects must have an explicit idempotency stance; when duplicate execution is harmful, backend owns the replay/guard behavior.
- Runtime failures that can surface publicly must leave a developer-trackable diagnostic trail.
- Shared fetch helpers classify canonical envelope errors before payload parsing; never degrade error envelopes into `null` payload "success" states.
- Shared fetch helpers log boundary failures with stable markers and stage context (`transport`, `envelope`, `schema`).
- API producer/consumer rollout invariant: trace every changed backend payload field to all vendor, consumer, and mobile consumers; update their runtime schemas in the same slice, validate a real response from the running producer, and represent an older-producer compatibility window explicitly as `optional().nullable()` rather than hiding a deployment mismatch with a broad schema.
- Large selection surfaces prefer selected-state + incremental discovery over eager preload; selected-state ownership is separate from discovery state.
- Actor-owned history/preferences remain backend-owned; backend mints any required anonymous actor id, clients only replay.
- When backend payload semantics change, every mirrored consumer/app schema updates in the same slice.
- Mobile schema authority is the consumer contract it actually calls; do not tighten mobile against backend-only fields the consumer layer has not yet adopted.
- Soft-delete flows describe the action as reversible trash/archive, not irreversible removal.
- Order destination canonicalized in core API; persisted both as operational relational address and immutable snapshot.
- Evolve existing Laravel domain models/tables rather than creating parallel entities unless the domain truly does not exist.
- Eloquent physical columns and appended/derived attributes stay distinct at query time; accessors never appear in SQL `select(...)` lists without a real column or explicit alias.
- Module-first hierarchical packaging applies to every code edit across repos and languages: feature ownership first, layer second, responsibility cluster third; avoid flat technical dumping grounds (`services/`, `utils/`, single-folder `persistence/` buckets).
- Within a module, separate transport adapters, application ports/use cases, domain types/errors, persistence entities/repositories/adapters, bootstrap/seed flows, and test fixtures. In every sibling, module-owned artifacts must remain under that module's corresponding responsibility paths; before commit, audit every touched path against the owning module's framework conventions and existing structure.

## Strict Typing and Type Boundary Discipline (2026-08-15)
Cross-stack: every current and future Bazarify sibling, regardless of language or framework.

- Use the strongest strict mode already supported by the stack and repository. Do not weaken compiler, type-checker, linter, or static-analysis settings to make a change pass.
- New or modified code must not introduce implicit `any`, broad untyped public parameters/returns, unchecked casts, or vague `mixed`/`object` shapes. Use explicit types, generics, discriminated unions, enums, value objects, and typed result/error paths that express the domain.
- Treat every external or dynamic value as untrusted until it is normalized and validated: request/query/header/cookie data, JSON, database records at an untrusted boundary, third-party SDK responses, environment variables, and persisted legacy payloads. Static annotations do not validate runtime data.
- Type assertions are not validation. If an assertion is unavoidable at a proven framework boundary, keep it narrow, document the boundary assumption, and immediately convert the value into a validated domain/contract type. `as any`, `as unknown as T`, and equivalent escape hatches are merge-blocking unless the task report records the exact unavoidable boundary and a safer alternative was ruled out.
- TypeScript siblings keep `strict: true`; prefer `unknown` plus narrowing over `any`, and validate transport responses with the established Zod contract before application logic consumes them. Do not widen a schema merely to silence a type or runtime error without tracing the actual producer shape.
- PHP backend files that introduce or materially change domain/application/DTO/controller behavior use `declare(strict_types=1)` plus typed properties, parameters, and return values. Keep `mixed` and untyped framework seams at the edge; normalize them before domain logic. Existing untyped files are tightened at touched boundaries rather than used as a reason to spread weak types.
- Type safety and runtime validation are complementary: a passing type-check does not replace boundary tests, and a runtime schema does not justify leaving internal values weakly typed. Verify both the static contract and the emitted/consumed runtime shape.
- Before adding a new type, adapter, or schema, search for the existing sibling pattern and reuse it. A new parallel type system or duplicate normalization helper requires explicit architectural justification.
- Verification for typed changes includes the owning stack's type-check/static analysis, focused behavior tests, and contract/schema tests when a boundary is involved. A type-check configuration change is itself an architecture/quality change and must be documented.

## Auth Invariants
- Sanctum token remains authentication authority.
- `x-api-token` only at mobile->consumer boundary.
- `Authorization: Bearer` for consumer/vendor to backend.
- Vendor session authority remains encrypted httpOnly `session` cookie.
- Mobile auth eligibility resolves before protected route content paints; post-mount layout redirects are fallback safety checks, not primary auth-flow control.
- Mobile per-layout guards must not perform per-focus SecureStore reads or per-focus render resets; centralized auth state is routing authority.
- Mobile runtime auth authority is a single session state machine with explicit phases (`bootstrapping`, `guest`, `authenticating`, `authenticated`, `logging_out`, `reauth_required`); no other layer may become a second source of truth.
- Protected-route navigation after login/registration occurs from root auth transition handling, not directly inside auth action handlers.
- UI components determine auth capability from centralized runtime auth state, never by direct SecureStore token reads.
- Public and authenticated capability trees remain structurally separated; auth transitions swap mounted trees rather than dispatch navigation actions.
- Root auth switching mounts different navigator trees (`AuthenticatedRoot` vs `GuestRoot`).
- Neutral loading frames during bootstrapping/authenticating/logging_out derive from session phase, not a separate route-hold flag.
- Auth-entry routes may live inside the public shell but must not own authenticated capability; redirect away when authenticated.
- Forgot-password flows only verify already-stored recovery factors; never enroll/replace/repair recovery data.

## Tenant Request Context (2026-09-26)
- A selected tenant UUID or `X-Bazarify-Tenant` header is untrusted context selection, never proof of access; the backend validates active membership and requested store ownership/assignment on each tenant request before resource authorization.
- Tenant hosts map only through an exact active, verified `tenant_domains` record. The vendor forwards the original request host as `X-Bazarify-Tenant-Host`; the backend validates the mapped tenant against the caller's active membership. Reserved platform hosts remain neutral, while unknown, pending, unverified, or mismatched hosts fail closed.
- Platform requests resolve against the reserved platform permission scope; buyer marketplace requests remain cross-tenant and ignore vendor tenant selection for authority.
- A tenant-scoped queued job carries its tenant UUID explicitly, verifies it against the persisted resource, sets that permission-team scope before tenant work, clears cached role relations, and resets to the reserved platform scope in `finally`; queue lifecycle hooks also reset at job boundaries as defense in depth. Tenant-scoped HTTP requests likewise reset permission-team context and loaded role/permission relations so persistent workers cannot leak one tenant's authority into another context.
- Tenant scope for store-owned resources derives from authorized stores; do not infer tenant from a user's first store or add tenant IDs redundantly to every child record.

## Drift Guard
- Source diff triggers verification only.
- Behavior equivalence decides correctness: response schema, validation behavior, ordering, side effects, token propagation.
- Mobile non-root layers (axios interceptors, logout handlers, guards) must not redirect between auth domains via `router.replace`; they may mutate auth state only.
- SecureStore helpers are storage-only adapters; auth transitions belong to the session controller/service layer.
- Unauthorized and logout flows clear auth session state and allow root auth tree swap to control screen domain transition.
- Auth transition navigation authority is exclusive to `bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`.
- Mobile OAuth callback URIs use AuthSession redirect URI builder + app scheme + non-screen callback path.
- OAuth return is data-only completion; consumer OAuth callbacks target a non-routable app-scheme callback path, not guest/app screen routes.
- Consumer OAuth endpoints never emit deep links to expo-router auth screens (for example `guest/login`).
- `bazzarify-app/app/index.tsx` remains auth-neutral (no auth-driven `Redirect` / `router.replace`).
- Bootstrap lifecycle restores persisted session identity only; authenticated app-data hydration and foreground refresh are separate side effects.
- All auth landing routes are group-qualified after tree split; guest/auth canonical targets reference explicit route-group ownership.
- Guest/private/auth-entry route classification comes from one shared route-policy source, not duplicated prefix lists.

## Transport Boundary Rule (2026-02-18)
All external input (deep links, query params, headers, cookies, request payloads) is transport-layer data and must never directly mutate domain state. Before affecting auth/session/application state, transport data passes through a normalization adapter that converts it into a strict domain event or domain value. Examples: OAuth callback params -> `AuthCompletionEvent`; URL token -> `SessionToken`; request body -> `ValidatedCommand`. No hooks, services, interceptors, or components may parse external data inline and set atoms/state directly.

## Capability Ownership Rule (2026-02-18)
- Public capability routes are always mounted and must remain browsable for guest and authenticated users.
- Private capability routes mount only when `authStatus = authenticated`.
- Auth-entry routes are public-shell routes for pre-auth interruption; outside private capability ownership; redirect away when authenticated.
- Capability ownership is structural (route-group placement), not a centralized route list.
- Host-scoped admin capabilities are enforced at the route/page authority, not only hidden in navigation; UI visibility rules are advisory.

## Documentation Immutability Rule (2026-02-22)
- Diagnostic and architectural reports under `MEMORY/behavioral-inconsistencies/` are immutable historical records.
- Existing report contents must not be deleted or overwritten.
- Evolution happens by new versioned report file OR `Addendum` section appended to the existing report.

## Store Ownership Foundation (Phase A, 2026-02-22)
- Product store ownership foundation persisted in API schema via nullable `products.store_uuid`.
- Canonical leaf category foundation persisted via nullable `products.leaf_category_uuid`.
- Store-allowed category foundation persisted via `store_categories` with unique (`store_uuid`, `category_uuid`).
- Phase A is additive/non-breaking; authorization enforcement not enabled in this phase.
- Backfill authority is the server-side command `vendor:backfill-store-foundation`; client payload cannot authoritatively assign ownership.

## Store Ownership Enforcement (Phase 2, 2026-02-23)
- Product authorization authority is `ProductPolicy` (create/viewAny/view/update/delete + category-assignment check).
- Vendor product visibility is store-scoped: vendor index/show/edit/update/delete restricted to products where `products.store_uuid == vendor_store.uuid`.
- Vendor create/update category assignment is valid only when leaf category is present in `store_categories` for the vendor store.
- Ownership identifiers (`store_uuid`) are server-derived from authenticated user context for vendor product mutation flows.
- API exception envelope preserves authorization denials as HTTP 403 (not HTTP 500).

## Store Onboarding Category Foundation (Chunks 1-2, 2026-03-15)
- Store onboarding defaults are DB-backed and typed by `store_types`; not category-level global flags.
- Vendor store creation selects a store type with an active onboarding set containing categories.
- Store creation snapshots onboarding categories into `store_categories` in the same transaction; onboarding-set tables are bootstrap sources, not runtime authorization authorities.
- Product authoring/category visibility resolves from `store_categories`, not directly from onboarding-set tables.

## Store Authoring Readiness Guard (Chunk 4, 2026-03-15)
- Store existence alone is insufficient for vendor product authoring.
- Vendor product authoring is ready only when the authenticated store has runtime category authority in `store_categories`.
- No-store vendors route to store creation prerequisites.
- Existing zero-category stores route to remediation/completion, not store creation and not product authoring.

## SKU Enforcement
- Database-level uniqueness authority: `UNIQUE(products.sku)` (marketplace-global, not store-scoped).
- Server-side global allocator issues SKUs when the vendor does not provide one; allocation is transactional and concurrency-safe.
- `store_uuid` is ownership/authorization scope only, not part of SKU identity.

## User-Visible Atomicity (2026-04-20)
- Fail-closed user contract: user-initiated actions that perform multiple side effects (DB row, file upload, external call, queue dispatch) resolve to exactly one of two visible outcomes — fully succeeded, or nothing happened. Partial states are defects, not degraded modes.
- Premature-persistence corollary: a domain record must not be persisted before all out-of-band side effects it references have committed. Either order writes so the DB record is last, or wrap the whole sequence in a transaction with explicit compensation for each committed side effect on failure. Row-first flows must also be safe against mid-sequence crashes (dedicated staging status, purge and reaper paths that see it, concurrency guards that ignore it).
- Convention-divergence corollary: before introducing a new framework/library feature for a concern that already exists in the repo (config key, driver, adapter, macro, middleware option), search for sibling solutions and mirror the dominant shape. A new key absent from every sibling is a red flag requiring written justification in the task report.
- Every user-facing failure path for a multi-step write must be verified against three crash interleavings — before the first side effect, between side effects, and after all side effects but before DB commit — each terminating in the fail-closed contract without orphan records or reserved concurrency slots.
- Recoverable-dead-end corollary: a server-side guard that blocks on pre-existing state (concurrency lock, ownership mismatch, rate limit, "already pending") must either (a) expose the blocking entity's identity in the error payload so the client can resume, or (b) be reachable from a UI surface on the same screen that lets the user inspect and act on that state. A guard with neither is a dead-end; the guard itself is the defect.
- No-silent-auto-heal corollary: do not "fix" a guard by having the server silently cancel, replace, or reinterpret the blocking entity on a second attempt. Silent mutation of user-visible state violates the fail-closed contract as surely as a partial write. Recovery belongs to the user (via UI) or to an explicit bounded background sweeper.

## Product Authoring Bootstrap Rule (2026-03-22)
- Product create/edit initialization uses deterministic server-resolved bootstrap data, not layered client-mount promise choreography.
- Category authoring context (`ancestors`, sibling lists, specifications, attributes) comes from one backend contract, not multiple fan-out server actions during initial edit hydration.
- Edit payloads embed the selected leaf category authoring context so existing-product hydration does not depend on post-mount category refetch.
- Server-hydrated bootstrap payloads respect input-boundary normalization rules; numeric form fields normalized back to string-form before entering frontend form state.

## Navigation Information Architecture (2026-04-20)
Cross-stack: vendor web sidebar, admin web sidebar, consumer web header, mobile tab bar, any future navigation surface.

- Object-action IA is canonical: top-level entries name domain objects (nouns — Products, Orders, Customers, Categories, Users, Sliders). Actions and views on an object (Import, Export, Reports, Bulk, Archive, Settings, Audit, New) are sub-navigation inside the owning object, never sibling top-level entries.
- URL hierarchy and nav hierarchy agree: a route at `/<object>/<child>` renders as a child of `<object>` in the nav tree. Divergence is a correctness defect, not a styling preference.
- Flat IA antipattern is prohibited: promoting a secondary feature to a top-level entry (for example a sidebar showing both `Products` and `Product Imports` as siblings) is a defect. Correction is always a group or sub-nav under the owning object.
- Group ownership is structural: every top-level group owns its children's routing, active-state highlighting, and breadcrumb projection.
- Action verbs live under their object: `New`, `Create`, `Import`, `Export`, `Bulk`, `Archive`, `Settings`, `Reports`, `Audit` are labels of actions on an object, not peers.
- Default landing for a group resolves to the object's primary list unless the object legitimately has a multi-view dashboard distinct from the list.
- Peer-shape consistency: all top-level entries in a given surface share shape (domain objects only).
- Placeholder and unreachable entries (`path: "#"`, `null`, not-yet-wired) must not ship.
- Active-state colors form a third semantic tier (`--sidebar-selected` / `--sidebar-selected-foreground` or equivalent `*-selected` tokens per surface) distinct from chrome background and chrome foreground in every theme; tokens reuse ecosystem-established values (for example `bazzarify-app/constants/Colors.ts`) rather than inventing new hex values.
- Interactive control semantics stay visually distinct: primary call-to-action controls (submit, create, save, edit-entry, back-to-object, confirm-next-step) use the primary CTA tier (`bg-primary` / `text-primary-foreground` or the surface-equivalent semantic token), while persistent selected/toggled/filter-chip/segmented-control states use the selected tier (`*-selected` / `*-selected-foreground`). A currently active selection must not fall back to neutral outline styling when the surface already defines selected tokens.

Pre-merge audit: `SKILLS/nextjs-best-practices/SKILL.md` -> Navigation Information Architecture.

## UI Information Architecture (2026-08-15)
Cross-stack: admin and product detail pages, dashboards, settings, and future multi-section UI surfaces.

- Tabs are the default presentation for distinct, peer sections on one object-detail surface when they reduce scanning and preserve a clear mental model.
- When tabs are not the best fit, choose the most intuitive accessible structure for the content hierarchy; the rule is about discoverability and separation, not adding tabs mechanically.
- Keep the primary identity/status summary visible without requiring a tab switch; place secondary detail groups in labeled sections or tabs with stable, descriptive names.
- Do not hide backend-owned status semantics behind vague styling: expose the canonical label, current state, and next action in the relevant UI context.
- Consumer/vendor web pages constrain primary content with the shared responsive Tailwind `container` pattern (`mx-auto` plus breakpoint-aware horizontal insets); wide tables retain local horizontal scrolling inside that container. Mobile surfaces apply equivalent platform-native max-width/inset behavior, not web utility classes.

## Vendor Dashboard Lifecycle UX (2026-08-17)
Scope: vendor web dashboard and any future authenticated vendor landing surface.

- The dashboard is lifecycle-aware: vendors without a store or with incomplete onboarding see guided next-step UX instead of generic zero-value analytics.
- The canonical onboarding projection (`store.onboarding.state`, `next_action`, and `product_authoring_ready`) remains the state authority; the client may derive only presentation modes and must not create a second onboarding state machine.
- Every incomplete lifecycle mode exposes one clear primary action that routes to the existing recoverable flow (`/store-required`, `/store-remediation`, or the canonical next-step route); blocked states must never end in a dashboard with no actionable path.
- Analytics cards are progressive: render them when they help an established vendor make a decision, otherwise replace them with a meaningful activation or empty state. Never use static zero-value cards as filler.
- A ready vendor with no products receives activation guidance (create/import the first product) before full performance reporting; an active vendor receives the established analytics dashboard.
- Dashboard mode resolution stays server-first and typed; interactive client components receive serializable, already-resolved presentation data and remain responsible only for interaction and display.
- Lifecycle hero/checklist, primary CTA, status label, and next action must be accessible, responsive, containerized, and visually consistent with the shared vendor UI tokens.
- A future vendor capability profile must explain identity, selling readiness, assigned categories, resolved product capabilities, and unavailable/blocked reasons; it is a read model of backend authority, not a second authorization system.

## React Collection Identity (2026-08-15)
Cross-stack: React/Next.js web surfaces, React Native lists, table column metadata, and any future mapped collection.

- Every rendered sibling has a stable key unique within its immediate collection; keys identify rendered identity, not merely the source property.
- Table columns require unique structural keys even when multiple columns read from the same record field; use semantic column identifiers such as `store_onboarding` and `store_next_action`.
- Before verification, inspect every new or modified `.map(...)`, dynamic table column array, and repeated component collection for duplicate, index-based, or unstable keys.
- Data tables show only decision-useful columns for the current task; secondary identity/details remain in the detail view. Long cell values use visual truncation with an accessible hover/focus tooltip containing the full value, and the underlying data remains unchanged. A long value must not determine the table/page width: constrain the table layout and the cell content, retaining local overflow only as a deliberate fallback.

## Deprecated API Discipline (2026-04-20)
Cross-stack: every Bazarify sibling (`backend`, `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-docker`, any future sibling regardless of language or framework). See `CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout` for canonical paths; `backend` is a peer sibling, not a subpath of `bazzarify-docker`.

- Zero-tolerance for deprecated APIs in new or modified code. Any symbol whose language server / type checker / linter / runtime flags a deprecation is a merge blocker when the current stack exposes a supported replacement.
- Deprecation warnings are structural correctness signals with the same priority as `any`, unhandled exceptions, and unused imports. The CI diagnostic class (TypeScript `TS6387`, ESLint `deprecation/deprecation`, PHPStan `deprecatedMethod`, PHP `E_USER_DEPRECATED`, Laravel framework deprecations, JSDoc / Swift / Kotlin `@deprecated`) is merge-blocking.
- Scope of migration: when a task touches a file that already contains deprecated usage at a relevant call site, migrate every call site in that file in the same PR. Do not defer "while I'm here" cleanup across unrelated files unless the task is explicitly a migration — but never re-author the deprecated symbol when writing new lines.
- Replacement lookup is mandatory; replacements confirmed from current stack docs and recorded in `SKILLS/deprecation-migration/SKILL.md` so the next agent short-circuits the lookup. Agents consult AND extend that map.
- Deprecated symbols used in logs or diagnostics are not lower priority: a deprecated logger call that serializes as `{}` at runtime suppresses the signal the log exists to produce.

Per-stack diagnostic class, canonical mappings (including Zod v4 `flatten` / `format` / `errors` migrations), and the full pre-merge checklist: `SKILLS/deprecation-migration/SKILL.md`.

## Session Residue Discipline (2026-04-20)
Cross-stack: every Bazarify sibling.

- Every task closes clean. A symbol introduced during a task (schema, type, helper, utility, component, page, migration, test fixture) that ends the session without a consumer outside its declaring file is a defect, not future-proofing. Consume it in the same PR by wiring the intended call site, or delete it in the same PR.
- Backward-compat aliases with zero non-self consumers are dead code. `export type X = Y` where every call site already uses `Y` directly is residue — delete on the same edit. Applies equally to PHP trait/interface aliases, re-exports, and Kotlin/Swift typealiases.
- Unpaired `REPORTS/TASK-*.md` artifacts break the task lifecycle. Implementation without verification, or verification without implementation, reconciles in the same session — either complete the missing half or rename the single artifact to reflect its actual scope.
- Session-authored `TODO` / `FIXME` comments without an owner name and a tracked-issue link are residue. File the issue and reference it in the comment in the same PR, or do the work.
- Placeholder routes (`path: "#"`), stub files committed "to wire up later", and commented-out code blocks introduced during the session are residue — symmetric enforcement to deprecated usage.

Pre-merge checklist: `SKILLS/residue-cleanup/SKILL.md`.

## API Contract Parity (2026-04-20)
Cross-stack: every TypeScript sibling that parses the shared backend envelope.

- Client-side Zod schemas for the envelope (`MetaDataSchema`, `ApiResponseSchema`, every payload schema composing into them) reflect the widest runtime shape the `backend` sibling can emit, including every path the global exception handler (`backend/bootstrap/app.php`; resolve the sibling root through `CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout`) can produce. Happy-path-only schemas are a correctness defect.
- Source of truth lives in the `backend` sibling: `backend/app/DTOs/MetaDataDTO.php` (`$error` signature is `string|array|null`) and `backend/app/DTOs/ResponseDTO.php`. When the backend DTO signature widens, client schemas widen in the same PR; when it narrows, the same applies.
- Payload-leaf parity: every leaf inside `data.payload` maps 1:1 to a Zod field whose shape derives from the backend serializer's runtime output (the PHP construction site `$var = ...`), not from author intent, field name, PHP type hint, or Eloquent cast.
- PHP `array` is a dual-shape type: `$x = []` encodes as `[]`; `$x = ['k' => 'v']` encodes as `{"k":"v"}`. Fields that can be empty either accept both branches via `z.union([z.array(...), z.record(...)])` or are server-normalized.
- Envelope validation failures on `metaData.*` / `data.message` / `data.payload` are almost always client-side schema defects; dump the real response, trace the offending leaf to its PHP construction site, then file a backend issue.
- Never silently re-log the same schema-validation event twice; embed `z.prettifyError(...)` in the thrown `Error.message` so the single outer catch surfaces it.
- When a schema is widened to fix a runtime failure, annotate the field with a one-line comment citing the backend source (file + method or class + property) that produced the shape.

Triage flow, PHP -> Zod mapping table, and pre-merge checklist: `RUNBOOKS/envelope-schema-debugging.md` and `SKILLS/api-envelope-contract/SKILL.md`.

## Diagnostic Log Serialization (2026-04-20)
Cross-stack: every client surface whose `console.*` output flows through the Next.js error overlay or RSC serialization boundary.

- Passing a plain object as the second argument to `console.error` / `console.warn` inside a server action, route handler, or RSC-boundary surface is forbidden. Overlay serializers collapse non-introspectable objects to `{}` and suppress the diagnostic the log exists to produce. Stringify payloads at the call site (template literal + `JSON.stringify`, or a `safeStringify` helper).
- A `console.error` call that renders as `{}` in production logs is the same severity as a deprecated logger call that renders as `{}`; both merge-blocking.
- Logs include marker tag, human message, stringified payload, stack; missing any of these is incomplete.
- Single source of truth per error class: if the inner branch already logs, the outer catch must not re-log the same event.

Runbook: `RUNBOOKS/diagnostic-logging.md`.

## Edge-Layer Envelope Parity (2026-04-20)
Cross-stack: every backend layer that can short-circuit a request before it reaches the controller (middleware, guards, filters, rate limiters, request macros).

- Every HTTP response a backend layer emits must conform to the canonical envelope (`ResponseDTO` with `data + metaData`) or throw a typed exception so `bootstrap/app.php` wraps it. Returning a bare `{ message: ... }` JSON from middleware is forbidden; it bypasses the global exception handler and breaks every client whose schemas expect the envelope.
- Safest pattern from middleware is to throw the appropriate typed exception (`ValidationException`, `AuthenticationException`, `AuthorizationException`, `HttpException`). Return `JsonResponse` directly only when the body is already built from `ResponseDTO`.
- Client schema failures reporting `expected object, received undefined at data` AND `at metaData` simultaneously signal an edge-layer bypass (middleware direct returns, 404 HTML fallbacks, gateway/proxy pages, empty bodies). Inspect the middleware stack, not just the controller.

Runbook: `RUNBOOKS/envelope-schema-debugging.md`.

## Client/Server Identifier Format Parity (2026-04-20)
Cross-stack: every client generating identifiers the server validates (Idempotency-Key, X-Request-Id, pre-allocated UUID, signed-upload token).

- Client-generated identifiers use a generator producing values matching the server's accepted format in every runtime context the client can execute in. "Works in HTTPS/localhost, fails on LAN HTTP" is not acceptable.
- `crypto.randomUUID()` requires a secure context and is unavailable over plain `http://` on LAN IPs. Never ship a hand-rolled fallback like `${Date.now()}-${Math.random().toString(16)}` — not a UUID, rejected by any UUID validator. Prefer the `uuid` package's `v4()` (pure JS, universal) or omit the header entirely.
- When graceful degradation is acceptable (idempotency keys, correlation IDs), omitting the header is strictly preferable to sending a malformed value.
- If the server tightens its accepted format (for example UUID v1-7 -> UUID v7 only), every client that generates the identifier migrates in the same release train.

## Binary-Endpoint Middleware Allowlist Parity (2026-04-20)
- Any backend route returning non-JSON content (`application/zip`, `application/pdf`, `application/octet-stream`, `image/*`, `audio/*`, `video/*`, `text/csv`, Office MIME) must be (a) registered in the module's `routes/api.php`, (b) added to any `Accept: application/json`-gating middleware's allowlist (currently `Modules\AuthManagement\Http\Middleware\EnsureAcceptJson`), (c) reproduced via `curl -H 'Accept: <mime>'` confirming the first 4 bytes match the target magic number.
- Diagnostic signature: `Content-Type: application/json` + 100-200 byte envelope `{"metaData":{"error":"JSON request required.","errorCode":400}}` under a declared binary type.
- Canonical fixes (ordered by structural strength): tactical path-string allowlist addition; structural `Accept`-header-based allowlist (recommended); defensive dedicated route group without the Accept-gating middleware.

Runbook: `RUNBOOKS/binary-downloads.md`.

## Binary Response Discipline Under Octane (2026-04-20)
Cross-stack: every backend on a persistent-worker runtime that captures `echo` through an output buffer (currently the `backend` sibling running on FrankenPHP + Laravel Octane inside the `bazzarify-docker` infra sibling).

- `response()->streamDownload(fn() => echo $bytes, ...)` is text-payload-only under Octane/FrankenPHP. Binary (ZIP, PDF, images, Office) is corrupted because the streaming callback's `echo` output flows through PHP output buffering.
- Canonical pattern: build the file to a real filesystem path, then `response()->download($path, $filename, $headers)->deleteFileAfterSend()` (Symfony `BinaryFileResponse`). Sets `Content-Length` correctly and uses `X-Sendfile` / `fpassthru` semantics without the output buffer.
- Client-side proxies (Next.js route handlers, BFFs) re-emitting upstream binary must buffer via `await upstream.arrayBuffer()` and return `new NextResponse(buffer, ...)`, never stream-pass the raw `ReadableStream`. Text passthrough via ReadableStream is fine.

Runbook: `RUNBOOKS/binary-downloads.md`. Composes with `Persistent-Worker Reload Parity`.

## Persistent-Worker Reload Parity (2026-04-20)
Cross-stack: every backend on a persistent-worker runtime (Octane, Swoole, RoadRunner, Ray).

- Laravel Octane / FrankenPHP workers cache classes, controllers, container bindings, and serializer output across requests. A source edit to a controller, serializer, DTO, middleware, route, or model is NOT live until workers are explicitly reloaded.
- Any change widening a backend payload requires `php artisan octane:reload` inside the backend container before asserting the matching client-schema change works end-to-end.
- Canonical reload procedure: `RUNBOOKS/octane-reload.md`. It defines the current infra-root working directory, Compose env files, and FrankenPHP service command.
- Diagnostic signature: a client schema failure at a leaf that EXISTS in the current backend source but is missing at runtime is worker staleness, not contract drift. Reload first, re-reproduce. Never mask by making the new field `.optional()`.

Runbook: `RUNBOOKS/octane-reload.md`.

## Live-Catalog Sample Parity (2026-04-20)
- Any user-facing endpoint returning examples / sample payloads / downloadable templates containing taxonomy-owned keys or labels (category slugs, specification keys, attribute names, attribute value labels, tax rules, shipping classes, payment method codes) sources those values at request time from the same models the paired validator queries — never from hardcoded `const`/`array` literals.
- Endpoint accepts the same scope-gating parameter as the companion catalog/export endpoint (`target_store_uuid` for admin in the bulk-import case); the frontend button is disabled until that parameter is present, mirroring the catalog/export button's disabled state.
- Inline `FIELD_GUIDE` / on-page examples pull from the same generator as the downloadable file; on-page copy and CSV file must never disagree.
- Postel's Law at the validator boundary: user-entered taxonomy identifiers are matched case-insensitively and whitespace-trimmed (`Str::lower(trim($input))`) against a normalized lookup that preserves canonical casing; the validator rewrites user payload keys to canonical casing after match.

Runbook: `RUNBOOKS/taxonomy-template-parity.md`.

## Validation Rule Affordance Parity (2026-04-20)
- Any input surface (upload form, multi-row editor, CSV/JSON builder, bulk action screen) whose server-side validator enforces cross-row / cross-field / cross-entity integrity rules that the user cannot infer from field labels alone must surface those rules at the point of action — inline, visible without a click, placed between the data entry controls and the submit button.
- Minimum bar: prominent callout naming the rule in one sentence + explicit chip/token list of affected columns. "What differs" list required when the rule partitions fields (product-level vs variant-level, header-level vs line-item, parent vs child).
- Tooltips, help pages, and template descriptions do not count as "surfaced". Fix is UI-only — surface the rule; do not relax the validator.

Runbook: `RUNBOOKS/validation-affordance.md`.

## SSR Render Determinism (2026-04-20)
- Any Next.js client component SSR-rendered into the DOM produces byte-identical output on server and client given the same input.
- Banned inside render-time helpers: environment branches that change output (`typeof window !== "undefined"` producing different visible output), browser-only APIs (`DOMParser`, `document`, `window`, `navigator`, `localStorage`, `IntersectionObserver`, `requestAnimationFrame`), non-deterministic sources committed to rendered text/attributes (`Date.now`, `new Date`, `Math.random`, `crypto.randomUUID`), locale-default formatters (`toLocaleString` without explicit locale).
- `typeof window === "undefined" => return ""` inside a render helper IS the bug, not the fix — it guarantees the mismatch.
- Fallback pattern: render a stable placeholder identical server/client, upgrade in `useEffect` via state.

Runbook: `RUNBOOKS/ssr-determinism.md`.

## Sparse-Variant Edit Parity (2026-04-20)
- Any editor authoring records whose identity is a combination of independent dimensions (variants by attribute × value, pricing by region × tier, flags by env × cohort) drives its displayed row set from the actual record store, never from a synthetic cartesian product of dimension-selector state.
- Hydration seeds only the records that exist; toggling a new value seeds only newly-involving combos; toggling a value off drops only combos that contain it; crossing the "dimension active" boundary (0 <-> >=1 values) may rebuild from cartesian, preserving data by key.
- Sparse matrices (bulk-imported or partially-authored entities) render exactly the records the backend stored — no "duplicate with empty data" placeholder rows invented by the UI.
- Diagnostic signature: user report of "variants showing twice, one has data, the other is empty" after bulk import; DB inspection shows strictly fewer rows than the grid displays.

Runbook: `RUNBOOKS/variant-editor-contracts.md`.

## Variant Editor Parity (2026-04-20)
Scope: `bazzarify-vendor` hook `useVariant`, components `AttributeSelector`, `VariantGrid`, `ProductVariant`; backend `CreateProductRequest`, `UpdateProductRequest`, `RetailProductStrategy::update`, `RetailVariantOpsInterface::deleteMany`, `VariantAttributeCap`.

- Create vs edit parity: every rule applies to both flows unless explicitly differentiated; hooks / components / state machines must not branch silently on `mode`.
- Row identity is UUID (server-persisted) or stable `tmp-<uuid>` (pre-persist), never array index. React keys, focus targets, image input refs, and bulk-selection state use `rowId`.
- Every row exposes an explicit delete affordance; UUID-backed deletions stage into top-level `removed_variant_uuids[]` with confirmation; tmp-row drops do not confirm.
- Cartesian generation is opt-in and bootstrap-only. Subsequent additions go through explicit "Add variant" or "Generate missing combinations", or through the "toggle value ON in an active dimension" rule. Never regenerate the entire grid from cartesian on a single-value change to an already-active dimension.
- Cascade-remove of an attribute value dropping multiple rows requires explicit confirm disclosing affected count; copy differs by create vs edit mode.
- Attribute dimension cap: **3 (Shopify convention)**. Enforced at backend (`VariantAttributeCap`), hook (`useVariant` returns `{ ok:false, reason:"cap" }`), and UI (`AttributeSelector` disables control with tooltip).
- Grandfather clause: edit-mode product currently exceeding 3 dimensions remains editable with `max(3, currentCount)` as effective cap; cannot grow further.
- Bulk edit is rowId-driven; apply mutates only selected rows.
- `removed_variant_uuids` must be size-0 on create; each UUID must belong to the target product on edit.

Runbook: `RUNBOOKS/variant-editor-contracts.md`.

## Tenant-Scoped Summary Envelope (2026-04-20)
Scope: backend `Modules/Dashboard`; frontend `bazzarify-vendor/src/modules/dashboard`.

- One endpoint, one envelope: `GET /api/v1/dashboard/summary?window=7d|30d|90d` (windows enum-validated in a FormRequest). Response rides canonical envelope (`data.payload.summary`). Consumer validates with `z.safeParse` and returns `{ error }` on failure.
- `DashboardScope::fromUser` collapses the authenticated user to `{ kind: 'vendor'|'global', storeUuids }` in one call site. Admin + super-admin fold to `global` in phase 1 until a store-allowlist model exists.
- Vendor scope must not leak cross-tenant rows: order revenue joins `order_items.store_uuid` and sums `order_items.row_total`, not the order's `grand_total`. A feature test seeding two stores and asserting non-leakage is merge-blocking.
- KPI shape is uniform `KpiPayload { value, previous, deltaPct, sparkline }`; `deltaPct = null` when both current and previous are 0, `100.0` when previous is 0 and current > 0, else two-decimal percentage. Consumers render trend strictly from `deltaPct`.
- Window is URL-first; period toggle updates via `router.replace` inside `useTransition`; no client-side summary cache.
- `AttentionBuilder` owns zero queries; derives from aggregator outputs plus user/scope signals.
- Cache key `"dashboard:summary:{scope->cacheKey()}:{window}:vN"` with 60s TTL; cache-store failure falls through to uncached computation.
- Raw `GROUP BY` aggregations over `Product` (or any `DefaultColumn`-scoped model) call `->withoutGlobalScope(DefaultColumn::class)` so Postgres strict mode accepts the query.

Runbook: `RUNBOOKS/dashboard-envelope.md`.

## Store Order Refund Authority (2026-09-28)
Scope: backend `Modules/OrderManagement`; vendor order detail/actions; Consumer and mobile order-item response schemas.

- A refund request identifies one order item and its store allocation, and is bounded by the item's remaining refundable quantity and original collected amount.
- Only an authorized tenant administrator or platform super-admin may decide and confirm a return. A vendor may request a refund only for its currently assigned store; operators and foreign-tenant actors cannot decide or confirm one.
- Request or approval never changes `qty_refunded` or money status. Those projections change only when the actor confirms that cash was returned with required receipt evidence, and the refund transaction remains linked to the original COD collection.
- Buyer response schemas expose item refund progress only; staff decision and receipt evidence stay private. Do not represent this manual COD flow as provider settlement or electronic refund support.
