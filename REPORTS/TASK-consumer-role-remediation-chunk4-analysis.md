# Task Report

## Title
Consumer role remediation roadmap chunk 4 verification and admin surface recheck

## Phase
Analysis

## Problem Statement
The forward registration path is fixed and the legacy backfill tool exists, but the remediation is not complete until the command is exercised safely and the platform-admin `users` surface is rechecked against the corrected data.

## Confirmed Facts
- `auth:backfill-consumer-role` exists with `--dry-run` support.
- The current live dataset still contains a large roleless population from earlier audits.
- The admin `users` surface is now structurally correct and routed under `/users`, so the remaining question is data correctness after remediation.

## Recommended Direction
- run the command in dry-run first
- inspect the expected eligible/skipped counts
- run the real backfill if dry-run matches the intended policy
- recheck role counts and the admin `users` surface after mutation
