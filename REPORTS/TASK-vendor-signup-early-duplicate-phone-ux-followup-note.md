# Task Note

## Title
Vendor signup early duplicate-phone UX follow-up

## Status
Deferred / Backlog

## Observation
- During vendor signup, an existing `vendor` phone currently advances to the OTP step.
- The hard rejection happens later at verify-signup, not on the first phone-submit step.

## Current Behavior
- This is expected with the current additive-upgrade implementation:
  - phone submit starts verification
  - verify-signup decides whether the phone owner is:
    - eligible existing `consumer` to upgrade
    - already `vendor`
    - other ineligible existing identity

## Desired Follow-up
- improve UX by detecting obvious non-upgradeable existing vendor phones earlier
- ideally surface:
  - "This account already has vendor access. Please sign in."
- keep the additive consumer-upgrade path intact while reducing unnecessary OTP friction for known existing vendors

## Reason Deferred
- current implementation is functionally correct at verify-signup
- this is a UX optimization and flow refinement, not a correctness blocker
