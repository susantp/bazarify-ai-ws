# Task: Backend Core Logic Boundary Rule

## Decision
- core marketplace logic is backend-owned by default
- consumer, vendor, and mobile are orchestration and presentation layers
- if a task reveals pricing, totals, fees, inventory math, authorization semantics, attribution math, or similar domain logic outside backend authority, the preferred correction is to move it back to backend and re-project it through canonical contracts

## Why
- it prevents rule drift across repos
- it keeps one authority for operationally sensitive decisions
- it reduces repeated fixes where app/vendor code grows partial business logic independently

## Consequence
- existing frontend or BFF logic that recomputes core business values should be treated as architectural drift unless it is purely presentational and derived from canonical backend projections
- future work should default to:
  - backend projection of canonical values
  - thin schema mirrors in consumer/vendor/mobile
  - UI rendering of backend-owned semantics
