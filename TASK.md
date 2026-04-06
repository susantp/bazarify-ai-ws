# Active Task

## Title
Fix queue-worker healthcheck in production compose

## Status
Completed

## Scope
- remove the inherited HTTP healthcheck from the production `queue-worker` service
- keep the dedicated Redis-backed worker running without false unhealthy status
- redeploy the worker on the remote VM and verify the runtime status reflects the real process behavior

## Reports
- `REPORTS/TASK-queue-worker-healthcheck-fix-implementation.md`
- `REPORTS/TASK-queue-worker-healthcheck-fix-verification.md`
