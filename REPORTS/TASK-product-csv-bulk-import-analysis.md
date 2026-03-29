# Product CSV Bulk Import Analysis

## User Goal
- vendor and super-admin can bulk upload products by CSV
- vendor UI should provide:
  - sample document download
  - preflight validation before import starts
  - full informative errors/suggestions
  - progress feedback during import
- image handling must be solved deliberately, not improvised

## Current Backend Readiness

### What already exists
- product creation/update authority already lives in backend:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/PersistenceStrategies/RetailProductStrategy.php`
- category/store authorization is already backend-owned through product policy and store-category guards
- product validation already exists for single create/update through:
  - `CreateProductRequest`
  - `UpdateProductRequest`
- backend already has `league/csv` available in composer

### What does not exist yet
- no current product CSV import endpoint, parser, staging table, or import session model
- no current backend progress/job-status pattern for long-running imports
- queue default is still `sync`, and the codebase is not using queued jobs or batches yet
- current image pipeline expects real uploaded files, not CSV-driven references

## Readiness Conclusion
- backend is not ready to implement this safely as a single synchronous controller action
- battle-tested import needs a staged backend-owned flow:
  1. upload import package
  2. parse and preflight validate all rows
  3. present row-level errors/suggestions
  4. start import job
  5. poll backend progress/status

## Industry-Standard Implementation Shape

### Import model
- create explicit `product_imports` and `product_import_rows`-style persistence
- treat bulk import as a backend domain, not a vendor form hack
- statuses should be explicit:
  - `uploaded`
  - `validating`
  - `validation_failed`
  - `ready`
  - `processing`
  - `completed`
  - `completed_with_errors`
  - `failed`

### Validation model
- preflight validates every row before any product is created
- row feedback should include:
  - row number
  - field path
  - human message
  - suggested fix where knowable
- validation should reuse current backend product-authoring rules where practical, not invent parallel vendor-side logic

### Image strategy
- CSV alone should not own binary image upload
- the safest first-class strategy is:
  - CSV + ZIP package
  - CSV references product/variant image filenames
  - ZIP contains those files
- this avoids:
  - external URL fetch SSRF risk
  - flaky third-party downloads
  - browser-multipart chaos for many files
- external image URLs can be a future extension, not the base contract

### Progress model
- progress must be backend-owned and pollable
- UI should not infer progress from request timing
- import should become a real background job model
- even if local/dev still runs with sync queue, the import contract should be async-ready from day one

### Vendor/store gating
- import entry must use the same store requirement gate as `/products` and `/products/create`
- a vendor without store or without authoring-ready store must be redirected or shown remediation feedback before upload starts

## Key Risks
- trying to reuse current single-product multipart controller directly for many rows will produce poor diagnostics and weak rollback semantics
- trying to include images inside plain CSV is not durable
- trying to implement progress without backend import persistence will produce fake or brittle progress UX
- letting vendor/client validate authoring rules locally would violate current backend-core-logic policy

## Recommendation
- implement this in chunks, starting with backend import foundation
- do not start with vendor UI alone
- image support should launch as package-based filename mapping, not remote URL scraping
- import must not create categories or make a store ready; it only works against pre-existing authorized store/category foundations

## Addendum: Video-Informed Direction
- user requested alignment with the ideas in:
  - [Import One Million Rows To The Database (Laravel/PHP)](https://www.youtube.com/watch?v=CAi4WEKOT4A)
- supporting source reviewed:
  - [repo summary for the video](https://awesome.ecosyste.ms/projects/github.com%2Fchristophrumpel%2Flaravel-import-million-rows)
  - [Laravel Daily queued-import article](https://laraveldaily.com/post/laravel-import-very-large-csv-jobs-queues)

### Useful ideas from that material
- stream the CSV instead of loading everything into memory
- use header-based mapping instead of trusting fixed column positions
- split processing into queued/background chunks to avoid request timeout
- avoid row-by-row heavy runtime work when a simpler batched write is safe

### Why Bazarify cannot copy the raw benchmark approach directly
- the benchmark material is explicitly about speed, not:
  - validation completeness
  - category/store authorization
  - images
  - multi-table product/variant writes
  - user-facing row error feedback
- Bazarify product import must reuse backend business authority, not bypass it for speed

### Best fit for Bazarify
- keep the staged import-session architecture
- parse the CSV as a stream with header-based normalization
- persist staged rows and validation outcomes first
- then process rows in chunked jobs, but each chunk must still use canonical backend product-authoring logic
- do not choose raw `upsert()` as the primary import strategy for the first release because:
  - images need richer orchestration
  - product creation currently flows through category/store guards, SKU allocation, and variant/image strategy
  - those domain rules matter more than raw benchmark speed
