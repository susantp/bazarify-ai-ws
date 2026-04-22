# Architectural Invariants

Last initialized: 2026-02-16

## Ownership
- `api` owns business-critical mutation logic, RBAC, validation, persistence, pricing/totals, status transitions, and token issuance.
- `consumer`, `vendor`, and `mobile` orchestrate and validate at boundaries only.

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
- Backend DTO + FormRequest + controller behavior are canonical.
- Consumer/Vendor/Mobile schemas mirror backend contracts.
- Preserve response envelope semantics (`data` + `metaData`) end-to-end.
- Canonical response envelopes are present on both success and failure paths; callers must not infer failure from `metaData` presence alone.
- Remote failure classification must use canonical metadata values (primarily non-empty `metaData.error`), not envelope existence.
- Backend field-keyed validation errors must survive exception rendering and transport layers when the caller needs inline field feedback; do not flatten them to a single message during API/BFF transport.
- Business failure semantics must originate from domain/application-owned error types, not from framework/controller/transport layers.
- Framework adapters may translate domain/application errors into protocol-native responses (HTTP status, envelope shape, UI-safe message, logs), but they must not become the canonical source of business error meaning.
- Domain/application layers must not depend on framework exception classes, controller advice, HTTP status codes, or transport response objects as their business error model.
- When field-keyed validation reaches a form surface, the UI must bind it into visible field or section feedback; summary-only rendering is insufficient.
- Once a field-level validation error is visible, the corresponding error must clear on the relevant input-repair boundary; stale errors that only disappear on the next submit are incomplete wiring.
- User-entered numeric inputs may be string-form only at input/transport edges; any frontend computation and all backend business logic must use explicit normalized values, with backend remaining final validation authority.
- Core marketplace logic is backend-owned. UI/BFF/mobile may not become lasting owners of pricing, totals, fees, inventory, attribution, status transitions, authorization, or other domain rules; if such logic appears outside backend, the preferred correction is to move it back to backend authority and re-project it through contracts.
- When a UI exposes a non-obvious control over a backend-owned concept or a control whose outcome depends on backend-derived state, the surface should include concise helper copy that separates actor-controlled intent from backend-computed behavior.
- Retry-prone backend mutations with non-trivial side effects must have an explicit idempotency stance. When duplicate execution is harmful, backend must own the replay/guard behavior; caller-side “don’t click twice” UX is not sufficient as the canonical protection.
- Runtime failures that can surface publicly must leave a developer-trackable diagnostic trail. Generic UX fallback is acceptable only if structured logs or reports preserve enough boundary context to debug and resolve the issue later.
- Shared mobile/web fetch helpers must classify canonical envelope errors before payload parsing and must not degrade error envelopes into `null` payload “success” states that leave screens stuck in loaders.
- Shared mobile/web fetch helpers must log boundary failures with stable markers and stage context (`transport`, `envelope`, `schema`) so hidden runtime issues are diagnosable without reproducing them blindly in each screen.
- Large option-universe selection surfaces on frontend/admin routes must not eagerly preload the full selectable dataset on initial render when current selections plus paginated or search-first discovery can satisfy the UX. Keep selected state separate from discovery state to avoid avoidable fetch, serialization, and hydration pressure.
- Actor-owned history or preference features on public/consumer surfaces must remain backend-owned. If anonymous continuity is required, the anonymous actor id must be minted by backend and only replayed by clients.
- When backend payload semantics change from required to derived/optional/removed, every mirrored consumer/app schema must be updated in the same slice. Repeated proxy parse failures caused by stale duplicate field assumptions are contract drift, not acceptable steady state.
- When mobile consumes the consumer boundary directly, its schema authority is the consumer contract, not the backend model. Backend capability that has not yet been projected through consumer must remain optional or absent at the mobile boundary.
- When a model uses soft delete as its canonical delete behavior, UI flows must describe the action as reversible trash/archive semantics rather than irreversible removal.
- Order destination must be canonicalized in core API and persisted as both operational relational address and immutable snapshot.
- When extending core API persistence, evolve existing Laravel domain models and tables instead of creating parallel entities unless the domain truly does not exist.
- In Laravel/Eloquent code, physical columns and derived/appended attributes must stay distinct at query time. Accessors/appended attributes may be serialized after hydration, but they must not be added to SQL `select(...)` lists unless a real column or explicit SQL alias exists for that field.
- Use module-first hierarchical packaging across repos and languages.
- First boundary is module/feature ownership, second is layer, third is responsibility cluster.
- Avoid flat technical dumping grounds such as broad `services`, `utils`, or single-folder `persistence` buckets that mix unrelated concerns.
- Within a module, nested packages/directories should separate concerns such as transport adapters, application ports/use cases, domain types/errors, persistence entities/repositories/adapters, bootstrap/seed flows, and test fixtures/integration coverage.
- File moves and new code should preserve or improve this hierarchy rather than append more files into flat buckets.

## Auth Invariants
- Sanctum token remains authentication authority.
- `x-api-token` only at mobile->consumer boundary.
- `Authorization: Bearer` for consumer/vendor to backend.
- Vendor session authority remains encrypted httpOnly `session` cookie.
- Mobile auth eligibility should be resolved before protected route content paints; post-mount layout redirects are fallback safety checks, not primary auth-flow control.
- Mobile per-layout guards must not perform per-focus SecureStore reads or per-focus render resets; centralized auth state is the routing authority.
- Mobile runtime auth authority is a single session state machine with explicit phases (`bootstrapping`, `guest`, `authenticating`, `authenticated`, `logging_out`, `reauth_required`); compatibility atoms may derive from it, but no other layer may become a second source of truth.
- Protected-route navigation after login/registration must occur from root auth transition handling (after authenticated route tree activation), not directly inside auth action handlers.
- UI components must determine auth capability from centralized runtime auth state (`authSession`/derived auth atoms), never by direct SecureStore token reads.
- Public and authenticated capability trees must remain structurally separated; auth transitions must swap mounted trees rather than dispatch navigation actions.
- Root auth switching must mount different navigator trees (`AuthenticatedRoot` vs `GuestRoot`), not conditionally swap `Stack.Screen` children within one persistent `Stack`.
- Neutral loading frames during bootstrapping/authenticating/logging_out must derive from session phase, not a separately managed route-hold flag.
- Auth-entry routes (login/register/password reset) may live inside the public shell, but they must not become owners of authenticated capability. When reached while authenticated, they must redirect away to an authenticated destination.
- Forgot-password flows may only verify already-stored recovery factors. They must never enroll, replace, or repair email/phone recovery data as part of account recovery.

## Drift Guard
- Source diff triggers verification only.
- Behavior equivalence decides correctness:
  - response schema
  - validation behavior
  - ordering
  - side effects
  - token propagation
- Mobile non-root layers (axios interceptors, logout handlers, guards) must not redirect between auth domains using `router.replace`; they may mutate auth state only.
- SecureStore helpers are storage-only adapters; runtime auth transitions belong to the session controller/service layer.
- Unauthorized and logout flows must clear auth session state and allow root auth tree swap to control screen domain transition.
- Auth transition navigation authority is exclusive to `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`.
- No other mobile layer may navigate due to auth state change; non-resolver layers may only mutate auth/session state.
- Mobile OAuth callback redirect URIs must be built with AuthSession redirect URI builder using app scheme and a non-screen callback path.
- OAuth return is data-only completion: consumer OAuth callback/redirect endpoints must target a non-routable app-scheme callback path used by AuthSession result handling, not guest/app screen routes.
- Consumer OAuth endpoints must never emit deep links to expo-router auth screens (for example `guest/login`).
- `/Users/apache/techbizz/bazzarify-app/app/index.tsx` must remain auth-neutral (no auth-driven `Redirect`/`router.replace`), so auth transitions stay resolver-owned.
- Bootstrap lifecycle restores persisted session identity only; authenticated app-data hydration and foreground refresh must remain separate side effects.
- All auth landing routes must be group-qualified after tree split (guest/auth canonical targets must reference explicit route-group ownership).
- Guest/private/auth-entry route classification must come from one shared route-policy source, not duplicated prefix lists.

## Transport Boundary Rule (2026-02-18)
All external input (deep links, query params, headers, cookies, request payloads) is transport-layer data and must never directly mutate domain state.

Before affecting auth/session/application state, transport data must pass through a normalization adapter that converts it into a strict domain event or domain value.

Examples:
- OAuth callback params -> AuthCompletionEvent
- URL token -> SessionToken
- Request body -> ValidatedCommand

No hooks, services, interceptors, or components may parse external data inline and set atoms/state directly.

## Capability Ownership Rule (2026-02-18)
- Public capability routes are always mounted and must remain browsable for guest and authenticated users.
- Private capability routes mount only when `authStatus = authenticated`.
- Auth-entry routes are public-shell routes for pre-auth interruption flows; they must remain outside private capability ownership and should redirect away when `authStatus = authenticated`.
- Capability ownership is structural (route-group placement), not a centralized route list.
- Host-scoped admin capabilities must be enforced at the route/page authority, not only hidden in navigation. If a capability is admin-subdomain-only, the page/route must reject vendor-host access even for admin-capable users; UI visibility rules are advisory, not authority.

## Documentation Immutability Rule (2026-02-22)
- Diagnostic and architectural reports under `MEMORY/behavioral-inconsistencies/` are immutable historical records.
- Existing report contents must not be deleted or overwritten.
- Any evolution must be recorded by either:
  - creating a new versioned report file, or
  - appending an `Addendum` section to the existing report.
- History preservation is mandatory; new findings must layer on top of prior records.

## Store Ownership Foundation (Phase A, 2026-02-22)
- Product store ownership foundation is persisted in API schema via nullable `products.store_uuid`.
- Product canonical leaf category foundation is persisted via nullable `products.leaf_category_uuid`.
- Store-allowed category foundation is persisted via `store_categories` with unique (`store_uuid`, `category_uuid`).
- Phase A remains additive/non-breaking: authorization enforcement is not enabled in this phase.
- Backfill authority is server-side command `vendor:backfill-store-foundation`; client payload cannot authoritatively assign ownership.

## Store Ownership Enforcement (Phase 2, 2026-02-23)
- Product authorization authority is `ProductPolicy` (create/viewAny/view/update/delete + category assignment check).
- Vendor product visibility is store-scoped: vendor index/show/edit/update/delete are restricted to products where `products.store_uuid == vendor_store.uuid`.
- Vendor create/update category assignment is valid only when leaf category is present in `store_categories` for the vendor store.
- Ownership identifiers (`store_uuid`) are server-derived from authenticated user context for vendor product mutation flows.
- Product payload persistence for ownership dimensions is canonical in API DTO/model mapping (`store_uuid`, `leaf_category_uuid`).
- API exception envelope must preserve authorization denials as HTTP 403 (not HTTP 500).

## Store Onboarding Category Foundation (Chunks 1 and 2, 2026-03-15)
- Store onboarding defaults are DB-backed and typed by `store_types`; they are not category-level global flags.
- Vendor store creation must select a store type that has an active onboarding set with categories.
- Store creation snapshots onboarding categories into `store_categories` in the same transaction; onboarding set tables are bootstrap sources, not runtime authorization authorities.
- Product authoring/category visibility continues to resolve from `store_categories`, not directly from onboarding-set tables.

## Store Authoring Readiness Guard (Chunk 4, 2026-03-15)
- Store existence alone is not sufficient for vendor product authoring.
- Vendor product authoring is ready only when the authenticated store has runtime category authority in `store_categories`.
- No-store vendors route to store creation prerequisites.
- Existing zero-category stores route to remediation/completion, not store creation and not product authoring.

## SKU Hard Enforcement (Phase 3, 2026-02-22)
- Product SKU uniqueness authority is database-level composite unique on (`products.store_uuid`, `products.sku`).
- For store-owned product creation without top-level SKU, API must allocate SKU server-side via deterministic store counter sequence.
- SKU allocation must be transactional and concurrency-safe at store scope (row-level lock on store counter).

## SKU Global Uniqueness Correction (2026-02-22)
- Product SKU uniqueness is marketplace-global (`UNIQUE(products.sku)`), not store-scoped.
- Product SKU allocation authority is server-side global allocator and must not derive uniqueness from `store_uuid`.
- `store_uuid` remains ownership/authorization scope only; it is not part of SKU identity.

## User-Visible Atomicity (2026-04-20)
- Fail-closed user contract: user-initiated actions that perform multiple side effects (DB row, file upload, external call, queue dispatch) must resolve to exactly one of two outcomes visible to the actor: fully succeeded, or nothing happened. Partial states are defects, not degraded modes.
- Corollary - premature persistence: a domain record must not be persisted before all out-of-band side effects it references have committed. Either order writes so the DB record is last, or wrap the whole sequence in a transaction with explicit compensation for each committed side effect on failure. Row-first flows must also be safe against mid-sequence crashes (dedicated staging status, purge and reaper paths that see it, concurrency guards that ignore it).
- Corollary - convention divergence: before introducing a new framework/library feature (config key, driver, adapter, macro, middleware option) for a concern that already exists in the repo, search for sibling solutions and mirror the dominant shape. A new key absent from every sibling is a red flag requiring written justification in the task report.
- Every user-facing failure path for a multi-step write must be verified against three crash interleavings: before the first side effect, between side effects, and after all side effects but before DB commit. Each must terminate in the fail-closed contract without orphan records, reserved concurrency slots, or stranded artifacts.
- Corollary - recoverable dead-ends: any server-side guard that blocks a user action because of pre-existing state (concurrency lock, ownership mismatch, rate limit, "already pending") must either (a) expose the blocking entity's identity in the error payload so the client can resume, or (b) be reachable from a UI surface on the same screen that lets the user inspect and act on that state. A guard with neither is a dead-end, and the guard itself is the defect - not the caller.
- Corollary - no silent auto-heal: do not "fix" a guard by having the server silently cancel, replace, or reinterpret the blocking entity on a second attempt. Silent mutation of user-visible state violates the fail-closed contract as surely as a partial write does. Recovery belongs to the user (via UI) or to an explicit background sweeper with bounded, predictable semantics (for example, the reaper), never to an implicit reinterpretation of a user action.

## Product Authoring Bootstrap Rule (2026-03-22)
- Product create/edit initialization must use deterministic server-resolved bootstrap data, not layered client-mount promise choreography.
- Category authoring context (`ancestors`, sibling category lists, specifications, attributes) must come from one backend contract, not multiple fan-out server actions during initial edit hydration.
- Edit payloads should embed the selected leaf category authoring context so existing-product hydration does not depend on post-mount category refetch.
- Server-hydrated edit/bootstrap payloads that populate form state must still respect input-boundary normalization rules; numeric form fields must be normalized back to string-form before entering frontend form state.

## Navigation Information Architecture (2026-04-20)
This invariant applies cross-stack to every user-facing navigation surface in the Bazarify ecosystem: vendor web sidebar, admin web sidebar, consumer web header, mobile tab bar, and any future navigation surface. Searchable terms for grep/recall: `object-action IA`, `navigation flattening`, `nav group`, `secondary navigation`, `information architecture`, `nav hierarchy`, `sidebar section`, `mental model alignment`.

- Object-action IA is canonical: top-level navigation entries name a domain object (noun: Products, Orders, Customers, Categories, Users, Sliders). Actions and views on an object (Import, Export, Reports, Bulk, Archive, Settings, Audit, New) are sub-navigation inside the owning object, never sibling top-level entries.
- URL hierarchy and nav hierarchy must agree: a route at `/<object>/<child>` must render as a child of `<object>` in the nav tree. Divergence between URL tree and visible nav tree is a correctness defect, not a styling preference.
- Flat IA antipattern is prohibited: promoting a secondary feature of an existing object to a top-level entry (for example a sidebar showing both `Products` and `Product Imports` as siblings) is a defect. The correction is always a group or sub-nav under the owning object, with the object's primary list as the default child.
- Group ownership is structural: every top-level group owns its children's routing, active-state highlighting, and breadcrumb projection. Adding a route under `/<object>/...` without registering it in the owning group's sub-nav is incomplete wiring.
- Action verbs live under their object: `New`, `Create`, `Import`, `Export`, `Bulk`, `Archive`, `Settings`, `Reports`, `Audit` are labels of actions on an object, not peers of it. If a sidebar, tab bar, or header promotes any of these to a top-level entry, that entry must be relocated under the owning object.
- Default landing for a group: the group's parent link resolves to the object's primary list (`/<object>`) unless the object legitimately has a multi-view dashboard distinct from the list. "Go to group" and "go to list" collapse to the same destination by default.
- Peer-shape consistency: all top-level entries in a given navigation surface must share shape. Mixing domain objects with verb-labeled entries (for example `Products`, `Product Imports`, `Orders`, `Store Onboarding` as siblings) breaks the user's mental model and is a navigation-flattening antipattern.
- Placeholder and unreachable entries are prohibited: a navigation entry whose target is `#`, `null`, or a not-yet-wired route must not ship. Either wire a real destination or remove the entry.
- Active-state colors must form a third semantic tier distinct from both the navigation chrome background (`--sidebar` / header bg) and the chrome foreground (`--sidebar-foreground` / header text). Re-using the chrome background as the active-item text color (or vice versa) collapses the `data-[active=true]` label into the active pill and is a contrast-collapse defect. The canonical tier is a `--sidebar-selected` / `--sidebar-selected-foreground` pair (or equivalent `*-selected` tokens per surface) that is visibly distinct from both chrome tiers in every theme (light + dark). Selected-tier colors must reuse tokens already established in the Bazarify ecosystem (e.g. `bazzarify-app/constants/Colors.ts`) rather than inventing new hex values.

## Deprecated API Discipline (2026-04-20)
This invariant applies cross-stack to every Bazarify codebase: the `bazzarify-vendor` Next.js vendor portal, the `bazzarify-docker` Laravel/PHP backend (including the admin surface), the `bazzarify-consumer` Next.js storefront, the `bazzarify-app` and `bazzarify-new-app` React Native/Expo mobile apps, and any future Bazarify sibling regardless of language or framework. Searchable terms for grep/recall: `deprecation`, `deprecated API`, `TS6387`, `@deprecated`, `E_USER_DEPRECATED`, `migration signal`, `supported replacement`, `zod flatten`, `prettifyError`, `flattenError`, `treeifyError`, `global repo rule`, `cross-sibling deprecation`.

- Zero-tolerance for deprecated APIs in new or modified code. Any symbol whose language server / type checker / linter / runtime flags a deprecation warning is a blocker, not a style preference. The bar is: if the current stack exposes a supported replacement, the replacement is mandatory — never author, preserve, or copy-paste deprecated usage into a diff.
- Deprecation warnings are structural correctness signals with the same priority as `any`, unhandled exceptions, and unused-imports: the CI diagnostic class (TypeScript `TS6387`, ESLint `deprecation/deprecation`, PHPStan `deprecatedInterface`/`deprecatedMethod`, PHP `E_USER_DEPRECATED`, Laravel framework deprecations, JSDoc / Swift / Kotlin `@deprecated`) is merge-blocking.
- Scope of migration: when a task touches a file that already contains deprecated usage in a call site relevant to the change, migrate every call site in the same file in the same PR. Do not defer "while I'm here" deprecation cleanup across unrelated files unless the task is explicitly a migration — but never re-author the deprecated symbol when writing new lines.
- Replacement lookup is mandatory before shipping: the replacement path for a deprecated symbol must be confirmed from the stack's current documentation (or source) and recorded in the per-stack migration map maintained under `MEMORY/skills/deprecation-migration/` so the next agent can short-circuit the lookup. Agents must both consult and extend that map.
- Known canonical mappings the brain currently owns (non-exhaustive; see `MEMORY/skills/deprecation-migration/SKILL.md` for the full list):
  - Zod v4: `ZodError.prototype.flatten()` → `z.flattenError(err)` (drop-in) or `z.prettifyError(err)` (preferred for logs, returns a path-grouped human-readable string). `ZodError.prototype.format()` → `z.treeifyError(err)`. `ZodError.prototype.errors` → `.issues`.
- Deprecated symbols used in logs or diagnostics are not a lower priority: a deprecated logger call that serializes as `{}` at runtime (because the replacement returns a different shape and the deprecated shape was silently hollow) is the exact failure mode that motivated this invariant. Deprecated diagnostic output is worse than no output because it suppresses the signal that would otherwise surface the bug.
- Per-sibling diagnostic class the invariant enforces (non-exhaustive; extend when a new sibling onboards):
  - `bazzarify-vendor` and `bazzarify-consumer`: TypeScript `TS6387`, ESLint `deprecation/deprecation`, and runtime `@deprecated` warnings from Next.js 15+ / React 19+ / Zod v4.
  - `bazzarify-docker` (Laravel/PHP backend, vendor API, admin API): PHPStan `deprecatedMethod` / `deprecatedInterface`, PHP `E_USER_DEPRECATED`, PHPDoc `@deprecated`, Laravel framework deprecation notices.
  - `bazzarify-app` / `bazzarify-new-app` (React Native/Expo): TypeScript `TS6387`, ESLint `deprecation/deprecation`, Expo SDK deprecation warnings, Kotlin `@Deprecated` / Swift `@available(*, deprecated)` in native modules.
  - Any future sibling: the diagnostic class its language server / linter / compiler emits is the authoritative merge-blocker, mapped into `MEMORY/skills/deprecation-migration/SKILL.md` on first encounter.

## Session Residue Discipline (2026-04-20)
This invariant applies cross-stack to every Bazarify codebase with the same enumeration as `## Deprecated API Discipline`: `bazzarify-vendor`, `bazzarify-docker`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future Bazarify sibling regardless of language or framework. Searchable terms for grep/recall: `residue`, `orphan`, `dead code`, `unconsumed schema`, `backward-compat alias`, `unpaired report`, `session close`, `future-proof schema`, `placeholder page`, `session residue`, `pre-close checklist`.

- Every task closes clean. A symbol introduced during a task (schema, type, helper, utility, component, page, migration, test fixture) that ends the session without a consumer outside its declaring file is a defect, not "future-proofing". Either consume it in the same PR by wiring it into the call site that motivated it, or delete it in the same PR.
- Backward-compat aliases with zero non-self consumers are dead code. `export type X = Y` where every call site already uses `Y` directly is residue — delete on the same edit. The same rule applies to PHP trait/interface aliases, re-exports, and Kotlin/Swift typealiases.
- Unpaired `REPORTS/TASK-*.md` artifacts break `CORE/TASK_LIFECYCLE.md`. Implementation without verification, or verification without implementation, must be reconciled in the same session — either by completing the missing half or by renaming the single artifact to reflect its actual scope (e.g. `-runtime-probe.md` when the content is a runtime observation rather than a full verification pass).
- Session-authored `TODO` / `FIXME` comments without an owner name and a tracked issue link are residue. If the work is genuinely deferred, file the issue and reference it in the comment in the same PR; otherwise do the work.
- Placeholder routes with `path: "#"`, stub files committed "to wire up later", and commented-out code blocks introduced during the session are residue — symmetric enforcement to deprecated usage.
- The `MEMORY/skills/residue-cleanup/SKILL.md` pre-merge checklist is the authoritative enforcement procedure and must run before any task is closed in any sibling repository.

## API Contract Parity — envelope + payload (2026-04-20)
This invariant applies to every Bazarify client that consumes the shared backend response envelope — `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling that parses a `{ data: { message, payload }, metaData: { error, errorCode, executionTime } }` response. Searchable terms for grep/recall: `envelope schema`, `payload schema`, `MetaDataSchema`, `ApiResponseSchema`, `ValidationException error shape`, `metaData.error`, `bootstrap/app.php exception handler`, `exception-handler path`, `happy-path schema`, `prettifyError`, `invalid input at metaData.error`, `expected record received array`, `PHP array dual-shape`, `serializer parity`, `leaf-field parity`.

- Client-side Zod schemas for the shared API envelope (`MetaDataSchema`, `ApiResponseSchema`, and every payload schema that composes into them) must reflect the **widest possible runtime shape** produced by the backend, including every path the global exception handler (`bazzarify-docker/src/backend/bootstrap/app.php`) can emit. A schema that only covers the happy path is a correctness defect, not a tightening opportunity — at runtime the envelope carries `ValidationException` (`metaData.error` = `Record<string, string[]>`), `AuthenticationException` / `AuthorizationException` / `QueryException` / `HttpException` (`metaData.error` = `string`), business-rule errors that emit heterogeneous maps (e.g. `{ field_name: string[], active_import: { uuid, status } }`), and the DTO default (`string|array|null`).
- Backend source of truth for the envelope shape lives in `bazzarify-docker/src/backend/app/DTOs/MetaDataDTO.php` and `bazzarify-docker/src/backend/app/DTOs/ResponseDTO.php`. The `MetaDataDTO::$error` signature (`string|array|null`) is the authoritative union; client schemas must accept every branch of it. If the backend DTO signature widens, the client schemas widen in the same PR; if it narrows, the same applies.
- **Payload-leaf parity (mandatory):** every leaf field inside `data.payload` maps 1:1 to a Zod field whose shape is derived from the backend serializer's runtime output — not from author intent, not from PHP type hints, not from DB cast metadata, not from the field name. The authoritative source for any leaf is the PHP construction site (the `$var = ...` that feeds the serializer array), not the declared return type or the Eloquent cast. A `Request<string, unknown>` declared because the field "feels like a dict" when the backend emits a list is a live bug, not a stylistic choice.
- **PHP `array` is a dual-shape type.** `$x = []` JSON-encodes as `[]` (empty list); `$x = ['k' => 'v']` as `{"k":"v"}` (object). Any backend field that can be empty will flip between the two unless the server normalizes it. Zod schemas for such fields must either accept both branches via `z.union([z.array(...), z.record(...)])` or the server must normalize (e.g. always emit `new \stdClass` for empty map). Canonical PHP → Zod mapping:
  - `$arr[] = 'x'` (list push) → `z.array(z.string())`
  - `$arr[$k] = 'x'` (keyed assign) → `z.record(z.string(), z.string())`
  - `$arr[$k][] = 'x'` (keyed push) → `z.record(z.string(), z.array(z.string()))`; empty → `[]`, so pair with `z.union([z.array(z.string()), z.record(...)])` when empty rows are possible
  - `$model->enumColumn?->value` (nullsafe enum access) → `z.string().nullable()`
  - `$model->relationLoaded(...) ? [...] : null` (conditional relation serialize) → `z.object(...).nullable()`
- Schema validation failures on envelope fields (`metaData.*`, `data.message`, `data.payload`) are almost always client-side schema defects, not backend bugs, because the backend emits the shape its DTO and serializer declare. Before assuming the backend is wrong, dump a sample of the real response, trace the offending leaf back to its PHP construction site, and cross-check it against this invariant; only then file a backend issue.
- Never silently re-log the same schema-validation event twice (once inline at the `!parsed.success` branch and again in the outer `catch`). Choose one logging site. The preferred pattern is to embed the `z.prettifyError(...)` string into the thrown `Error.message` so the single outer catch surfaces it.
- When a schema is widened to fix a runtime failure, annotate the schema field with a one-line comment citing the backend source (file + method or class + property) that produced the shape, so the next agent cannot tighten it back "for stricter typing" without re-discovering the same production bug.

## Diagnostic Log Serialization (2026-04-20)
This invariant applies to every Bazarify client surface that relies on server-side or browser-side `console.*` output to debug production incidents — `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and any future sibling. Searchable terms for grep/recall: `console.error {}`, `empty log object`, `RSC log serialization`, `Next.js error overlay {}`, `safeStringify`, `log payload stringify`, `diagnostic log discipline`.

- Passing a plain object as the second argument to `console.error` / `console.warn` inside a server action, route handler, or any surface whose output flows through the Next.js error overlay or RSC serialization boundary is forbidden. Overlay serializers collapse non-introspectable objects to `{}`, which suppresses the very diagnostic the log exists to produce. Stringify payloads at the call site (template literal + `JSON.stringify` or a `safeStringify` helper) before emitting.
- A `console.error` call that renders as `{}` in production logs is the same severity as a deprecated logger call that renders as `{}` — both suppress diagnostic signal and are merge-blocking under `## Deprecated API Discipline` and this invariant.
- Logged objects must include enough context to triage without a reproduction: marker tag, human message, stringified payload, stack. If any of these are missing, the log is incomplete — not sufficient even if it renders.
- Single source of truth for logging a given error class: if the inner branch already logs, the outer catch must not re-log the same event. Duplicate logs create the "one populated, one `{}`" pattern that masks which is the authoritative record.

## Edge-Layer Envelope Parity (2026-04-20)
This invariant applies to every Bazarify backend layer that can short-circuit a request before it reaches the controller — middleware, route filters, auth guards, rate limiters, request macros — in `bazzarify-docker` and every future sibling backend. Searchable terms for grep/recall: `middleware envelope`, `JsonResponse bypass`, `early return 400`, `short-circuit response`, `bootstrap app.php skipped`, `envelope parity`, `idempotency key 400`, `envelope at edge`.

- Every HTTP response a backend layer emits — including middleware, guards, filters, rate limiters, and any code path that can `return new JsonResponse(...)` before reaching the controller — must conform to the same canonical envelope (`ResponseDTO` with `data` + `metaData`) as controller responses. Returning a bare `{ message: ... }` JSON from middleware is forbidden because it bypasses the global exception handler in `bootstrap/app.php` and breaks every client whose schemas expect the envelope.
- The safest way to enforce this from middleware is to **throw** the appropriate typed exception (`ValidationException`, `AuthenticationException`, `AuthorizationException`, `HttpException`) so `bootstrap/app.php`'s render hook wraps it uniformly. Only return `JsonResponse` directly when the body is already built from `ResponseDTO`.
- Client-side envelope schema failures that report `expected object, received undefined at data` AND `at metaData` simultaneously are a signature of an edge-layer bypass of the envelope (typical causes: middleware direct returns, 404 HTML fallbacks, gateway/proxy pages, empty bodies). Treat that signature as a hint to inspect the middleware stack and any code that can short-circuit the request, not just the controller.

## Client/Server Identifier Format Parity (2026-04-20)
This invariant applies to every Bazarify client that generates identifiers for server-side validation — idempotency keys, correlation IDs, client-side request IDs, pre-allocated UUIDs, signed-upload tokens — in `bazzarify-vendor`, `bazzarify-consumer`, `bazzarify-app`, `bazzarify-new-app`, and future siblings. Searchable terms for grep/recall: `idempotency key format`, `client UUID fallback`, `crypto.randomUUID fallback`, `Math.random UUID`, `identifier contract`, `non-secure context UUID`, `uuid validate parity`.

- When a client generates an identifier that the server will regex-validate or schema-validate (Idempotency-Key, X-Request-Id, pre-allocated UUID, etc.), the client must use a generator that produces values matching the server's accepted format in **every runtime context** it can execute in. "Works in HTTPS/localhost, fails on LAN HTTP" is not acceptable.
- `crypto.randomUUID()` requires a secure context (HTTPS or localhost) in browsers. It is NOT available over plain `http://` on LAN IPs, which is a common dev/QA setup. Never ship a fallback like `${Date.now()}-${Math.random().toString(16)}` — the resulting string is not a UUID and will be rejected by any UUID validator. Prefer the `uuid` package's `v4()` (pure JS, works everywhere) or omit the header entirely if generation fails.
- When graceful degradation is acceptable (e.g. idempotency keys where the server treats the absence of the header as a valid "no idempotency requested"), omitting the header is always preferable to sending a malformed value.
- If the server tightens its accepted format (e.g. UUID v1-7 → UUID v7 only), every client that generates the identifier must migrate in the same release train; a format divergence between client and server is merge-blocking.

## Binary-Endpoint Middleware Allowlist Parity (2026-04-20)
This invariant applies to any Bazarify backend that runs an `Accept: application/json`-gating middleware (`EnsureAcceptJson`, `ForceJsonResponse`, content-negotiation guards) ahead of the API routes — currently `bazzarify-docker` via `Modules\AuthManagement\Http\Middleware\EnsureAcceptJson`. Searchable terms: `JSON request required`, `wantsJson`, `EnsureAcceptJson`, `binary route middleware 400`, `download route 400 envelope`, `Accept application/zip middleware`, `path allowlist drift`.

- A middleware that short-circuits non-JSON requests with an envelope-wrapped 400 is the correct default posture (blocks accidental browser navigation to API routes, enforces the content contract) but **becomes a defect farm** when the binary-route exemption is expressed as a path-string allowlist (`if (! $request->wantsJson() && ! $path->contains('product-imports/template') && ! $path->endsWith('/error-report')) { return 400; }`). Every new binary download endpoint added to the codebase — catalog ZIP, invoice PDF, receipt PDF, QR code, store-logo export, any future export — must be manually added to the allowlist, and the omission is **invisible from the controller**: the request never reaches the controller, the response is a structurally valid envelope (`Content-Type: application/json`, `errorCode: 400`, `metaData.error: "JSON request required."`), the browser receives those JSON bytes with whatever `Content-Disposition` the proxy added, and users see "unsupported format" / "corrupt archive" because they are trying to open a JSON blob as a ZIP/PDF. This is structurally the same class of failure as `Edge-Layer Envelope Parity` — the envelope IS honoured here, but the route's semantic contract (binary download) is not.
- Diagnostic signature (copy into every new binary-endpoint PR's test notes):
  - Browser: "unable to expand … unsupported format" / "not a PDF" / broken image.
  - `curl` through the proxy: `Content-Type: application/json`, body is `{"data":...,"metaData":{"error":"JSON request required.","errorCode":400}}`, size 100-200 bytes.
  - `curl` direct to backend: same JSON envelope, same 400.
  - `php artisan route:list --path=<new-endpoint>`: the route IS registered; the middleware chain includes the Accept-gating middleware.
  - `ZipArchive::open()` on the source artifact in tinker: opens cleanly.
- Canonical fixes, in order of structural strength:
  1. **Tactical (ship-now)**: add the new path to the middleware's allowlist using the same matcher style (`$path->contains('product-imports/catalog')`). Must happen in the same PR as the new endpoint, not as a follow-up.
  2. **Structural (recommended)**: refactor the allowlist from path-string matching to `Accept`-header matching — pass the request when `$request->wantsJson()` is true OR `Accept` names any of `application/zip`, `application/pdf`, `application/octet-stream`, `text/csv`, `application/vnd.openxmlformats-officedocument.*`, `image/*`. Every future binary endpoint then works automatically because the client already declares its expected MIME, and `text/html` from browser navigation still gets blocked. This is the industry-standard form of content-negotiation middleware.
  3. **Defensive**: move binary routes into a dedicated route group that does NOT apply the Accept-gating middleware. Cleanest for repos with few binary endpoints and many JSON endpoints.
- Pre-merge audit for any new binary endpoint:
  - `rg "wantsJson|expectsJson|acceptsJson" backend/ --type php` → list every middleware that gates on request content-negotiation.
  - For each such middleware, open its `handle()` method and confirm the new endpoint's path OR MIME is covered.
  - Reproduce via `curl -H 'Accept: application/zip'` (or the target MIME) and confirm the response's first 4 bytes are the target format's magic number, not a JSON envelope.
- This rule composes with `## Binary Response Discipline Under Octane` (which governs the transport layer) and `## Edge-Layer Envelope Parity` (which governs non-binary envelope bypass). Together they fence the three failure modes — the middleware blocks before dispatch (this rule), the controller emits binary through the wrong response class (binary discipline), and the middleware returns a bare non-envelope JSON (edge-layer parity).

## Binary Response Discipline Under Octane (2026-04-20)
This invariant applies to every Bazarify backend route that returns binary content (`application/zip`, `application/pdf`, `application/octet-stream`, `image/*`, `audio/*`, `video/*`, `application/vnd.*` Office/Excel/Word payloads) under a persistent-worker runtime that captures `echo` output through an output buffer — currently `bazzarify-docker` on FrankenPHP + Laravel Octane, and any future sibling on Octane / Swoole / RoadRunner. Searchable terms for grep/recall: `streamDownload zip corrupt`, `unsupported format zip`, `Octane binary echo`, `PK magic missing`, `BinaryFileResponse Octane`, `zip unable to expand`, `binary output buffering`, `streamDownload application/zip`.

- `response()->streamDownload(fn() => echo $bytes, ...)` is **text-payload-only** under Octane/FrankenPHP. Octane captures the streaming callback's `echo` output through PHP output buffering and re-emits it as a single response body; that pipeline has documented edge cases where binary bytes (null bytes, `\x80-\xFF`, control characters, multi-byte sequences that are not valid UTF-8) get normalized, re-encoded, or dropped. CSV and plain-text payloads survive the round-trip because they are ASCII/UTF-8 safe; ZIP/PDF/image payloads are corrupted at the first non-ASCII byte and arrive at the client with a wrong magic number (`PK\x03\x04` missing from the ZIP header), surfacing as `unsupported format` / `cannot expand` / `corrupt archive` / `not a PDF` / broken image errors.
- Canonical pattern for binary downloads: build the file to a real filesystem path, then return `response()->download($path, $filename, ['Content-Type' => '<mime>'])->deleteFileAfterSend()`. Under the hood this uses Symfony's `BinaryFileResponse`, which Octane ships through `X-Sendfile` / `fpassthru` semantics without running the bytes through PHP's output buffer. `BinaryFileResponse` also sets `Content-Length` correctly, which is required for many clients (macOS Archive Utility, some proxies) to treat the response as non-chunked binary.
- Client-side proxies (Next.js route handlers, Cloudflare Workers, any BFF layer that re-emits an upstream binary response) must buffer binary bodies via `await upstream.arrayBuffer()` and re-emit as `new Response(buffer, ...)`, not pass the raw `ReadableStream` through. ReadableStream passthrough for binary is fragile: chunk boundaries, `Content-Encoding` reinterpretation, and fetch's auto-decompression can combine to deliver slightly-different bytes to the browser. For small binary payloads (< a few MB), buffering is strictly safer and has no meaningful performance cost. Text passthrough via ReadableStream remains fine.
- Diagnostic recipe when a binary download from a Bazarify backend route arrives corrupt at the client:
  1. `curl` the backend endpoint directly (bypass Next.js / BFF) and compare file bytes and magic number (`xxd file.zip | head -2` — expect `504b 0304` for ZIP, `2550 4446` for PDF, `8950 4e47` for PNG).
  2. If direct-curl bytes are wrong → backend is using `streamDownload` on binary; migrate to `response()->download(...)`. If direct-curl bytes are correct → proxy is stream-passing; migrate to `arrayBuffer()`.
  3. Inspect the builder output in isolation via `php artisan tinker` to confirm the source file is itself valid before concluding the transport is broken.
- This rule composes with `## Persistent-Worker Reload Parity`: after switching a route from `streamDownload` to `response()->download`, Octane workers must be reloaded before re-testing, or the old broken handler will still be live.

## Persistent-Worker Reload Parity (2026-04-20)
This invariant applies to every Bazarify backend served by a persistent-worker runtime that caches PHP bytecode/objects between requests — currently `bazzarify-docker` (FrankenPHP + Laravel Octane) and any future sibling on Octane/Swoole/RoadRunner/Ray. Searchable terms for grep/recall: `octane reload`, `frankenphp reload`, `worker staleness`, `octane cache`, `post-edit runtime parity`, `controller edit not picked up`, `payload leaf missing after backend edit`, `schema validation failed after adding field`, `stale workers`.

- Laravel Octane / FrankenPHP workers cache classes, controllers, service-container bindings, and serializer output shapes across requests. A source edit to a controller, serializer, DTO, middleware, route, or model IS NOT live until the workers are explicitly reloaded. Workers do not auto-reload on file change by default.
- Any change that widens a backend payload (new leaf, new envelope field, new enum value in a serialized column, new optional field surfaced to the client) requires `php artisan octane:reload` inside the backend container **before** asserting the matching client schema change works end-to-end. Without the reload, a freshly-tightened client schema will fail against the stale worker's still-old response shape.
- Canonical reload command (works from any cwd):
  ```
  docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp php artisan octane:reload
  ```
  Fallback when `BAZZARIFY_DEV_PATH` is not set: `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan octane:reload`.
- **Diagnostic signature:** a client schema failure at a leaf that EXISTS in the freshly edited backend source (grep the controller and confirm the field is emitted) but is missing at runtime points at worker staleness, NOT at a contract drift. Reload workers first and re-reproduce before widening the schema defensively.
- Conversely, **never** mask a real contract drift by making a new field optional on the client just because "it works after reload but not before" — that hides the reload requirement from the next agent and re-introduces the full defect class. The correct order is: edit backend → reload Octane → edit client schema to require the new field → verify end-to-end.
- This invariant composes with `## API Contract Parity — envelope + payload`: payload-leaf parity is a source-level rule; worker-reload parity is the runtime rule that makes the source-level rule observable. Both must hold for a change to be considered merge-ready.

## Live-Catalog Sample Parity (2026-04-20)
This invariant applies to every Bazarify surface that ships user-facing examples, sample payloads, or downloadable templates referencing **taxonomy-owned keys** (category slugs, specification keys, attribute names, attribute value labels, tax rules, shipping classes, payment method codes). Searchable terms: `hardcoded sample row`, `template drift`, `FIELD_GUIDE example wrong`, `docs drift from system`, `sample CSV wrong taxonomy`, `import template fictional data`, `live catalog parity`.

- A template, sample payload, or in-product example that **hardcodes taxonomy-owned keys/labels as constants** is a defect farm: the live system owns the truth (what specs ASUS Laptops has, what attribute values a category allows, what category slugs exist per store), and any constant captures a snapshot that silently goes stale the moment product ops add/rename/remove a value. Users who copy the template faithfully hit "not linked to the selected category" / "value is not valid" errors that the template itself implied were correct. The brain treats hardcoded taxonomy in user-facing samples as a bug, not a placeholder.
- Canonical pattern: the sample generator receives the actor's resolved **scope** (store for vendor, `target_store_uuid`-gated store for admin) and queries the **same models the validator queries** — not a parallel constants file. For bulk import this is `Store::sellableCategories()` → first category → `Specification::whereIn('uuid', $category->specifications)` for spec keys and `Attribute::whereIn('uuid', $category->attributes)->with('attributeValue')` for attribute names + first-value-per-attribute.
- Diagnostic signature: user error says `"X is not linked to the selected category"` where `X` is a plausible real-world value (not a typo, not missing quotes) AND the CSV they uploaded came from the system-provided template AND the category they selected exists — this is almost always live-catalog-sample drift. Confirm by dumping the first sellable category's actual attribute/spec taxonomy and comparing to the template row.
- Pre-merge checklist when shipping any `/template`, `/sample`, `/example`, or `/guide` endpoint that returns taxonomy-bearing values:
  1. Does the endpoint resolve the actor's scope (store/tenant/org) the same way the paired validator does?
  2. Does the sample generator call the same models/tables the validator queries, or does it read from a `const` / `array` literal?
  3. If an admin actor can hit the endpoint, does it require the same gating parameter as the companion catalog/export endpoint (`target_store_uuid`, `org_uuid`, etc.)?
  4. Does the frontend disable the download button until the gating parameter is present, mirroring the catalog/export button's disabled state?
  5. Does the `FIELD_GUIDE` / inline example block pull from the same generator as the downloadable template, so the on-page copy and the CSV file never disagree?
- **Postel's Law at the validator boundary.** User-entered identifiers for taxonomy (spec keys, attribute names, attribute value labels) MUST be matched case-insensitively and whitespace-trimmed (`Str::lower(trim($input))`) against a normalized lookup map that preserves the system's canonical casing. The validator rewrites the user's payload keys to canonical casing after the match, so downstream processors see a consistent shape. Strict equality on user-typed taxonomy is a UX defect, not a correctness requirement — the authoritative identifier is already a UUID-resolved value. Hard-matching string casing just punishes users for the template's own inconsistencies.
- This invariant composes with `## API Contract Parity — envelope + payload` (the endpoint shape) and `## Binary-Endpoint Middleware Allowlist Parity` (the transport). Live-Catalog Sample Parity governs the **semantic content** inside the binary/JSON artifact.

## Validation Rule Affordance Parity (2026-04-20)
This invariant applies to every Bazarify input surface (upload forms, multi-row editors, CSV/JSON builders, bulk action screens) whose server-side validator enforces **cross-row, cross-field, or cross-entity integrity rules** that the user cannot infer from the field labels alone. Searchable terms: `rule surfaced only after failure`, `cryptic validation error`, `hidden grouping rule`, `import_key integrity`, `cross-row rule`, `UX affordance parity`, `validation rule surfacing`, `pre-upload callout`.

- **Symmetric obligation.** When a validator enforces a rule that is not obvious from the field label (e.g. "rows sharing this key must keep these columns identical", "variants must exhaust every attribute combination", "the sum of split amounts must equal the parent total", "status X requires field Y also transitioning"), the input surface that produces that payload MUST surface the rule **at the point of action** — inline, visible without a click, placed between the data entry control and the submit button — not only in a separate help page, a tooltip, or the downloadable template.
- Rationale: a rule enforced only at validation time is a rule the user discovers by failing. Discovery-by-failure is acceptable only for typos and malformed values; it is **not** acceptable for business rules about how rows/fields relate to each other, because the user has no field-level signal telling them to look. "The user should read the template description" is not a substitute — users treat the sample CSV as data, not documentation.
- Canonical placement for bulk/multi-row surfaces:
  1. A prominent callout (amber/warning variant) directly above the file/row inputs, stating the rule in one sentence.
  2. The affected columns/fields listed explicitly as chips or mono-spaced tokens so the user can grep their own payload.
  3. A companion "what differs" list when the rule is about field partitioning (product-level vs variant-level, header-level vs line-item-level, parent vs child), so the user understands both halves of the constraint.
  4. A reference tab/section directly below with the same rule restated in longer form, for users who want the full contract.
- Diagnostic signature: user reports a validation error whose message names a field they DID fill ("Rows sharing the same import_key must keep product-level fields identical", "Variant attributes must include a value for `colors`", "Split amounts do not sum to total"), and the input surface contains no visible text mentioning that rule before submission. Fix is UI-only — surface the rule; do not relax the validator.
- Anti-pattern: "the backend already returns a helpful error message" — true but irrelevant. A rule that is only discoverable via the error channel burns one user's upload/batch/attempt to teach them something the input surface could have shown for free.
- This invariant composes with `## Navigation Information Architecture` (where the surface lives) and `## User-Visible Atomicity` (what happens when validation fails) — together they form the fail-closed **and** fail-informed user contract.

## SSR Render Determinism (2026-04-20)
This invariant applies to every Next.js client component that renders user-supplied or dynamically derived content into the DOM on both the server and the client. Searchable terms: `hydration mismatch`, `server rendered HTML didn't match`, `DOMParser SSR`, `window is not defined`, `typeof window !== 'undefined'`, `isomorphic sanitizer`, `dangerouslySetInnerHTML hydration`, `Date.now in render`, `Math.random in render`.

- **Pure derivation must be identical on server and client.** Any function used during render — especially helpers that feed `dangerouslySetInnerHTML`, `className` switches, conditional JSX branches, or text content — MUST produce byte-identical output given the same input on Node SSR and in the browser. A function that returns different results in the two environments guarantees a hydration mismatch.
- **Banned inside render-time helpers (module-level or called in the render phase):**
  - Environment checks like `typeof window !== "undefined"` or `typeof document !== "undefined"` that branch output. These are acceptable only to guard *side-effects* (e.g. registering an event listener in `useEffect`), never to produce different visible output.
  - Browser-only APIs: `DOMParser`, `document`, `window`, `navigator`, `localStorage`, `IntersectionObserver`, `requestAnimationFrame`. If one is needed for pure transformation (e.g. sanitizing HTML), replace with an environment-agnostic implementation (regex / string parsing / a library shipped with a pure JS fallback).
  - Non-deterministic sources: `Date.now()`, `new Date()`, `Math.random()`, `crypto.randomUUID()` — when used to produce rendered text/attributes. Compute these in `useEffect` and commit via state, or accept the value as a prop from a server component that captures it once.
  - Locale-sensitive formatters called without an explicit locale: `toLocaleString()`, `toLocaleDateString()`, `Intl.*` with the environment default. Always pass an explicit locale and timezone, or defer formatting to `useEffect`.
- **Diagnostic signature.** Next.js hydration error banner shows a diff where the server tree has one class/text (often an "empty" fallback) and the client tree has another (the real content). The offending component almost always contains either a browser-only API call or an undeclared environment branch inside a pure helper. The `+ Client / - Server` block in the error points directly at the mismatched element.
- **Anti-pattern: "guard with `typeof window`".** `if (typeof window === "undefined") return ""` does not fix the mismatch — it causes it. Server returns `""`, client returns real HTML, and React aborts hydration. The fix is to remove the environment dependency, not to hide it.
- **Fallback pattern when a browser API genuinely is required** (e.g. a canvas-based renderer, a drag-drop preview): render a stable placeholder that is identical server/client, then upgrade to the real output in `useEffect` via state. Never branch the initial render itself.
- This invariant composes with `## Edge-Layer Envelope Parity` (contract symmetry across the boundary) and `## API Contract Parity` (shape symmetry). Together: the server-to-client boundary must be deterministic at both the transport and the render layers.

## Sparse-Variant Edit Parity (2026-04-20)
This invariant applies to any editor that authors a set of records whose identity is a combination of independent dimensions (product variants keyed by attributes, pricing rules keyed by region × tier, feature flags keyed by env × cohort, etc.). Searchable terms: `variants grid duplicate`, `cartesian placeholders`, `empty variant row`, `bulk import edit`, `sparse matrix edit`, `generateCombinations`, `variantData keys`, `variant cartesian`, `placeholder variant`.

- **The editor's displayed row set must be the authoritative record set, not a synthetic cartesian product of the dimensions' selected values.** An editor that renders every `values[A] × values[B] × …` combination will invent records for sparse matrices (the canonical case: bulk-imported data) and show empty "duplicates" the user never created.
- **Source-of-truth rule.** The data store (e.g. `variantData` keyed by the combo) drives the rendered rows. The dimension-selector state (e.g. `variantSelections`) drives *what the user can toggle*, not *which rows exist*.
- **Toggle semantics.**
  - Toggling a value ON in an already-active dimension: seed new rows = `value × cartesian(other active dimensions' selected values)`, preserving any existing rows.
  - Toggling a value OFF in an active dimension: drop only the rows containing that value at that dimension's index; never regenerate from cartesian.
  - Toggling a dimension from empty to non-empty (or vice versa): rebuild from cartesian of the new selection set, preserving data by key where keys still match.
- **Hydration rule.** When loading an existing entity for editing, seed the data store with exactly the records that exist. Do not expand into cartesian "to be helpful". The user did not request every combination; the backend did not store every combination; inventing them is a lie about the entity's state.
- **Diagnostic signature.** User reports variants "duplicated" or "showing twice — one empty one with data" after bulk/partial import. DB inspection shows strictly fewer rows than the grid displays. The missing information is always the same: the UI confused *selectable values* with *existing records*.
- **Anti-pattern: "cartesian product is just a convenience for the user".** It is not — for sparse-authored entities it silently enrols the user in creating records they don't want, either by forcing them to blank every empty cell to satisfy validation, or by submitting garbage that the backend rejects only at the validation stage. Prefer an explicit "Add variant" affordance over auto-generated placeholders when the editor supports sparse matrices.
- This invariant composes with `## User-Visible Atomicity` (do not write placeholder records on the user's behalf) and `## Live-Catalog Sample Parity` (editor affordances must reflect live entity state, not a synthetic ideal).

## Variant Editor Parity (2026-04-20)
This invariant extends `## Sparse-Variant Edit Parity` and defines the contract for any combinatorial authoring surface (product variants, pricing tiers, feature-flag matrices). Scope: Bazarify product variant editor (`bazzarify-vendor` hook `useVariant`, components `AttributeSelector`, `VariantGrid`, `ProductVariant`, and the backend rules in `CreateProductRequest`, `UpdateProductRequest`, `RetailProductStrategy::update`, `RetailVariantOpsInterface::deleteMany`). Searchable terms: `variant editor`, `add variant`, `delete variant`, `removed_variant_uuids`, `bulk edit variants`, `attribute cap`, `Shopify convention`, `three attribute limit`, `generate missing combinations`, `cascade delete variant`.

0. **Create vs edit parity.** Every rule below applies identically to both product-create and product-edit authoring flows, except where the rule explicitly differentiates. Hooks, components and state machines must not branch silently on `mode`. When create and edit diverge, the divergence must be spelled out in code comments and reflected in backend validation (e.g. `removed_variant_uuids` may be empty-only on create).
1. **Row identity is UUID or stable tmp-id, never index.** Server-persisted rows key on `uuid`. Pre-persist rows key on a stable session-lifetime `tmp-<uuid>` allocated at row creation and cached per `comboKey` in a ref. React keys, focus targets, image input refs, and bulk-selection state must all use `rowId`, never `index`. Index-only keys re-mount inputs on every mutation and break focus, image refs, and selection.
2. **Explicit per-row affordances.** Every grid row exposes an explicit delete control. Deleting a UUID-backed row stages its UUID in `removed_variant_uuids[]` (a separate top-level FormData field, not embedded in the variants array) so the backend can soft-delete it atomically in the update transaction. Deleting a `tmp` row is a local-only drop. On delete of a UUID-backed row, the UX shows a confirmation dialog; local-only drops may skip confirmation.
3. **Cartesian is opt-in, never authoritative.** The initial 0 → 1 dimension transition *may* bootstrap a cartesian to unblock authoring, but every subsequent value toggle, and every new row beyond the bootstrap, must go through one of: (a) explicit "Add variant" affordance that creates one row at a time from selected attribute values; (b) explicit "Generate missing combinations" button that fills holes in the existing matrix; (c) "toggle value ON in an active dimension" which seeds the new-value × cartesian(other actives) rows per `## Sparse-Variant Edit Parity`. Never regenerate the entire grid from cartesian in response to a single-value change on an already-active dimension.
4. **Cascade-delete confirmation.** Removing an attribute value that would delete more than one existing row requires an explicit confirmation dialog disclosing how many rows will be removed and how many of those are server-persisted. Create-mode copy frames the action as "drop variants you configured"; edit-mode copy frames it as "stage saved variants for deletion". Server-persisted rows remain protected by the `nonRemovable` lock unless the confirmation flow explicitly unlocks them (for now, the lock remains — removal of a value used by a saved variant is blocked at the selector level).
5. **Attribute dimension cap.** Products cap at **3 distinct attribute dimensions** (Shopify convention). The cap is enforced at three layers: (a) backend in `CreateProductRequest::withValidator` and `UpdateProductRequest::withValidator` using `VariantAttributeCap`; (b) frontend hook `useVariant` rejects dimension-expanding toggles when the cap is reached and returns `{ ok:false, reason:"cap" }`; (c) frontend `AttributeSelector` disables the "add a value" control on inactive attributes once the cap is reached and shows a tooltip explaining why.
6. **Grandfather clause for legacy data.** Edit mode for a product that currently has more than `MAX_ATTRIBUTE_DIMENSIONS` distinct attributes (legacy / migration / bulk-import artefacts) must remain editable: the cap for such a product is `max(MAX_ATTRIBUTE_DIMENSIONS, initialActiveAttributeCount)`. No new dimensions can be added past the current count; existing attributes may be edited, their values toggled, and rows deleted. This rule applies at both backend (`UpdateProductRequest` passes `max(3, VariantAttributeCap::countForProduct($product))` as the effective cap) and frontend (`useProductAuthoring` passes the same formula to `useVariant` via `attributeCap`).
7. **Bulk edit is rowId-driven.** Bulk selection uses `rowId` so a selection survives any grid mutation that preserves rows (value toggles, reorder, bulk price/stock apply). Bulk `apply` mutates only selected rows and leaves others untouched. The bulk bar is not authoritative — it is a convenience over the same per-row mutation API.
8. **FormData envelope.** Staged deletions travel as `removed_variant_uuids[N]` alongside existing `removed_product_image_uuids[N]` and `variants[N][removed_image_uuids][M]` envelopes. The backend treats an absent or empty `removed_variant_uuids` as "no deletions" and rejects non-empty arrays on create (`size:0` rule).

This invariant composes with `## Sparse-Variant Edit Parity` (rendered rows derive from the record set) and `## SSR Render Determinism` (client components in the variant editor must avoid browser-only APIs in render-time helpers).

## Tenant-Scoped Summary Envelope (2026-04-20)
Any "overview" or "dashboard"-style read surface that spans orders, products, imports, stores, or users must obey this invariant. Scope: backend `Modules/Dashboard` (`DashboardController`, `DashboardService`, `DashboardScope`, `OrdersAggregator`, `ProductsAggregator`, `ImportsAggregator`, `TenantsAggregator`, `AttentionBuilder`, `KpiPayload`) and frontend `bazzarify-vendor/src/modules/dashboard`. Searchable terms: `dashboard summary`, `dashboard scope`, `tenant scope`, `overview endpoint`, `KPI envelope`, `period toggle`, `attention queue`, `sparkline`, `revenue per store`.

1. **One endpoint, one envelope.** Summary reads are a single invokable `GET /api/v1/dashboard/summary?window=7d|30d|90d` (windows enum-validated in a FormRequest). The response rides the canonical envelope (`data.payload.summary`) and its payload shape is schema-validated on the consumer with `z.safeParse` — a validation failure returns `{ error }`, never silently falls back to a partial UI.
2. **Scope is resolved once, per request.** A readonly `DashboardScope` value object collapses the authenticated user to `{ kind: 'vendor'|'global', storeUuids }` in a single call site (`DashboardScope::fromUser`). Aggregators accept `DashboardScope` and apply tenant predicates exactly once per query. Admin + super-admin collapse to `global` in phase 1 until a store-allowlist model exists; that divergence is documented at the scope call site, not silently behind role checks inside each aggregator.
3. **Vendor scope must not leak cross-tenant rows.** For orders, the vendor predicate joins `order_items.store_uuid` (revenue sums `order_items.row_total` restricted to that store), not the order's `grand_total`, because a single order may contain items from multiple stores. A feature test seeding two stores and asserting vendor totals omit the other store is merge-blocking.
4. **KPI shape is uniform.** Every tile is a `KpiPayload { value, previous, deltaPct, sparkline }`. `deltaPct` is `null` when previous is `0` and current is `0` (no signal), `100.0` when previous is `0` but current is `> 0`, otherwise a two-decimal percentage. Sparkline length equals the window's day count. Consumers render the delta pill's direction and color strictly from `deltaPct`; never infer trend from `value` alone.
5. **Period is a URL-first concern.** The window lives in the query string, not in a body or client state store. The frontend period toggle updates the URL via `router.replace` inside a `useTransition` so the server component refetches once; there is no client-side cache of the summary payload.
6. **Attention queue is composed, not queried.** `AttentionBuilder` owns zero database queries; it derives items from aggregator outputs plus a small set of user/scope signals (vendor without store, failed/partial imports, stale drafts, stuck-confirmed orders). Adding a new attention kind means adding an aggregator-level counter first, then a builder branch — never a direct query in the builder.
7. **Caching is keyed on scope identity.** The service wraps the build in `Cache::remember("dashboard:summary:{scope->cacheKey()}:{window}:vN", 60, ...)`. Vendor cache keys include the sorted store UUID set; global keys are a single `global` token. A cache-store failure must fall through to uncached computation, never to an error page.
8. **Default column / global scope interaction.** Raw `GROUP BY` aggregations over `Product` (or any model with a `DefaultColumn`-style scope that appends primary/status columns to explicit selects) must call `->withoutGlobalScope(DefaultColumn::class)` before the aggregation. Otherwise Postgres strict mode rejects the query at runtime. Applies to any future aggregator that joins/groups over these models.

Merge-blocking across every repo that ships an overview/dashboard surface. Composes with `## API Envelope Schema Contract` (shape parity between controller and consumer schema) and `## Contract And Envelope` (canonical `data + metaData`).
