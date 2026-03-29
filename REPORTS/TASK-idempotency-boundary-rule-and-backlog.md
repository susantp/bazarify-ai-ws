# Idempotency Boundary Rule And Backlog

## Rule
- evaluate idempotency explicitly on retry-prone mutation surfaces
- do not over-engineer a global idempotency-key framework by default
- prefer:
  - natural resource identifiers
  - persisted state transitions
  - replaying the current persisted result for already-finalized work
- only introduce scoped idempotency tokens when the natural resource/state model is not enough

## Applied Now
- product bulk import processing is now idempotent at the import resource boundary:
  - repeated `process` calls do not create duplicate products
  - in-flight or terminal import states replay current persisted results instead of re-running writes

## Backlog
- order placement
  - protect against repeated place-order requests from mobile/web retries
- payment capture/initiation
  - future non-COD payment flows should define idempotent gateway initiation and callback handling
- refund and payout mutation flows
  - prevent duplicate financial side effects on retried requests/jobs
- fulfillment actions where external retry or operator double-submit could double-apply the same state transition
- any future webhook consumers
  - event replay handling and duplicate delivery protection

## Guidance
- if the mutation already has a durable business identifier and terminal states, use that first
- if the action is create-like but externally retry-prone and no safe natural key exists, introduce a scoped idempotency key at backend
- always keep canonical idempotency ownership at backend, even if UI adds secondary click guards
