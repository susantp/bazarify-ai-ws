# Task Report

## Title
Consumer role remediation roadmap chunk 3 legacy backfill tool

## Phase
Analysis

## Problem Statement
The forward registration path now assigns `consumer`, but the live dataset still contains a large roleless legacy population. A historical remediation step is needed, but it must avoid incorrectly labeling ambiguous actors.

## Confirmed Facts
- Live counts show:
  - `50` roleless users without stores
  - `1` roleless user with a store
- Roleless users with stores are ambiguous and should not be auto-backfilled as `consumer`.
- Existing vendor and super-admin actors already carry explicit roles and can be excluded safely by targeting only roleless users.

## Recommended Direction
- add an explicit command for consumer-role backfill
- eligible set:
  - users with no roles
  - and no store
- skipped set:
  - users with no roles but with a store
- include dry-run support so the remediation can be previewed before mutation
