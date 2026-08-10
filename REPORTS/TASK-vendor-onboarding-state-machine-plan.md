# Vendor Onboarding State Machine Plan

## Problem Statement

Vendor onboarding on the backend `cosmetic` branch already has a working sequence, but its state is implicit. The application currently infers progress from a combination of vendor role membership, store existence, and sellable category assignments. Controllers, session payloads, frontend guards, admin views, and product policies each interpret parts of those facts.

The goal is to refactor that existing behavior into an explicit, backend-owned state machine following the architecture presented in Jake Bennett's Laracon US 2023 talk: persist one explicit state, represent each state with a class, represent lifecycle events with methods, let the current state decide which events are legal, reject invalid transitions explicitly, and keep controllers thin.

This is a behavior-preserving architecture plan. It does not add KYC, manual review, approval, rejection, suspension, or payout states without a separate product decision.

## Confirmed Facts

### Current backend behavior on `origin/cosmetic`

- Vendor signup requests an OTP and verifies it before creating or upgrading an identity.
- Successful verification either:
  - creates a new user with the `vendor` role, or
  - upgrades an eligible existing `consumer` to `consumer + vendor`.
- A token is issued after successful vendor registration or upgrade.
- A vendor may exist without a store.
- Store creation requires a valid active store type whose active onboarding category set contains sellable categories.
- Store creation and the initial `store_categories` snapshot happen synchronously in one database transaction.
- Product-authoring readiness is currently inferred as `sellable_categories_count > 0`.
- Existing zero-category stores are treated as remediation cases.
- Product authoring remains authorized from runtime `store_categories`, not from onboarding-set tables.
- Admins can change a store's runtime category assignments and can add onboarding defaults to existing stores through an explicit bulk-apply operation.
- Admin and vendor payloads already expose derived readiness information, but no onboarding state is persisted.
- No vendor-onboarding state enum, state-class hierarchy, transition API, or transition-specific domain error currently exists.

### Existing workspace direction

- Backend owns business-critical status transitions and authorization.
- Store onboarding sets are bootstrap inputs only; `store_categories` remains runtime category authority.
- Store existence alone is not product-authoring readiness.
- The workspace already requires explicit state-machine boundaries for lifecycle-heavy domains, but the inventory implementation currently stops at an enum and service-level updates; it is not yet the full state-class pattern from the talk.
- One canonical user identity may hold both consumer and vendor roles; role upgrade and store onboarding remain separate concerns.

### State-machine pattern taken from the talk

- Draw the state chart before implementation.
- Persist an explicit status instead of inferring state from scattered booleans and timestamps.
- Model each state as a class.
- Model events as methods on the state contract/base class.
- Put default invalid-transition behavior in the base state.
- Override only the transitions legal for a concrete state.
- Let the model resolve its current state object through a `state()` method.
- Controllers delegate an event to the current state instead of repeating conditionals.

Bazarify should adapt the pattern to its existing architecture: state classes own transition legality and next-state semantics, while application actions own database transactions and cross-aggregate side effects.

## Assumptions

- The first implementation must preserve the currently shipped lifecycle rather than designing an unconfirmed marketplace approval process.
- OTP request/check is an authentication and identity-proof protocol, not a durable vendor-onboarding state. The onboarding aggregate begins only after vendor capability has been granted successfully.
- One user currently owns at most one vendor store. The migration must audit this assumption before adding or relying on uniqueness constraints.
- A store with at least one sellable runtime category is onboarding-ready under current product rules.
- Removing all sellable runtime categories from a ready store makes it remediation-required again.
- Future compliance/review states may be added later through the same state machine, but they are not placeholder states in phase one.

## Root Cause Analysis

The present flow is an implicit state machine:

| Current facts | Current inferred meaning | Current behavior |
| --- | --- | --- |
| Vendor role, no store | Store setup pending | Route to store setup |
| Vendor role, store, zero sellable runtime categories | Remediation required | Block product authoring and route to remediation |
| Vendor role, store, one or more sellable runtime categories | Ready | Permit entry to product authoring |

Because that meaning is reconstructed instead of persisted and transitioned through one authority:

- lifecycle rules are distributed across authentication, store creation, user serialization, frontend navigation, dashboard attention, and product authorization;
- a new state would require adding more conditionals in several places;
- invalid transitions do not have one domain error contract;
- concurrency around store/category changes is not expressed as onboarding transition concurrency;
- tests verify individual endpoints but do not provide a complete transition matrix;
- admins and vendors receive projections of inferred facts rather than a canonical onboarding state and allowed next action.

## Architecture Decision

Introduce a dedicated `VendorOnboarding` aggregate in `Modules/Vendor`. Do not put onboarding status directly on `users` or `stores`:

- `User` is the canonical identity and role holder; onboarding is not an authentication status.
- `Store` is an operational marketplace entity; onboarding starts before it exists.
- A separate aggregate provides one lifecycle identity across registration completion, store creation, remediation, and readiness without overloading either model.

The aggregate is one-to-one with an eligible vendor user. It owns the explicit onboarding state. It may reference the store after store creation, but it must not replace `Store` or `store_categories` as operational authorities.

### Initial states

Use names that describe durable business state rather than UI route names:

1. `store_setup_pending`
   - Vendor capability exists.
   - No vendor store has completed setup.
   - Initial state for both new vendors and upgraded consumers.

2. `remediation_required`
   - A store exists but has no sellable runtime category authority.
   - Primarily represents legacy/incomplete stores and later loss of all sellable category assignments.

3. `ready`
   - Store setup completed with at least one sellable runtime category.
   - The onboarding workflow has no currently required action.

Do not add `registered`, `otp_pending`, or `phone_verified` states. Those belong to authentication/verification and would create a second representation of identity verification.

Do not add `approved`, `rejected`, `suspended`, or `under_review` until their actors, rules, transitions, permissions, and operational consequences are specified.

### Initial events and legal transitions

| Current state | Event | Next state | Required invariant |
| --- | --- | --- | --- |
| New aggregate | `start` | `store_setup_pending` | User has vendor capability |
| `store_setup_pending` | `completeStoreSetup` | `ready` | Owned store exists and has at least one sellable runtime category |
| `store_setup_pending` | `requireRemediation` | `remediation_required` | Migration/reconciliation finds an owned zero-category store |
| `remediation_required` | `restoreCategoryAuthority` | `ready` | Store has at least one sellable runtime category |
| `ready` | `removeCategoryAuthority` | `remediation_required` | Store has no sellable runtime categories |

All other event/state combinations fail with a typed `InvalidVendorOnboardingTransition` domain error. Repeating a completed HTTP request should be handled explicitly at the application boundary as an idempotent replay or a conflict containing the existing onboarding/store identity; state methods must not silently reinterpret an invalid event.

### State chart

```mermaid
stateDiagram-v2
    [*] --> StoreSetupPending: start after vendor capability is granted
    StoreSetupPending --> Ready: completeStoreSetup
    StoreSetupPending --> RemediationRequired: requireRemediation during backfill/reconciliation
    RemediationRequired --> Ready: restoreCategoryAuthority
    Ready --> RemediationRequired: removeCategoryAuthority
```

### Authority boundaries

- `VendorOnboarding.state` is the authority for onboarding workflow position.
- `store_categories` is still the authority for category-based product authorization.
- Vendor role membership is still the authority for vendor capability.
- OTP verification service is still the authority for phone verification.
- Store type onboarding sets are still bootstrap defaults, not live authorization.
- Product policies must remain fail-closed against actual store/category authority even when onboarding state is `ready`.
- State synchronization is mandatory whenever an authorized backend mutation changes the facts that affect onboarding state.

This deliberately avoids using the state value as a replacement for authorization data. The state machine coordinates the workflow; existing domain tables continue to own operational facts.

## Proposed Implementation Shape

Keep the feature inside `Modules/Vendor` and separate domain transition rules from Laravel transport and transaction orchestration.

Suggested responsibility layout:

```text
Modules/Vendor/app/Onboarding/
  Domain/
    VendorOnboardingState.php
    InvalidVendorOnboardingTransition.php
    States/
      VendorOnboardingStateContract.php
      BaseVendorOnboardingState.php
      StoreSetupPendingState.php
      RemediationRequiredState.php
      ReadyState.php
  Application/
    StartVendorOnboarding.php
    CompleteVendorStoreSetup.php
    SynchronizeVendorOnboardingReadiness.php
    BackfillVendorOnboarding.php
```

The exact names may be adjusted to match neighboring Laravel conventions during implementation, but the responsibility boundary should remain.

### Aggregate and persistence

Add a `vendor_onboardings` table with the minimum durable fields:

- `uuid`
- `user_uuid` — unique foreign key to the canonical user
- `store_uuid` — nullable reference populated after store setup, if retaining it does not duplicate an already-enforced one-to-one relationship
- `state` — indexed string cast to the onboarding-state enum
- standard timestamps and soft-delete behavior consistent with the module

The explicit `state` is authoritative. Timestamps may support audit/analytics later but must not be used to infer current state. Do not introduce a transition-history table in the first slice unless an audit requirement is confirmed.

`VendorOnboarding::state()` resolves the persisted enum/value to the matching concrete state object and fails loudly on unknown values.

### State classes

- The contract lists the complete event vocabulary.
- The base state implements every event by throwing `InvalidVendorOnboardingTransition` with current state, attempted event, onboarding UUID, and actionable context.
- Concrete states override only their legal events.
- State classes decide legal transition and next state.
- State classes do not parse requests, issue HTTP responses, or perform frontend navigation.
- State classes should not independently open nested transactions.

### Application actions

Application actions coordinate transitions with existing model mutations:

- lock the onboarding row before a transition;
- execute store/category writes and the state transition in the same transaction;
- verify ownership and category facts at the transition boundary;
- emit domain/application events only after the database state is safe;
- return a result suitable for the canonical response envelope;
- translate typed domain errors only at the HTTP edge.

The state-class pattern from the talk remains visible (`$onboarding->state()->completeStoreSetup(...)`), while transaction and cross-aggregate concerns remain in application actions to match Bazarify's ownership rules.

## Integration Plan

### Registration integration

Refactor successful vendor verification so one transaction performs:

1. Create or lock the canonical user.
2. Add vendor capability when eligible.
3. Create the one-to-one onboarding aggregate in `store_setup_pending` if absent.
4. Create the Sanctum token or otherwise ensure a token failure cannot report total failure after leaving a partially upgraded identity.

Both new-vendor registration and consumer-to-vendor upgrade use the same `StartVendorOnboarding` application action. Existing vendors return the current explicit conflict contract and do not create another onboarding aggregate.

### Store creation integration

Replace direct lifecycle decisions in `StoreController::store` with `CompleteVendorStoreSetup`:

1. Lock the onboarding aggregate and validate it is in `store_setup_pending`.
2. Resolve the active onboarding category set.
3. Create the owned store.
4. Snapshot sellable onboarding categories into `store_categories`.
5. Invoke `completeStoreSetup` and persist `ready`.
6. Commit all writes together.

The visible outcome remains fail-closed: either the configured store and ready transition both exist, or neither does.

### Admin category integration

Every backend mutation capable of changing a store from zero to non-zero sellable categories or the reverse must call `SynchronizeVendorOnboardingReadiness` in the same transaction:

- direct per-store category sync;
- explicit onboarding-default bulk apply;
- future category removal/deactivation flows that affect sellability;
- backfill/remediation commands.

Changing future-store onboarding sets does not transition existing stores until the explicit bulk-apply action changes their runtime categories.

### Read contract integration

Replace client-side reconstruction of onboarding state with a backend projection such as:

```json
{
  "onboarding": {
    "state": "store_setup_pending",
    "next_action": "create_store",
    "product_authoring_ready": false
  }
}
```

The precise DTO shape should be locked before implementation and mirrored by vendor schemas in the same release slice. `next_action` and readiness are projections supplied by the state object; they are not separately mutable fields.

Existing `store`, `category_count`, and compatibility fields may remain for one migration window if consumers still require them. Removal happens only after contract consumers migrate.

### Frontend integration

The vendor frontend should route from the explicit backend state:

- `store_setup_pending` -> store setup prerequisite;
- `remediation_required` -> remediation surface;
- `ready` -> requested vendor capability, subject to backend authorization.

Frontend guards remain UX orchestration only. They must not implement a second transition table or mutate onboarding state.

## Backfill and Deployment Strategy

Build an idempotent backend command with dry-run/report mode before enforcing the new contract.

Mapping rules:

| Existing data | Backfilled state |
| --- | --- |
| Vendor role and no store | `store_setup_pending` |
| Vendor role, exactly one store, zero sellable runtime categories | `remediation_required` |
| Vendor role, exactly one store, one or more sellable runtime categories | `ready` |

The command must report and stop short of guessing for anomalies such as:

- one vendor identity owning multiple stores;
- a store owner lacking vendor capability;
- duplicate onboarding records;
- broken store/user foreign-key relationships;
- onboarding state/facts that cannot be reconciled safely.

Recommended rollout order:

1. Add nullable/additive persistence and state classes.
2. Deploy and run dry-run backfill.
3. Resolve reported anomalies.
4. Run the idempotent write backfill.
5. Integrate registration and store/category mutations.
6. Expose the read contract and migrate frontend consumers.
7. Enforce non-null/uniqueness constraints only after data verification.

## Chunked Delivery Plan

### Chunk 1 — State foundation and migration audit

- Add onboarding state enum/value, aggregate, state contract, base state, and three concrete state classes.
- Add typed invalid-transition error.
- Add additive migration.
- Add dry-run/backfill command with anomaly reporting.
- Add unit transition-matrix tests.

Success condition: every legal and illegal transition is explicitly tested, and existing vendor data can be classified without changing runtime behavior.

### Chunk 2 — Registration start boundary

- Introduce `StartVendorOnboarding`.
- Integrate new vendor creation and consumer upgrade.
- Make vendor capability, onboarding creation, and token issuance fail-closed.
- Preserve existing response-envelope behavior.

Success condition: both registration paths create exactly one `store_setup_pending` onboarding aggregate; replay and already-vendor behavior are explicit.

### Chunk 3 — Store completion and readiness synchronization

- Introduce `CompleteVendorStoreSetup`.
- Route store creation through the state machine.
- Synchronize state in direct category assignment and bulk apply.
- Add locking and concurrency tests.

Success condition: store/category/state writes are atomic, zero-category stores cannot become ready, and category loss/restoration transitions correctly.

### Chunk 4 — Read contract and vendor UI migration

- Add canonical onboarding projection to vendor/admin payloads.
- Mirror the DTO in vendor schemas.
- Route prerequisite/remediation/ready UX from explicit state.
- Retain backend policy checks against real store/category authority.

Success condition: frontend code no longer reconstructs onboarding lifecycle from `store` and `category_count`, while product authorization remains backend-owned.

### Chunk 5 — Constraint hardening and documentation reconciliation

- Verify production-like backfill output.
- Add final non-null/unique constraints where safe.
- Remove compatibility projections only after consumers migrate.
- Update workspace invariants/behavior map and create operational runbook entries after verified implementation.

Success condition: explicit state is the only onboarding workflow authority and no stale implicit transition path remains.

This should be delivered as multiple governed slices. Combining registration, schema migration, store creation, admin category mutation, and frontend routing into one change would be too broad to verify safely.

## Affected Modules and Repositories

### Backend (`ecommerce`, current work on `cosmetic`)

- `Modules/AuthManagement/app/Http/Controllers/Vendor/VendorRegistrationController.php`
- `Modules/AuthManagement/app/Http/Controllers/Vendor/ShowVendorUserController.php`
- `Modules/AuthManagement/tests/Feature/VendorRegistrationUpgradeTest.php`
- `Modules/AuthManagement/tests/Feature/VendorUserStoreReadinessTest.php`
- `Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
- `Modules/Vendor/app/Http/Controllers/Store/AdminStoreOnboardingController.php`
- `Modules/Vendor/app/Models/Store.php`
- new vendor-onboarding domain/application/persistence classes
- new migrations, factory/fixtures, command, and focused tests
- product policies and import guards for regression verification only; their category authority must not move into the onboarding state machine

### Vendor frontend

- Vendor auth/session schema and hydration boundary
- `requireVendorStoreGuard` and onboarding navigation projection
- store prerequisite, remediation, and completion routes
- admin onboarding/readiness visibility surfaces

The vendor frontend checkout is not present in the current local `/Users/roblinguser/misc` workspace, so its exact current files must be re-inspected before Chunk 4 implementation.

### Workspace brain

- This plan lives in `REPORTS/` as an active architecture artifact.
- `MEMORY/invariants.md`, `MAP/behavior-map.md`, distilled memory, and change log should change only after implementation verification and explicit verification-gate approval.

## Side Effects and Risks

- **Duplicate authority:** Persisted onboarding state can drift from store/category facts unless every authoritative mutation uses the synchronization action. Product policy must continue checking operational facts.
- **Registration partial failure:** The current token-generation boundary may leave an upgraded identity after a failed response. The registration slice must explicitly make the visible outcome atomic.
- **Concurrency:** Two store-creation or admin category requests can race. Lock the onboarding/store rows and rely on database uniqueness, not request-time checks alone.
- **Legacy anomalies:** A backfill that guesses around multiple stores or broken ownership can encode bad state permanently. Report anomalies and resolve them explicitly.
- **Contract drift:** Vendor frontend schemas must widen/change in the same release slice as backend payload changes.
- **State explosion:** Do not add states for UI loading, OTP delivery, form pages, or hypothetical compliance workflows.
- **Transition side effects:** Email, queue, or external actions introduced later should be dispatched after commit or through an outbox-compatible boundary; state persistence must not claim success if required side effects fail.
- **Soft deletion/restoration:** Define how restoring a user/store/onboarding record reconciles state before enabling those flows.

## Verification Strategy

### Transition matrix tests

- Each concrete state permits only documented events.
- Every undocumented state/event pair throws the typed domain error.
- Unknown persisted state values fail loudly.
- State capability projections (`next_action`, readiness) match the concrete state.

### Registration feature tests

- New vendor -> one user, vendor role, one onboarding row in `store_setup_pending`, one usable token.
- Existing consumer upgrade -> same user, both roles, one onboarding row, one usable token.
- Existing vendor replay -> no duplicate onboarding row and explicit response.
- Ineligible existing identity -> no role/onboarding mutation.
- Token/onboarding failure -> no partially visible vendor upgrade.

### Store and category feature tests

- Pending onboarding + configured store type -> store, category snapshot, and `ready` in one transaction.
- Missing/empty onboarding category set -> no store and no state transition.
- Concurrent store creation -> exactly one store and one transition.
- Zero-category legacy store -> `remediation_required`.
- Add first sellable category -> `ready`.
- Remove last sellable category -> `remediation_required`.
- Additive bulk apply never removes existing categories and restores eligible remediation cases.

### Authorization regression tests

- `ready` with intentionally corrupted/missing category authority still fails product mutation at backend policy level.
- Vendor cannot transition another vendor's onboarding.
- Admin category actions retain role gates.
- Onboarding sets remain bootstrap-only and cannot directly authorize products.

### Backfill verification

- Dry-run counts equal independently queried vendor/store/category cohorts.
- Re-running the command produces no duplicate records or state churn.
- Anomalies include stable entity identifiers and actionable reasons.
- PostgreSQL and SQLite test behavior is checked where constraints differ.

### Cross-repository verification

- Backend focused Pest suites for registration, onboarding transitions, store creation, admin category management, product ownership, and import readiness.
- Full relevant backend module suite after focused tests.
- Vendor schema/type-check and targeted route/guard tests when that checkout is available.
- Octane reload before live contract verification.
- Canonical response envelope verified for invalid transitions and concurrency conflicts.

## Definition of Done

- Vendor onboarding has one persisted explicit state and one state-class transition authority.
- Current behavior is represented by the three agreed states without adding speculative workflow.
- Registration/upgrade creates the onboarding aggregate atomically.
- Store creation and category-authority changes transition through application actions and state classes.
- Controllers do not contain onboarding transition condition trees.
- Frontend consumes backend state/projections instead of reconstructing lifecycle state.
- Product authorization still derives from actual store/category authority.
- Backfill is idempotent, dry-runnable, and anomaly-safe.
- Legal and illegal transition matrices are covered by tests.
- Workspace documentation is reconciled only after implementation verification and user approval.

## Source References

- [Jake Bennett, "State Machines" — Laracon US 2023](https://www.youtube.com/watch?v=1A1xFtlDyzU)
- [Jake Bennett, "State Machines in Laravel" slide deck](https://speakerdeck.com/jacobbennett/state-machines-in-laravel)
- [Rough Laracon US 2023 state-machine notes](https://gist.github.com/markjaquith/dcb0c32cf670ae22d1c96a608bff1672)
- `MEMORY/invariants.md`
- `MAP/behavior-map.md`
- `MEMORY/distilled/vendor-store-and-product-ownership.md`
- `REPORTS/TASK-store-onboarding-chunk4-analysis.md`
- `REPORTS/TASK-store-onboarding-chunk4-implementation.md`
- `REPORTS/TASK-store-onboarding-chunk6-implementation.md`
- `REPORTS/TASK-consumer-to-vendor-upgrade-chunk3-analysis.md`
- `REPORTS/TASK-inventory-reservation-analysis.md`
- Backend `origin/cosmetic` vendor registration, store onboarding, category authority, and readiness implementation inspected on 2026-08-10.
