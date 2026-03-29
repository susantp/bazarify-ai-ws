# Product CSV Bulk Import Roadmap

## Core Decisions
- bulk import is backend-owned domain logic
- vendor UI only uploads packages, renders validation feedback, and polls progress
- import guidance/help should also be backend-owned config so vendor renders current instructions, field meanings, and examples from the canonical contract
- import package format is:
  - CSV template
  - optional ZIP of product and variant images referenced by filename in the CSV
- vendor entry must respect existing store-authoring guard
- import does not create categories or bypass store/category readiness; categories must already exist and already be authorized for the target store

## Chunk 1
- backend import foundation
- add import session model, row model, statuses, and package persistence
- add queue/progress-ready processing contract
- if queue infrastructure is insufficient, solve that foundation here first

## Chunk 2
- backend CSV template and preflight validation
- sample template download endpoint
- parser/normalizer
- row-level validation report with field paths and suggestions
- validation must explicitly reject unknown categories and store-unauthorized categories
- validation must explicitly resolve category-linked attributes and existing attribute values
- validation should preflight image-filename references against the uploaded ZIP before processing
- no product writes yet

## Chunk 3
- backend processing path
- process validated import rows into real products through existing backend authoring strategy
- progress/status counters
- partial-failure handling and final summary
- processing should run in row chunks, not one giant request and not one giant in-memory array
- keep the parser streamed/header-driven and the processor chunked/job-driven

## Chunk 4
- backend guide/config and target-store contract
- expose canonical import instructions, field guide, sample rows, and prerequisites from backend
- expose import eligibility for vendor vs admin actors
- enforce target-store readiness for admin imports instead of allowing not-ready stores
- provide a narrow admin target-store selector/search contract for the vendor app

## Chunk 5
- vendor UI entry surface
- add bulk import CTA from `/products`
- add sample CSV download through vendor auth boundary
- fetch backend-owned import guide/config payload for instructions, field explanations, and example notes
- upload package UI
- explicit store-missing/store-not-ready feedback at the entry surface instead of a silent redirect
- initial validation review and processing result surface in vendor UI
- keep the UX minimal but information-dense:
  - what prerequisites are required
  - what categories/attributes are expected
  - how image filenames should be prepared
  - what each CSV field means

## Chunk 6
- vendor progress and result UI
- progress polling
- row error review
- final summary
- rely on backend and runtime logging for operational failure investigation instead of a downloadable error report
- enforce store-readiness feedback at entry and action surfaces

## Notes
- image ZIP execution support was effectively absorbed into Chunk 3 because the processor already materializes archive entries back through the standard backend image pipeline
- Chunk 6 now adds queue-backed processing in the dev stack, idempotent queue dispatch at the import boundary, and vendor polling against import status

## Chunk 7
- regression, operational notes, and cleanup
- verification across vendor and super-admin actors
- document runtime prerequisites for queue/progress behavior

## Final State
- completed
- runtime verified for:
  - vendor ready-store import surface
  - super-admin target-store import surface
- operational note recorded:
  - seeded verification persona names have some drift from current readiness semantics, but the import feature behavior is correct

## Explicit Non-Goals For First Release
- remote image URL scraping
- spreadsheet formulas/xlsx as the primary canonical format
- frontend-owned row validation rules
- bypassing category/store authorization during import
