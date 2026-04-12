# Implementation

- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md` with a new Eloquent query-time rule:
  - appended/accessor attributes may be serialized after hydration but must not be placed in SQL `select(...)` clauses unless backed by a real column or alias
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md` with the concrete `Variant::ATTR_AVAILABLE_TO_SELL` example.
- Updated `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md` and `/Users/apache/techbizz/bazarify-ai-ws/TASK.md` for the governed record.
