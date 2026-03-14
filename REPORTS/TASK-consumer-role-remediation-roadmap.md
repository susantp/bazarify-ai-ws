# Task Plan

## Title
Consumer role remediation roadmap

## Objective
Restore explicit `consumer` role semantics so platform-admin user filtering, future authorization, and actor-scoped admin surfaces operate on canonical role data instead of heuristics or roleless legacy state.

## Chunk 1: Audit And Direction
Status: Completed

Scope:
- confirm live role distribution
- identify forward assignment gaps
- separate assignment bug from legacy data debt

Completion Notes:
- credential registration currently does not assign `consumer`
- legacy dataset is predominantly roleless
- role seeding already exists; remediation should target assignment paths and historical records

## Chunk 2: Forward Assignment Fix
Status: Completed

Scope:
- assign `consumer` during canonical consumer registration flow
- keep vendor and super-admin assignment behavior unchanged

Deliverables:
- backend registration-path fix
- focused backend tests for consumer registration role assignment

Completion Notes:
- credential registration now assigns the canonical `consumer` role
- focused backend registration coverage now protects the forward path
- legacy roleless users remain deferred to the backfill chunk

## Chunk 3: Legacy Backfill Tool
Status: Completed

Scope:
- create a safe backfill path for roleless legacy end users
- avoid overwriting existing non-consumer actor roles

Deliverables:
- explicit command or governed backfill mechanism
- dry-run or preview capability if practical

Completion Notes:
- backend now exposes `auth:backfill-consumer-role`
- command targets only roleless users without stores
- roleless users with stores are skipped rather than auto-labeled
- dry-run mode allows safe preview without mutation

## Chunk 4: Verification And Admin Surface Recheck
Status: Completed

Scope:
- verify role-corrected data on the admin `users` surface
- confirm role filters return expected rows after remediation

Deliverables:
- runtime verification
- follow-up notes for any residual IA or data-quality issues

Completion Notes:
- dry-run preview matched the intended policy: `50` eligible, `1` skipped ambiguous store owner
- live backfill completed successfully
- post-backfill counts are now:
  - `50` consumer-role users
  - `0` roleless users without stores
  - `1` roleless user with store (intentionally skipped)
- backend admin `users` API now returns consumer rows for `filter[role]=consumer`

## Progress Rule
- Do not mix forward assignment and historical backfill into one unverified change.
- Keep registration-path correction and legacy remediation independently verifiable and independently commit-able.
