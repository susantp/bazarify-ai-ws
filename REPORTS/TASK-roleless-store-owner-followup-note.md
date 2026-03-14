# Task Note

## Title
Roleless store owner follow-up

## Status
Deferred Follow-Up

## Reason
One roleless user with a store remains after the consumer-role backfill. That record is ambiguous and should not be auto-labeled as `consumer`.

## Intended Direction
- inspect how the user became a store owner without any explicit role
- repair the account through a targeted role/identity review
- likely expected outcome is explicit `vendor`, but this should be confirmed before mutation

## Not Part Of Current Remediation
- this note is intentionally separate from consumer-role forward assignment and bulk backfill
