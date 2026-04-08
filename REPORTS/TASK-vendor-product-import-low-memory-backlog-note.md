# Task: Vendor Product Import Low-Memory Backlog

## Deferred
- reduce low-memory risk in the vendor product bulk-import pipeline on constrained servers

## Current State
- the vendor `/products/import` page bootstrap is already reasonably bounded:
  - guide payload is finite and static-ish
  - admin target-store options are limited and searchable
  - the route is not preloading a large option universe like the earlier store-onboarding design did
- the stronger memory-risk surfaces are in the backend import pipeline rather than the initial vendor page render

## Primary Risk Candidates
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportPreflightValidator.php`
  - `parseCsv()` builds a full in-memory row array for the uploaded CSV
  - `validate()` then constructs another full row-result structure containing raw payload, normalized payload, errors, and suggestions
  - cross-row validation, SKU maps, category contexts, and ZIP filename indexing add more in-memory state on top
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Import/ProductImportProcessor.php`
  - `process()` loads all ready import rows with `->get()` before grouping by `import_key`
  - large imports therefore keep the full validated row set in memory during processing
  - `prepareArchiveIndex()` extracts the full ZIP archive and indexes extracted files before import materialization

## Desired Direction
- keep the current user-facing upload / validate / process workflow
- redesign backend-heavy stages to be more memory-efficient:
  - stream or chunk CSV validation work instead of retaining the whole import row universe in memory
  - avoid loading all ready rows for processing in one collection when chunked/group-safe iteration can preserve behavior
  - treat ZIP extraction/indexing carefully on constrained hosts, especially when image archives are large
- preserve backend ownership of import contract validation and product creation; this is an efficiency/operability slice, not a frontend responsibility shift

## Not In Scope Of The Current Slice
- no import-pipeline code changes were shipped here
- no backend validator or processor refactor was performed yet
- no upload-limit or queue-topology changes were made in this note
- this is a persisted backlog item so the low-memory risk is not lost after the store-onboarding discussion
