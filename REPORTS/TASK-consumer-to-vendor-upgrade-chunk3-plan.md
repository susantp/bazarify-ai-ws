# Task Plan

## Title
Consumer to vendor additive upgrade roadmap chunk 3 backend flow

## Planned Changes
- remove hard duplicate-phone validation from vendor signup and verify requests
- move duplicate handling into controller logic where role eligibility can be evaluated
- allow:
  - existing `consumer` -> add `vendor`
  - no existing phone owner -> create new `vendor`
- reject:
  - existing `vendor`
  - existing non-consumer identities for now
- return success copy that distinguishes upgrade from new-user creation
- add focused backend tests for all three paths
