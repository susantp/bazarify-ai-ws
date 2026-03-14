# Task Report

## Title
Vendor verification personas analysis

## Problem Statement
Vendor verification now has CLI and browser auth helpers, but it still lacks a standard strategy for which user/data states should exist for reliable local testing and when temporary test data is acceptable.

## Confirmed Facts
- The current dev-login user is useful for the `vendor_no_store` path.
- Real vendor behavior now needs verification across more than one state, including post-store and post-category-assignment flows.
- Ad hoc fake data in a shared development database creates drift, ambiguity, and cleanup risk.

## Conclusion
- The correct standard is:
  - keep deterministic seeded verification personas for common recurring states
  - use ephemeral scripted fixtures only for scenario-specific states
  - require explicit cleanup for ephemeral fixtures
- The brain should encode the canonical persona set so future agents do not invent random dev data for every verification task.
