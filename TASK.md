# Active Task

## Title
Paused Spring backend ProductManagement follow-up backlog

## Status
Paused / Backlog

## Scope
- pause the active Spring backend implementation thread without losing next-step context
- capture the remaining ProductManagement follow-up work for `/Users/apache/techbizz/bazarify-backend`
- keep the backlog focused on the next implementation slices rather than reopening migration strategy discussion

## Reports
- none

## Backlog
- initialize git in `/Users/apache/techbizz/bazarify-backend` before expecting task-slice commits there
- replace application ports that expose JPA entities directly with cleaner domain-facing contracts
- add local Postgres-backed runtime config so non-test app boot matches the intended environment more closely
- start the first ProductManagement read use case/query slice on top of the new data foundation
- decide whether bootstrap seeding should remain property-gated or move to a dedicated manual command
