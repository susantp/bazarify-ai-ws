# Unified Server-Driven Data Table Chunk 4 Cleanup

## Cleanup
- kept the orders migration on the canonical `ServerDataTable` path instead of introducing another list variant
- replaced raw date text inputs with the reusable calendar-backed control at the shared filter layer
- left backend order filtering authority unchanged; vendor only composes compatible query params

## Follow-On Direction
- Chunk 5 remains users
- stronger future direction still stands:
  - backend should expose filter metadata alongside paginated rows
  - vendor should map that metadata into the shared filter renderer instead of maintaining page-local filter definitions
