# Product-authoring P8.2 — family import contract verification

## Verification result

P8.2 passes its verification gate on backend phase branch
`product-authoring-pluggable-families/p8-family-import-contract`. The branch is
based on P8.1 commit `5ac89b8`, committed as `e1bad7f`, and pushed to its
matching origin ref.

## Automated checks

- Focused contract tests: **5 passed, 25 assertions**.
- Complete ProductManagement suite: **142 passed, 589 assertions**.
- PHPStan: **no errors**.
- Explicit containerized Pint on touched files: **passed**.
- Architecture tests: **4 passed, 175 assertions**.
- `git diff --check`: **passed**.
- FrankenPHP/Octane workers were reloaded before regression verification.

## Behavioral coverage

- Retail contract version and headers remain exactly aligned with
  `ProductImportCsvDefinition::HEADERS`.
- Retail field scopes describe group, product, and variant boundaries.
- Grouping rules preserve contiguous `import_key` rows and identical product
  fields.
- Media rules preserve case-insensitive ZIP basename uniqueness and required
  references.
- SKU rules preserve global case-insensitive product/variant uniqueness and
  CSV variant uniqueness.
- Idempotency rules preserve optional UUID keys, 24-hour successful replay, and
  persisted processing replay.
- Wholesale adds a required positive-integer MOQ shared by grouped rows and a
  stable MOQ error code, without enabling wholesale import.
- Duplicate and incomplete family registrations fail closed.

## In-app browser evidence

- Browser surface: Codex **in-app browser**, using the local vendor portal with
  the seeded ready-vendor persona.
- The `/products/imports` and `/products/imports/new` routes loaded successfully
  and showed the existing retail grouping, image ZIP, SKU-first, and field
  guidance.
- The tab reported no browser console warnings or errors.
- The canonical `vendor.larashops.local:3001` listener was unavailable in this
  environment, so the same local app was checked at `127.0.0.1:3013`; this is
  an environment limitation, not a P8.2 product failure. No upload was run
  because P8.2 adds no browser behavior and upload processing mutates local
  import data.

## Residue audit

- New contract symbols have external consumers through the service-provider
  registration and focused tests.
- No session-authored TODO/FIXME, placeholder, stub, or compatibility alias was
  introduced.
- Implementation and verification reports are paired under the same task slug.

## Residual risk and next step

The contract registry is descriptive in P8.2. P8.3 must wire profile-aware
preflight and processing for one family, including grouped MOQ validation and
transactional family persistence, before any wholesale import capability is
enabled. P8.4 remains responsible for guarded activation and rollback.

