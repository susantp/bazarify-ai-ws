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

## Product Authoring Bootstrap Rule (2026-03-22)
- Product create/edit initialization must use deterministic server-resolved bootstrap data, not layered client-mount promise choreography.
- Category authoring context (`ancestors`, sibling category lists, specifications, attributes) must come from one backend contract, not multiple fan-out server actions during initial edit hydration.
- Edit payloads should embed the selected leaf category authoring context so existing-product hydration does not depend on post-mount category refetch.
- Server-hydrated edit/bootstrap payloads that populate form state must still respect input-boundary normalization rules; numeric form fields must be normalized back to string-form before entering frontend form state.
