# Product authoring pluggable families — implementation plan

## Problem statement

The retail-only product-authoring rollout has established the first category-owned authoring profile and capability boundary, but the code and database are not yet genuinely extensible for future product families such as services or virtual products.

The current backend contains a `ProductPersistenceStrategy` interface and a `RetailProductStrategy`, but `ProductStrategyResolver` still hard-codes retail support. The product request, persistence, vendor UI, import pipeline, cart, order, inventory, and fulfillment paths still contain retail assumptions. `wholesale` and `virtual` exist as enum values but are deliberately rejected because no complete strategy exists.

This plan defines the next architecture slice. It preserves the existing retail behavior, introduces a common product core with type-specific extensions, and makes product-family code resolvable through explicit SOLID boundaries. No new product family is activated by this plan until its backend, vendor, consumer, and fulfillment contracts are complete.

## Confirmed facts

### Existing code boundary

- `ProductPersistenceStrategy` currently defines `create(array, string): void` and `update(Product, array): void`.
- `RetailProductStrategy` implements that contract and currently owns retail product creation/update orchestration, product image persistence, product SKU allocation, and retail variant operations.
- `RetailVariantOpsInterface` separates retail variant behavior from the strategy.
- `ProductStrategyResolver` is a static resolver with a hard-coded `ProductType::RETAIL` support check and a hard-coded `match` to `RetailProductStrategy`.
- `ProductAuthoringRequestResolver` resolves the selected category profile, checks the submitted type against that profile, rejects disabled capabilities, and returns the server-resolved type.
- Product controller create/update actions still call the static strategy resolver directly.
- The current strategy interface is too narrow to describe authoring metadata, family-specific validation, catalog projection, purchase semantics, or fulfillment behavior.

### Existing database boundary

- `products` already stores common product identity, type, name, SKU, slug, description, highlights, specifications, base price, status, store ownership, leaf category, and audit fields.
- Product SKU has a database-level global unique constraint and a backend allocator.
- `variants` stores variant identity, product ownership, SKU, price, stock, and availability. Variant SKU is currently globally unique.
- Variant attributes and image relationships are separate tables/relations.
- Store authorization is persisted in `store_categories` with a unique store/category pair.
- Categories currently have a JSONB `authoring_profile` with type, status, capabilities, and unavailable reasons. Existing categories were backfilled with an active retail profile.
- Category `attributes` and `specifications` are existing taxonomy/authoring inputs. They are not a universal product-family extension schema.
- Product type is currently a PHP enum with `retail`, `wholesale`, and `virtual`. Only retail is supported by the strategy resolver.
- The current order-item table has polymorphic `orderable_uuid` and `orderable_type` fields, but current cart and inventory flows are variant-oriented and enforce stock/availability semantics.

### Existing vendor and commerce boundary

- Assigned vendor categories are resolved from `store_categories`; onboarding category-set tables are bootstrap sources, not runtime authorization authority.
- Vendor authoring bootstrap receives the resolved category profile and capabilities.
- The vendor UI currently renders the common retail form and capability-aware retail controls.
- Consumer/mobile product contracts remain retail-compatible and no new product family is exposed.
- Cart add/increment paths check variant inventory. Order items snapshot SKU, name, variant attributes, quantities, prices, tax, shipping, and fulfillment-related quantities.

## Architectural objective

Build a product-family architecture with these properties:

1. A common `Product` aggregate owns universal catalog identity and authorization scope.
2. Each supported family owns its distinct persistence extension and business rules.
3. Category authorization selects a server-owned family/profile; client input never selects backend authority.
4. A family can be added by registering its definition, handler, validators, persistence extension, and commerce contract without editing a retail-specific conditional throughout the system.
5. Existing retail create, edit, import, cart, order, SKU, inventory, and fulfillment behavior remains compatible.
6. Unsupported families fail closed at the backend profile/handler boundary and are not exposed by enum values alone.
7. Consumer activation occurs only after pricing, availability, cart/order, fulfillment, cancellation/refund, and schema semantics are explicit for that family.

## Target domain shape

### Common product aggregate

Retain one common `products` record for fields that are genuinely universal:

- product UUID and lifecycle/status;
- store ownership and authorized leaf category;
- registered product-family/type key;
- universal product SKU;
- display identity: name, slug, description, highlights;
- common audit fields;
- simple base price only where the family contract explicitly supports it.

`base_price` must not silently become the pricing model for every future family. Retail compatibility remains the first constraint; service pricing may require a family pricing contract such as fixed price, hourly price, package price, or another explicit model.

### Type-specific extensions

Keep family-specific fields out of a nullable mega-table. Use one-to-one or family-owned child structures keyed by `product_uuid`:

```text
products
  ├── retail structures
  │     ├── variants
  │     ├── variant_attributes
  │     ├── images
  │     └── inventory/reservation behavior
  └── service_product_details
        └── service-specific fields
```

The existing retail tables remain the compatibility authority initially. A future service extension must be designed from its actual business contract; example fields such as duration, delivery mode, provider identity, appointment requirements, or service area are not to be added until the service product decision defines them.

### Category/profile authority

The category/profile boundary remains:

```text
store_categories
    → authorized leaf category
    → category authoring profile
    → registered product-family definition
    → enabled capabilities and field schema
```

For the first extension slice, preserve the one-deterministic-profile-per-authorized-leaf-category rule. Do not repurpose `Category::type`. The current JSONB profile may remain a compatibility read model during migration, but the implementation must define whether profile versioning and administrator-managed field configuration require normalized profile tables before any new family is activated.

Recommended authority split:

- Code owns registered product-family definitions, handlers, validators, persistence contracts, and commerce behavior.
- Database-owned category configuration selects a registered family and its allowed capabilities/profile version.
- Taxonomy tables own category specifications, attributes, and attribute values.
- Product-family extension tables own persisted product data.
- Vendor UI renders backend metadata but never becomes an authorization or sellability authority.

### Immutable authoring contract for products

The resolved authoring profile is part of the product's authoring history, not only a current category setting. Profile revisions must be immutable and versioned:

- each category has one active profile version for new authoring;
- a product stores a foreign-key reference to the immutable profile version used to author it;
- product edits continue to validate against that captured profile unless an explicit migration is requested;
- changing a category's active profile never silently reinterprets existing product data;
- changing a product's category requires compatibility validation or an explicit migration workflow;
- old profile versions are deprecated, not overwritten or deleted while products reference them;
- the authoring API returns the family key, profile identifier/version, capabilities, and field schema;
- existing products are backfilled to the initial retail profile version only after validation reports no incompatibility.

The preferred normalized shape is a versioned `category_authoring_profiles` record containing the category, family key, version, immutable schema, and lifecycle status; the category points to its active profile, and `products.authoring_profile_uuid` points to the profile captured at authoring time. The current JSONB category profile may be retained as a compatibility projection while this boundary is introduced. Do not duplicate the entire schema on every product unless an audit requirement proves that necessary.

## Target code architecture

### Common orchestration

Introduce a type-agnostic application boundary that performs the common sequence:

1. authorize the vendor/store and selected leaf category;
2. resolve the category authoring profile;
3. resolve a registered product-family definition/handler;
4. validate common product fields;
5. validate family-specific fields and capabilities;
6. persist the common product aggregate and family extension in one transaction;
7. return the canonical product projection.

The controller should coordinate the application use case and transport errors only. It must not know which family owns variants, inventory, service details, or fulfillment semantics.

### Family registry and contracts

Replace the static `ProductStrategyResolver` switch with an injected registry/resolver that resolves registered handlers by a closed product-family key. The registry must fail closed when a profile refers to a key with no registered implementation.

Avoid a new god-interface. Keep responsibilities separable, for example:

- family definition: type key, display metadata, capabilities, and authoring schema;
- authoring validator: family-specific validation and capability rules;
- persistence handler: create/update family-owned records;
- catalog projector: family-specific read serialization where common projection is insufficient;
- commerce contract: price, availability, cart, order, cancellation/refund, and fulfillment semantics;
- import contract: only when the family has a complete import format and processor.

The exact interface names may follow existing module conventions, but the ownership split is mandatory. A new family should not need to edit retail operations or add retail conditionals to common services.

### Retail adapter migration

Treat the existing retail behavior as the first registered family implementation:

- preserve `RetailProductStrategy` behavior and its existing tests;
- keep `RetailVariantOpsInterface` retail-owned;
- move only demonstrated common behavior into shared services;
- keep product SKU allocation universal;
- keep variant SKU, inventory, image, import, and customer-option rules inside the retail family contract;
- remove direct controller dependence on a static retail-aware switch only after registry tests prove equivalent behavior.

## Phased implementation plan

### Phase P0 — Approval and contract freeze

Deliverables:

- approve the common-product versus family-extension boundary;
- approve one profile per authorized leaf category for the first version;
- approve universal product SKU semantics;
- approve variant SKU as capability-dependent rather than universal;
- confirm that no new family is activated during retail browser verification;
- lock the immutable authoring-contract rule: products retain the profile version used to author them, and profile changes require explicit versioning/migration;
- record the initial service-family non-goals: no booking, fulfillment, payout, or KYC changes in this product-family slice.

Exit gate:

- no unresolved decision that would force a database migration rewrite during the registry slice;
- retail compatibility acceptance criteria are listed and testable.

### Phase P1 — Family registry seam, no new family

Backend only.

Tasks:

- define the family definition/handler contracts;
- implement an injected registry or tagged handler collection;
- register retail through the new boundary;
- preserve fail-closed unsupported-family behavior;
- add a test-only fake family registration to prove extension without editing a central `match` statement;
- keep public enum/profile values limited to actually supported runtime families or explicitly reject declared-but-unregistered values.

Exit gate:

- retail create/update tests pass unchanged;
- unsupported `virtual` and `wholesale` remain rejected;
- registry tests prove duplicate keys and missing handlers fail deterministically;
- controller no longer owns family-specific branching.

### Phase P2 — Common aggregate and family extension schema

Backend database and model boundary.

Tasks:

- document the universal product columns and mark family-specific columns;
- decide whether the current `categories.authoring_profile` JSONB is sufficient or migrate to versioned normalized profile/configuration tables;
- if normalized profiles are approved, create an additive migration with one profile assignment per leaf category and preserve a compatibility projection during rollout;
- add immutable profile-version references for products, backfill existing products to the initial retail profile version, and prevent silent reinterpretation after category/profile changes;
- define family extension ownership and foreign-key/cardinality constraints;
- keep existing retail variants, variant attributes, imageables, SKU uniqueness, and inventory reservations compatible;
- add a service extension table only after service fields are approved; do not create speculative columns.

Exit gate:

- migration is additive or has a verified backfill/rollback path;
- every existing product resolves to a valid retail family/profile;
- orphan extension rows, duplicate profile assignments, and unsupported type keys are detected;
- no retail query or serialization contract changes unintentionally.

### Phase P3 — Common/family validation and persistence pipeline

Backend application layer.

Tasks:

- separate common product validation from family validation;
- make capability checks drive required/optional fields;
- make variant, customer-option, inventory, image, specification, import, and pricing validation family-owned;
- preserve global product SKU allocation and uniqueness;
- make variant SKU rules family/profile-dependent;
- move family-specific read/write orchestration behind handlers;
- preserve policy and `store_categories` authorization checks at the common boundary.

Exit gate:

- retail create/update/import regression suite passes;
- forged client type/profile values cannot select a handler;
- capability-disabled fields fail consistently;
- database and policy authorization remain backend-owned.

### Phase P4 — Backend authoring schema contract

Backend API and contract fixtures.

Tasks:

- define a serializable authoring schema containing common fields, family fields, field types, requiredness, capability state, validation hints, and unavailable reasons;
- derive taxonomy-dependent fields from the authorized category/profile context;
- version the schema so vendor clients can reject unknown schema versions safely;
- define stable field keys and avoid arbitrary executable component names from the API;
- publish shared retail fixtures and contract tests.

Exit gate:

- product create/edit bootstrap and capability profile resolve through the same backend profile;
- no client-side category/type authority remains;
- unavailable fields are not rendered or accepted accidentally;
- envelope and serialization parity tests pass.

### Phase P5 — Vendor dynamic authoring renderer

Vendor repository, after P4 is stable.

Tasks:

- keep common product fields in a stable common form;
- map known family field types/capabilities to approved UI components through a local typed renderer registry;
- render variants, inventory, options, specifications, images, and imports only when enabled;
- preserve product SKU visibility and distinction from variant SKU;
- preserve server-first Next.js boundaries and serializable props;
- show backend-provided unavailable reasons without inventing local authorization.

Exit gate:

- retail create/edit is behaviorally equivalent;
- no unauthorized category can be selected;
- unknown family/schema fails with a recoverable UI error;
- browser personas cover no-store, incomplete-store, ready-store, and multi-category vendors.

### Phase P6 — Define and implement one non-retail vertical slice

This is the first phase allowed to select a real future family. Service/consultancy is an example, not an automatic decision.

Before coding, define:

- sellable unit and SKU meaning;
- fixed or variable pricing;
- availability model;
- whether inventory exists;
- customer input/options;
- fulfillment/delivery mode;
- booking or scheduling requirements;
- cancellation, refund, and dispute rules;
- vendor ownership and staff/provider assignment;
- consumer display and purchase confirmation semantics.

Then implement only the approved family extension, handler, authoring schema, vendor renderer, and backend tests. Keep the profile inactive until every required contract is complete.

Exit gate:

- the family is authorable only through an authorized category/profile;
- unsupported capabilities are rejected;
- the family can be read, purchased, and fulfilled according to explicit semantics;
- no retail paths contain a family-specific conditional.

### Phase P7 — Consumer, cart, order, and fulfillment contract gate

Cross-repository contract work.

Tasks:

- audit backend product projections, consumer BFF schemas, vendor schemas, and mobile schemas;
- decide whether the common cart/order model can represent the family without variant inventory assumptions;
- add family-specific order snapshots only where required;
- define fulfillment and status transitions before enabling consumer purchase;
- add shared fixtures and direct backend-to-client contract tests.

Exit gate:

- product detail, cart, order placement, order history, cancellation/refund, and fulfillment behavior are explicitly verified for the family;
- retail consumer/mobile behavior remains unchanged;
- no client widens a union merely because an enum value exists.

### Phase P8 — Import and operational activation

Only after P6/P7.

Tasks:

- keep retail import contract unchanged;
- add a separate family import contract only if the family has stable field, image, idempotency, grouping, and error semantics;
- validate existing products against profiles and extension rows;
- activate one profile/category family at a time through administrator-controlled configuration;
- monitor unsupported/missing profile failures and report them before activation.

Exit gate:

- idempotency, grouped rows, media, SKU uniqueness, and error reporting are verified;
- every activated category has a valid registered family;
- rollback/deactivation leaves retail behavior intact.

## Verification strategy

### Backend

- Pest unit tests for registry resolution, duplicate registration, missing handler, profile mismatch, and unsupported family.
- Feature tests for authorized category resolution, forged client type rejection, capability-disabled fields, retail create/update compatibility, SKU uniqueness, and extension persistence.
- Database migration/backfill tests for profile and family-extension constraints.
- Larastan/PHPStan, Pint, architecture checks, and focused module regression suites.
- Octane reload and live runtime checks for payload changes.

### Vendor

- TypeScript/Zod schema parity for authoring metadata.
- Renderer tests for common fields, capability gating, unknown family/schema handling, and stable keys.
- Browser happy paths: retail create/edit, authorized category, image upload, variants, import, and ready-vendor dashboard.
- Browser unhappy paths: unauthorized category, unsupported family, disabled capability fields, duplicate SKU, no-store, incomplete store, missing profile, and failed image delivery.

### Consumer/mobile

- Product detail and category projection compatibility.
- Cart add/increment availability behavior.
- Order placement, snapshots, history, cancellation/refund, and fulfillment semantics for every activated family.
- Shared fixtures for the canonical retail family and each future activated family.

## Cross-repository ownership

- Backend owns product-family domain rules, profile resolution, validation, persistence, sellability, pricing authority, inventory, order semantics, and fulfillment authority.
- Vendor owns form rendering and interaction orchestration from backend metadata.
- Consumer and mobile own presentation and client transport schemas, not product-family business rules.
- Docker/infra only runs the backend and does not embed product-family logic.
- Brain owns this roadmap, durable invariants, reports, and verification evidence.

## Risks and prevention

- Enum-only support: never expose a type as supported until a registered handler and cross-stack contract exist.
- Static resolver drift: registry tests must prove new family registration without editing retail conditionals.
- Nullable mega-table: keep family data in extension structures with explicit foreign keys.
- JSON profile sprawl: decide versioning/normalization before administrator-managed dynamic fields expand.
- Retail regression: migrate retail behind the new seam first and require existing focused tests to remain green.
- Consumer semantic mismatch: block activation until pricing, availability, fulfillment, cancellation, and order snapshots are defined.
- Hidden client authority: every profile, category, and capability decision must be re-resolved by the backend.

## Documentation impact

Every implementation phase must update:

- this report with implementation and verification evidence;
- `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md` with status and next phase;
- `MEMORY/ACTIVE_CONTEXT.md` with the current continuation point;
- `MEMORY/change-log.md` for durable architecture decisions;
- `MAP/behavior-map.md` when verified behavior or preservation semantics change;
- backend/vendor/consumer runbooks and contract fixtures when their boundaries change.

## Corrective phase — ProductManagement module colocation

The P0 authoring-profile migration and the P1/P2 authoring tests were initially placed in backend-level directories. This violated the existing module-first backend convention: `ProductManagementServiceProvider` loads module migrations, and ProductManagement already owns colocated Feature/Unit test suites.

The corrective branch `product-authoring-pluggable-families/p2-module-colocation-correction` was created from `product-authoring-pluggable-families/main`. Commit `2c94af5` relocates, without content changes:

- `database/migrations/2026_08_18_101058_add_authoring_profile_to_categories_table.php` to `Modules/ProductManagement/database/migrations/`;
- `tests/Unit/CategoryAuthoringProfileTest.php` to `Modules/ProductManagement/tests/Unit/`;
- `tests/Unit/ProductStrategyRegistryTest.php` to `Modules/ProductManagement/tests/Unit/`;
- `tests/Unit/VersionedCategoryAuthoringProfileTest.php` to `Modules/ProductManagement/tests/Unit/`.

Verification passed after relocation: 17 focused tests and 47 assertions, module migration discovery with the migration reported `Ran`, PHPStan with no errors, explicit-file Pint, and `git diff --check`. The correction branch is pushed and awaits the separately approved phase-merge gate; `product-authoring-pluggable-families/main` and `release-next` remain unchanged.

Prevention: module-owned migrations, tests, fixtures, and application code must be checked against the owning module's provider and existing directory conventions before a phase is committed. The actionable mistake entry is `MEMORY/DO_NOT_REPEAT.md` M-17; the canonical architecture invariant remains in `KNOWLEDGE/INVARIANTS.md`.

## Recommended next mode

`APPLY` should continue with Phase P3 after explicit approval of the P2 verification gate. P1 and P2 are complete; P3 must preserve the retail-only constraint and must not activate a new product family.

## Branch and merge execution policy

The implementation is coordinated independently in the backend and vendor repositories, using the same descriptive branch names in each repository:

```text
cosmetic
  → release-next
  → product-authoring-pluggable-families/main
  → product-authoring-pluggable-families/p{N}-<phase-name>
  → product-authoring-pluggable-families/main
  → validation on the story branch
  → release-next
```

Git requires the story branch to use a `/main` leaf because a branch cannot be both a ref and the parent path of child refs. The main story branch is `product-authoring-pluggable-families/main`. Phase branches are:

- `product-authoring-pluggable-families/p1-family-registry`
- `product-authoring-pluggable-families/p2-common-aggregate`
- `product-authoring-pluggable-families/p3-validation-persistence`
- `product-authoring-pluggable-families/p4-authoring-schema-contract`
- `product-authoring-pluggable-families/p5-vendor-dynamic-renderer`
- `product-authoring-pluggable-families/p6-non-retail-vertical-slice`
- `product-authoring-pluggable-families/p7-commerce-contract-gate`
- `product-authoring-pluggable-families/p8-import-operational-activation`

P0 is already documented and does not require a code branch unless its contract changes. Each phase branch is created from the current story branch, and its commits are merged back only after that phase's verification gate. Validation then runs on the story branch. A failed validation creates a related corrective phase branch, for example `product-authoring-pluggable-families/p3-fix-capability-validation`, and merges it back only after verification. After an approved phase merge, push the updated story branch. No phase merge or story-to-`release-next` merge is automatic; each merge requires explicit user approval after presenting touched files, verification outcomes, and residual risk.
