# Product-authoring P8.2 — family import contract implementation

## Problem statement

P8 requires a versioned import contract for each product family before any
non-retail import processing or operational activation is enabled. The existing
retail CSV, grouping, media, SKU, idempotency, and row-error behavior must stay
the compatibility authority while the wholesale contract remains descriptive
and disabled at the processing boundary.

## Confirmed facts

- Backend story baseline is `ca807fa`, with P8.1 readiness at `5ac89b8`.
- Retail import headers are owned by `ProductImportCsvDefinition` and the
  current processor still builds a retail product payload.
- Wholesale profile import capability remains disabled; registering a contract
  does not enable processing or category activation.
- Existing preflight validation already enforces contiguous groups, identical
  product fields, ZIP image references, global SKU uniqueness, and persisted
  idempotent processing.

## Assumptions

- P8.2 should define and register the contract without changing the upload,
  preflight, processor, or public payload behavior.
- Wholesale import will add a required positive-integer minimum order quantity
  field when its later family-aware processor is implemented.

## Root cause analysis

The backend had family strategy and profile seams, but no versioned import
contract registry describing which fields and operational rules belong to each
family. Without that contract, a later processor could widen retail behavior or
activate wholesale before its grouping, media, SKU, idempotency, and error
semantics were explicit.

## Affected modules

- `Modules/ProductManagement/app/Contracts/Services/Import/ProductImportFamilyContract.php`
  defines the family contract interface.
- `Modules/ProductManagement/app/Data/Import/ProductImportContractDefinition.php`
  stores version, headers, fields, rules, and stable error codes.
- `Modules/ProductManagement/app/Resolvers/ProductImportContractRegistry.php`
  indexes complete contracts by `ProductType` and rejects duplicates or
  incomplete definitions.
- `Modules/ProductManagement/app/Services/Import/RetailProductImportContract.php`
  snapshots the existing retail CSV and runtime rules.
- `Modules/ProductManagement/app/Services/Import/WholesaleProductImportContract.php`
  defines the future wholesale MOQ extension while reusing shared import rules.
- `Modules/ProductManagement/app/Providers/ProductManagementServiceProvider.php`
  registers the registry and both family definitions in the container.
- `Modules/ProductManagement/tests/Unit/Services/Import/ProductImportContractRegistryTest.php`
  covers retail compatibility, wholesale MOQ semantics, and fail-closed
  registration.

## Solution strategy

Add a small immutable contract DTO and family interface, register retail and
wholesale definitions through an injected registry, and validate each
definition at construction. Keep the existing processor and profile capability
gate unchanged so wholesale remains unavailable until P8.3/P8.4.

## Side effects

- No database migration, route, upload payload, client schema, or import
  processor behavior changed.
- Retail headers remain sourced from the existing canonical definition.
- Wholesale contract metadata is available for later work but does not enable
  wholesale import or activation.

## Verification steps

- Focused P8.2 contract tests passed.
- ProductManagement regression suite passed.
- PHPStan, containerized Pint, architecture tests, Octane reload, and
  `git diff --check` passed.
- In-app browser smoke loaded the seeded ready-vendor retail imports and new
  import screens; grouping, image ZIP, and SKU-first guidance rendered with no
  browser console warnings or errors.

