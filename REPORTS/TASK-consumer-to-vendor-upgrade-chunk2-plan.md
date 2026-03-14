# Task Plan

## Title
Consumer to vendor additive upgrade roadmap chunk 2 entry policy

## Accepted Policy
- One canonical `users` identity may hold both `consumer` and `vendor`.
- Vendor onboarding must add capability to the existing identity when the user is already known, not create a second user.
- The system should communicate upgrade explicitly:
  - "You already have an account."
  - "We are upgrading it for vendor access."

## Entry Paths

### Authenticated Consumer
- Preferred path for a signed-in consumer is a dedicated vendor-upgrade entry.
- The existing authenticated user is the authority for identity ownership.
- Phone verification can still be required to complete vendor upgrade if the flow needs verified phone ownership.

### Guest Vendor Signup
- Guest vendor signup remains available.
- If the submitted phone does not belong to an existing user:
  - continue with normal vendor signup
- If the submitted phone belongs to an eligible existing user:
  - continue as upgrade after OTP verification
  - do not fail as duplicate-account creation

## Conflict Rules
- Existing user with incompatible identity state should produce explicit conflict handling, not silent creation attempts.
- Duplicate prevention remains required for genuinely different users or ambiguous identity ownership.
- Password handling for upgrade should be revisited in the backend implementation chunk rather than assumed here.

## Implementation Boundaries For Next Chunk
- remove hard duplicate-phone rejection only where additive upgrade is valid
- preserve true duplicate-account prevention
- keep store onboarding separate from the role-upgrade mechanics

## Verification Target
- new guest vendor signup still works
- existing consumer with matching phone upgrades cleanly
- user messaging clearly states upgrade instead of new account creation
