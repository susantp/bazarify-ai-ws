# Public Runtime Error Tracking Rule And Backlog

Date: 2026-03-30

## Rule
- when a runtime error can reach public or operator-facing surfaces, the system must emit a developer-trackable log record
- user-facing copy may stay generic, but the runtime failure must still be recoverable through logs or issue tracking
- logging must be structured enough to answer:
  - which boundary failed
  - which actor/surface/entity was involved
  - which contract/schema/path failed when known
  - what immediate evidence is available without leaking secrets

## Direction
- local/dev:
  - boundary-local `console` or framework logging is acceptable when structured and intentional
- production:
  - move toward a free open-source structured logging and aggregation stack
  - logs should be searchable and correlate failures across backend, vendor, consumer, and mobile repos

## Backlog
- evaluate an open-source production logging stack that supports:
  - structured JSON logs
  - searchable fields and markers
  - correlation ids/request ids
  - cross-service ingestion
  - self-hostable or low-cost operation
- likely targets include:
  - centralized backend/app log shipping
  - error dashboards for public runtime incidents
  - incremental incident triage workflow from logs into actionable tickets

## Guardrail
- do not over-engineer a full observability platform by default
- add the smallest durable capture mechanism that lets public runtime failures become developer-visible and progressively fixable
