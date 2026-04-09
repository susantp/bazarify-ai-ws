# Spring Boot Phase 0 Follow-up Backlog

## Status
Deferred by user request. Do not start implementation from this note automatically; use it only as the next queued migration step when the user reopens Spring work.

## Next Queued Step
- Create the implementation plan for the first Spring-owned `ProductManagement` read slice.

## Scope To Resume
- create the Spring module skeleton for vendor/admin `ProductManagement` read endpoints
- decide issuer ownership for the internal JWT trust contract
- map each first-slice endpoint to current Laravel query, policy, and envelope behavior
- define rollback routing so Laravel remains the fallback owner during rollout

## Locked Inputs
- authoritative migration direction:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/distilled/spring-boot-admin-vendor-migration.md`
- phase 0 design reports:
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-analysis.md`
  - `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-spring-boot-phase0-identity-and-first-slice-plan.md`

## Deferred By
- user instruction on 2026-04-09 to keep this as backlog only for now
