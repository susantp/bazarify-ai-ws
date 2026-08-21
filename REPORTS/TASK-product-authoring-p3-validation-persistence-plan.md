# Product authoring P3 — validation and persistence pipeline plan

## Problem statement

The product-family registry and versioned category profiles are in place, but the product authoring request boundary still owns capability validation directly and the persistence strategy contract does not yet expose a family-owned validation boundary. This keeps the retail implementation working while leaving future family validation coupled to generic product request code.

## Confirmed facts

- Backend story branch `product-authoring-pluggable-families/main` is clean at `e64189c`.
- `ProductStrategyRegistry` is the existing product-family lookup authority and only retail is registered.
- `CategoryAuthoringProfileResolver` already rejects inactive profiles and unsupported product types.
- `ProductAuthoringRequestResolver` currently performs both common profile/type checks and capability-specific field inspection.
- `RetailProductStrategy` owns retail persistence and can delegate family-specific validation without changing retail persistence behavior.
- `CreateProductRequest` and `UpdateProductRequest` still enforce the existing retail HTTP shape; this slice must not activate or imply a non-retail request contract.

## Assumptions

- P3 can be delivered incrementally by establishing the family validation seam before introducing a non-retail family.
- Existing FormRequest transport validation remains at the HTTP boundary until P4 defines a versioned authoring schema.
- Product SKU allocation, policy authorization, and `store_categories` authority remain outside family-specific validation.

## Root cause analysis

Capability checks were added to the generic authoring resolver as the first retail-compatible implementation. Without a family-owned validation contract, adding another family would require modifying the generic resolver and risks allowing family-specific rules to leak into common product handling.

## Affected modules

- `Modules/ProductManagement/app/Contracts/Services/PersistenceStrategies/`
- `Modules/ProductManagement/app/Resolvers/`
- `Modules/ProductManagement/app/Services/`
- `Modules/ProductManagement/app/Services/PersistenceStrategies/`
- `Modules/ProductManagement/tests/Unit/`
- `Modules/ProductManagement/tests/Feature/Http/Controllers/Product/`

## Solution strategy

1. Add a family-owned authoring validation method to the existing persistence-strategy contract.
2. Add a retail validation collaborator under the ProductManagement module, moving capability checks out of the generic resolver while preserving error keys and messages.
3. Have `ProductAuthoringRequestResolver` resolve the server-owned profile, verify client type, then invoke the registered family strategy for capability validation.
4. Keep persistence, SKU allocation, authorization, category authority, and unsupported-family rejection unchanged.
5. Add unit and focused feature coverage for retail validation routing, disabled capabilities, duplicate strategy registration, and unsupported product types.

## Side effects

- No database schema change.
- No new product family becomes registered or authorable.
- Retail validation responses should remain field-keyed and message-compatible.
- Imports continue using the existing retail strategy and request validation path.

## Verification steps

- ProductManagement focused validation, registry, authoring, create/update, and import tests.
- PHPStan/Larastan on changed PHP files.
- Containerized Pint on changed files.
- `git diff --check`.
- Confirm only ProductManagement module files are touched and no policy/readiness behavior changes.

## Exit gate

The phase is ready for the Verification Gate when the focused suite and quality checks pass, the diff demonstrates no new-family activation, and residual risks are explicitly reported. The phase branch must not be merged into the story branch without the user's explicit approval.

## Implementation completed on phase branch

- Added `ProductAuthoringValidator` as a family-owned validation contract under `Modules/ProductManagement`.
- Added `RetailProductAuthoringValidator` and moved capability-disabled input checks out of the generic `ProductAuthoringRequestResolver` without changing field keys or messages.
- Extended the existing `ProductPersistenceStrategy` seam with `validateAuthoring`; the registry remains the only family strategy lookup authority.
- Wired the retail validator through `ProductManagementServiceProvider` and the existing retail strategy.
- No new product type was registered; `wholesale` and `virtual` remain rejected.
- No database, policy, readiness, import, consumer, vendor, or infrastructure code changed.

## Verification evidence

- Focused profile/registry/authoring/create validation tests: 19 passed, 48 assertions.
- Broader ProductManagement product, import, strategy, validator, profile, and authorization regression suite: 83 passed, 343 assertions.
- Full PHPStan/Larastan: passed with no errors.
- Containerized Pint: explicit-file run passed and fixed import/formatting issues. The repository-mounted container cannot use Pint's `--dirty` mode because its Git metadata is not available inside the container.
- `git diff --check`: passed.
- Changed-file review confirms only ProductManagement validation/strategy wiring and related unit-constructor updates; no `ProductPolicy` or `VendorOnboardingReadiness` behavior changed.
- Residue audit passed: every new contract/class has an external consumer, no session-authored TODO/FIXME or placeholder was added, and the single report honestly contains the plan, implementation, verification, and cleanup record.

## Residual risk

HTTP FormRequest transport rules remain retail-shaped until Phase P4 defines the versioned backend authoring schema. This P3 slice establishes the family-owned semantic/capability validation boundary and preserves retail compatibility; it does not activate a non-retail family.

## Closeout state

- Backend commit: `5659f3b` (`feat(product): route authoring validation through family strategies`).
- Backend phase push: completed normally to `product-authoring-pluggable-families/p3-validation-persistence`.
- Story merge: completed normally at `236e891` on `product-authoring-pluggable-families/main` and pushed; `release-next` was not changed.
- Story-branch verification: 83 ProductManagement tests / 343 assertions, PHPStan/Larastan, explicit-file Pint, and `git diff --check` passed. No ProductPolicy or VendorOnboardingReadiness behavior changed.
