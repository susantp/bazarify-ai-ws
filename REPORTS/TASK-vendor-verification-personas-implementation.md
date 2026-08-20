# Task Report

## Title
Vendor verification personas implementation

## Implementation Summary
- Added explicit verification-persona guidance to the vendor runtime runbook,
  including local hostname, container, bootstrap, seeding, browser-switching,
  and recovery procedures.
- Defined the preferred local vendor persona set:
  - `vendor_admin` (elevated administrative control only)
  - `vendor_no_store`
  - `vendor_incomplete`
  - `vendor_ready`
- Retained helper aliases for the two historical store-backed names so existing
  CLI/browser invocations remain compatible.
- Documented the rule that seeded personas are preferred for recurring flows, while ephemeral fixtures are for scenario-specific cases only.
- Documented the cleanup rule that ephemeral fixtures must be removed automatically or by explicit teardown after verification.

## Local setup contract

- Browser URL: `http://vendor.larashops.local:3001`.
- Backend API hostname: `local-ne.larashops.local:8081`.
- If the approved local names are absent from `/etc/hosts`, the agent asks the
  user to add them and does not edit the file autonomously.
- Ordinary checks use FrankenPHP, Postgres, PgBouncer, and Redis. The queue
  service is started only for queued bulk-import checks.
- `vendor:ensure-onboarding-bootstrap` must pass before API exposure, and the
  persona seeder runs afterward. Both are backend-owned; the seeder is
  idempotent.
