# Task Note

## Title
Consumer to vendor additive upgrade follow-up

## Status
Deferred Follow-Up

## Reason
Industry-standard direction for Bazarify should allow one identity to hold both `consumer` and `vendor` roles. The current codebase likely does not treat that upgrade path cleanly yet, especially around vendor phone-based registration and existing-user conflict handling.

## Follow-Up Questions
- Can an existing consumer upgrade into `vendor` without creating a second account?
- Does vendor signup currently fail on existing phone/email instead of linking and adding role capability?
- What is the correct additive role/linking path for an already-authenticated or already-registered consumer?

## Intended Direction
- keep one canonical user identity
- add `vendor` role as capability expansion
- do not remove `consumer`
- avoid duplicate accounts and fragmented user history

## Not Part Of Current Remediation
- this note is intentionally separate from consumer-role forward assignment and legacy backfill
- handle it as its own governed analysis task later
