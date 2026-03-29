# Diagnostic Logging Runbook

Date: 2026-03-30

## Purpose
- keep user-facing errors generic and safe
- make developer-facing logs precise enough to reveal the real failing contract, boundary, and likely fix

## Core Rule
- log at the boundary where the failure becomes knowable
- do not stop at `Something failed`
- logs should answer:
  - which surface failed
  - which entity or request was involved
  - which contract/path failed
  - what the unexpected value/type was
  - what the immediate next debugging step should be

## Minimum Logging Shape
- include a stable marker:
  - `[orders-list-action]`
  - `[category-browse-proxy]`
  - `[product-edit-bootstrap]`
- include structured context:
  - route/surface
  - actor or persona when relevant
  - entity uuid/slug/id when relevant
  - request params/filters when relevant
  - contract/schema name
  - precise failing field path
  - expected type/shape
  - received type/shape or compact sample

## Schema Validation Rule
- for contract failures, log:
  - schema name
  - each issue path
  - expected vs received
  - compact offending payload slice when safe
- avoid only logging the whole payload without issue paths
- avoid only throwing a generic `schema validation failed` error with no supporting diagnostic detail

## Good Development Pattern
- user-facing:
  - `Unable to fetch orders.`
- developer log:
  - `[orders-list-action] schema mismatch`
  - `schema=OrderListPayloadSchema`
  - `path=data.payload.orders.data[0].grand_total`
  - `expected=number`
  - `received=string`
  - `value=\"1499.00\"`

## Runtime Boundary Placement
- page/bootstrap
  - resolved inputs, ids/slugs, envelope error presence
- transport/action
  - upstream path, parsed/validation issues, error envelope
- local error boundary
  - digest/message/stack where available
- backend controller/service
  - only when the failure cannot be understood from the frontend boundary

## Safety Rule
- logs must not leak secrets, tokens, raw passwords, OTPs, or full sensitive payloads
- prefer compact payload slices over dumping everything
- redact where needed

## Production Direction
- local/dev:
  - `console.log` / framework logger is acceptable if structured and boundary-local
- production:
  - move to a free open-source structured logging stack
  - treat public runtime failures as operational incidents that must leave searchable evidence even when user-facing copy stays generic
  - keep this as backlog until the operational slice is started

## Backlog Note
- evaluate open-source production logging/aggregation later
- likely candidates should support:
  - structured JSON logs
  - searchable field paths
  - cheap/self-hostable operation
  - cross-repo correlation
