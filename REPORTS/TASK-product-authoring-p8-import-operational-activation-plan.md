# Product-authoring P8 — import and operational activation plan

Status: **P8.1–P8.5 implementation and verification complete; controlled wholesale activation was verified and rolled back with no broad activation**
Prepared: 2026-09-16  
Continuation baseline: backend story merge `ca807fa`; Brain `7d98643`.

## Problem statement

P6 defines wholesale as the first non-retail family and P7 defines its
consumer/cart/order/fulfillment contract, but wholesale remains intentionally
inactive. P8 must make import and activation safe without changing the
existing retail CSV contract or creating a second authorization authority.

The current import implementation is retail-shaped: its CSV definition has no
family discriminator or MOQ field, preflight rejects profiles whose `import`
capability is disabled, and `ProductImportProcessor` builds `retail` payloads
and calls `RetailProductStrategy` directly. The wholesale profile explicitly
reports `Wholesale import is not available yet.` This is the correct fail-closed
baseline; enabling the enum or profile alone would create a partial family.

## Confirmed facts

- The canonical backend is `/Users/apache/techbizz/bazzarify/src/backend`.
- Existing retail import is a staged CSV + required ZIP workflow with streamed
  processing, contiguous `import_key` grouping, SKU checks, image checks,
  row-level errors, idempotent processing, cancellation, retention cleanup,
  and queue-backed progress.
- The retail contract is centralized in
  `Modules/ProductManagement/app/Support/ProductImportCsvDefinition.php` and
  must remain byte/behavior compatible for retail callers.
- Preflight resolves each category through
  `CategoryAuthoringProfileResolver` and rejects missing profiles and profiles
  without the `IMPORT` capability.
- Processing currently hardcodes `ProductType::RETAIL` and
  `RetailProductStrategy`; wholesale products cannot be imported through the
  current path even if a profile is later marked import-capable.
- `CategoryAuthoringProfileData::wholesale()` enables MOQ and core product
  capabilities but deliberately disables import with an explanatory reason.
- Profile definitions are immutable and versioned. The active profile pointer
  is category-owned; products retain the profile version used at authoring.
- `CategoryAuthoringProfileVersionCreator` exists as a backend service, but the
  category API currently creates retail profiles by default and has no
  administrator-controlled activation/readiness workflow for a non-retail
  family.
- Existing product/profile and wholesale-detail persistence exists, including
  the additive `wholesale_product_details` table and its positive MOQ guard.
- The import roadmap explicitly requires unchanged retail import, complete
  family field/image/idempotency/grouping/error semantics, existing-product
  validation, one-profile-at-a-time activation, and rollback that preserves
  retail behavior.

## Assumptions requiring validation during APPLY

- Wholesale import will reuse the existing variant/image/SKU persistence and
  order semantics, adding only the family-owned MOQ field to the import
  contract. No new fulfillment or payment behavior is introduced by P8.
- Activation should be administrator-only and category/profile scoped. A
  profile must not become active merely because a product type is declared or
  a client sends a type value.
- Existing products in a category must either resolve to the selected profile
  and have a valid wholesale detail row, or block activation with actionable
  diagnostics. Automatic reinterpretation or destructive backfill is out of
  scope.
- The first implementation slice can be backend-only and read-first; vendor
  and client surfaces should consume the resulting backend contract after its
  semantics are verified.

## Root-cause analysis

The remaining gap is a missing activation contract, not a missing enum. The
current system has separate pieces (versioned profiles, family strategy,
retail import, and wholesale extension storage) but no single gate proving that
all pieces needed by an activated category are registered, import-capable,
data-consistent, and observable. Directly widening the retail CSV definition
or flipping the wholesale `IMPORT` flag would bypass that gate and could route
wholesale rows into retail persistence.

## Affected modules and ownership

### Backend (`src/backend`)

- ProductManagement profile/registry/resolver services and models.
- ProductManagement import definition, preflight validator, processor, import
  model/status, and feature tests.
- Administrator category/profile endpoint or action, policy, and readiness
  diagnostics.
- Wholesale strategy/detail validation and existing-product integrity checks.

### Vendor (`src/vendor`)

No code change in the first slice. Later work may add an admin activation and
family-import surface only after the backend contract is stable; the vendor
must render backend metadata and errors rather than own activation rules.

### Consumer/mobile (`src/consumer`, `src/mobile`)

No P8 code change is expected for the import-readiness slice. P7 commerce
contracts remain the authority for buyer behavior.

### Infra (`infra`)

No code change in the first slice. Queue/runtime changes are considered only if
the existing import worker contract cannot execute the approved family handler.

### Brain

Owns this plan, roadmap status, active continuation context, invariants, and
verification evidence. It does not implement backend behavior.

## Solution strategy

### Slice P8.1 — activation-readiness audit (first APPLY slice)

Add a backend-owned, administrator-only readiness service that evaluates one
category/profile candidate without mutating activation state. It should report:

1. category authorization and sellability;
2. active/versioned profile identity and status;
3. registered strategy/handler availability;
4. required capabilities for the selected family, including import;
5. import contract version and supported family fields;
6. existing products whose immutable profile reference disagrees with the
   candidate profile;
7. missing, duplicate, or invalid family extension rows (MOQ for wholesale);
8. whether rollback/deactivation can leave the retail profile and import path
   untouched; and
9. stable machine-readable error codes plus human-readable remediation.

The first slice exposes this as a narrow admin read/preview contract (or a
command if the existing admin API surface is not yet the right boundary) and
adds unit/feature tests. It must not activate wholesale or alter the retail
CSV definition.

### Slice P8.2 — family import contract

After the audit contract is green, define a versioned family import contract
separate from `ProductImportCsvDefinition`. For wholesale, explicitly freeze
MOQ representation, field requiredness, grouped-row semantics, image rules,
idempotency key behavior, SKU uniqueness, and row/error codes. Resolve the
family handler through the existing strategy registry and reject a family when
its import contract is absent or incomplete.

### Slice P8.3 — profile-aware preflight and processing

Refactor import orchestration to resolve the category profile once per group,
select the registered family import adapter, and pass the normalized payload to
the matching persistence strategy. Preserve the current retail path as an
unchanged adapter. Add wholesale extension persistence transactionally with
the product group so a failed group leaves no product/detail half-state.

### Slice P8.4 — guarded activation mutation

Add an administrator-only activation action that creates a new immutable
profile version (or selects a prevalidated version) only when P8.1 readiness
passes and P8.2/P8.3 contract registration is complete. The action must be
transactional, idempotent for the same category/profile version, emit an audit
record/log, and provide a deactivation/rollback path that restores the prior
profile pointer without rewriting existing products.

### Slice P8.5 — operational surfaces and evidence

Add vendor/admin presentation only after backend semantics pass: show the
resolved profile/import eligibility, readiness failures, activation state, and
row errors from backend payloads. Add metrics/log fields for unsupported family,
missing profile, profile mismatch, and extension-integrity failures. Run the
full cross-repository verification and document one controlled category
activation; leave all other wholesale categories inactive.

## Side effects and safeguards

- Retail CSV headers, guide payload, template, processing strategy, and seeded
  retail behavior stay unchanged and receive regression coverage.
- Existing products are never silently reprofiled. Mismatches block activation
  and produce diagnostics.
- Profile definitions remain immutable; activation creates a new version or
  changes the category pointer only through the guarded administrator action.
- Family import processing remains queue/idempotency aware and keeps the
  current fail-closed upload and group transaction behavior.
- No client-supplied `type`, category selection, or capability flag becomes an
  authority. The backend resolves the profile and strategy again.
- No consumer/mobile activation is implied by adding an import contract.
- No release branch merge or broad category activation is part of P8 while
  these phase tasks are incomplete.

## Verification strategy

### First slice (P8.1)

- Unit tests for readiness outcomes: missing profile, inactive profile,
  unsupported/unregistered family, import-disabled profile, missing MOQ detail,
  profile mismatch, and fully ready candidate.
- Feature tests proving administrator-only access, stable envelope/error codes,
  no mutation on preview, and retail readiness remains unchanged.
- Architecture checklist and `git diff --check`.

### Import slices (P8.2–P8.3)

- Retail contract snapshot and existing ProductImport feature suite.
- Wholesale grouped-row, MOQ, image, SKU, idempotency, unsupported-field, and
  row-error tests.
- Transaction tests proving product and family detail commit together or not at
  all; repeated validation/processing remains idempotent.
- ProductManagement PHPStan/Pint, architecture checks, migration status, and
  Octane reload/live runtime checks.

### Activation and operational slices (P8.4–P8.5)

- Guarded activation/deactivation tests, audit-log assertions, and rollback
  preserving a retail category's behavior.
- Vendor admin/browser checks for readiness and one controlled activation.
- Consumer/mobile compatibility checks confirming no buyer surface changes
  before P7 activation criteria are met.
- Queue-worker and failure telemetry checks using existing infra runbooks.

## Chunking and stop conditions

Apply one slice at a time. P8.1 is the proposed first slice because it makes
the missing safety boundary concrete without widening import behavior. Stop if
the audit reveals unresolved P7 commerce semantics, missing wholesale detail
integrity, or a need to reinterpret existing products; record the blocker and
do not activate a family. Each slice has its own verification gate before the
next slice begins.

## Documentation impact

After an approved and verified implementation slice, update:

- this report with implementation and verification evidence;
- `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md` with P8 status;
- `MEMORY/ACTIVE_CONTEXT.md` with the next continuation point;
- `MEMORY/change-log.md` for durable activation/import decisions;
- `MAP/behavior-map.md` if verified import or activation behavior changes; and
- backend/vendor runbooks and contract fixtures when their boundaries change.

No documentation commit is proposed before the APPLY verification gate is
approved.

## Architecture checklist result

- Ownership stays in ProductManagement/backend for domain rules and profile
  authority; vendor remains presentation; infra remains runtime orchestration.
- Retail, client envelope, and existing P7 contracts remain explicit
  preservation constraints.
- The readiness service is a single backend authority, not a parallel client
  configuration system.
- The design follows existing registry, versioned-profile, transaction, queue,
  and row-error patterns; no new framework dependency is assumed.
- The first slice is proportionate and read-first, limiting blast radius while
  the wholesale import contract is still undefined.

## Approval gate

P8.1 was approved, implemented, verified, committed as backend `5ac89b8`, and
pushed on `product-authoring-pluggable-families/p8-activation-readiness`.
P8.2 (the separate family import contract) was implemented and verified as
backend `e1bad7f` on `product-authoring-pluggable-families/p8-family-import-contract`.

## P8.3 implementation and verification addendum (2026-09-16)

P8.3 was implemented on backend branch
`product-authoring-pluggable-families/p8-family-import-processing` and committed
as `258adce`. The processor now resolves the family contract and category
profile per group, applies the registered family adapter, selects the matching
persistence strategy, and persists wholesale MOQ details through the existing
transaction boundary. Retail header matching remains order-independent and the
existing retail path remains the compatibility default. Wholesale import and
activation are still fail-closed until P8.4.

Evidence is recorded in
`REPORTS/TASK-product-authoring-p8-family-import-processing-implementation.md`
and
`REPORTS/TASK-product-authoring-p8-family-import-processing-verification.md`.
## P8.4 implementation and verification addendum (2026-09-16)

P8.4 was implemented on backend branch
`product-authoring-pluggable-families/p8-guarded-activation`, committed as
`ad9fc56` and pushed. The backend now
offers administrator-only, transactional activation and rollback for immutable
category authoring profiles. Candidate activation requires readiness,
strategy registration, import capability, and the registered family import
contract. Existing products are protected from silent reprofile; rollback is
blocked when the active profile is already in use. Structured activation and
rollback events are written to the application log.

Verification passed with 147 ProductManagement tests / 611 assertions,
targeted PHPStan, explicit containerized Pint, architecture checks, route
listing, Octane reload, and `git diff --check`. No vendor or buyer UI changed,
so browser operational walkthrough and complete upload/queue evidence remain
P8.5. No broad wholesale activation or release merge is implied.

Evidence is recorded in
`REPORTS/TASK-product-authoring-p8-guarded-activation-implementation.md`
and
`REPORTS/TASK-product-authoring-p8-guarded-activation-verification.md`.

## P8.5 operational evidence checkpoint (2026-09-16)

The compatibility and telemetry slice is pushed: backend `969f40b` on
`product-authoring-pluggable-families/p8-operational-evidence` and vendor
`e01e6d3` on `product-authoring-pluggable-families-p8-operational-evidence`.
The in-app Browser upload/validation/Redis queue processing path passed on
2026-09-17. At this checkpoint the admin category page had no readiness or
activation UI; the remaining work was the admin surface followed by a
controlled browser activation walkthrough. No broad activation or release
merge was implied.

## P8.5 admin activation surface addendum (2026-09-17; historical snapshot)

The vendor admin readiness/activation/rollback surface is verified. Vendor UI
commit `3054d18` and Brain verification commit `a4fe37a` are pushed. The real
non-retail activation walkthrough remains open: the UI currently selects an
existing profile UUID, while the backend also supports submitting a new profile
definition. No wholesale category has been activated and no release merge has
occurred.

## P8.5 controlled activation and runtime-health addendum (2026-09-18)

The backend-driven candidate-selection follow-up completed the controlled
walkthrough: wholesale v2 was activated on `Verification Electronics` with
readiness passing, then rolled back to retail v1. Wholesale v2 remains as
deprecated profile history; no products were reprofiled, no other category was
changed, and no broad activation or release merge occurred. The local dev
queue-worker healthcheck mismatch was also corrected in infra commit `b1c6963`
and verified; its inherited HTTP metrics probe is disabled to match production.
See `REPORTS/TASK-product-authoring-p8-operational-evidence-verification.md`
for the runtime evidence and the remaining worker-stall observability gap.
