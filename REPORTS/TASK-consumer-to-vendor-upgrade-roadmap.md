# Task Plan

## Title
Consumer to vendor additive upgrade roadmap

## Objective
Allow an existing Bazarify user to expand from `consumer` to `consumer + vendor` without creating a second account or hitting avoidable uniqueness conflicts.

## Chunk 1: Analysis
Status: Completed

Scope:
- inspect current vendor signup/verify flow
- confirm whether existing users are blocked before additive role logic can run

Completion Notes:
- current vendor signup and verify requests reject existing phone numbers
- current vendor controller also rejects existing users by phone
- current system therefore does not support additive role upgrade

## Chunk 2: Entry Path And Policy
Status: Completed

Scope:
- decide how an existing consumer initiates vendor upgrade
- decide whether this is guest signup, authenticated upgrade, or both
- define linking authority for phone/email identity

Deliverables:
- accepted policy note
- explicit happy-path and conflict-path design

Completion Notes:
- additive upgrade is accepted for both authenticated and guest entry paths
- authenticated consumer upgrade is the preferred product path
- guest vendor signup should resolve existing eligible phone ownership into upgrade rather than duplicate-user failure
- user-facing copy must explicitly say the existing account is being upgraded for vendor access

## Chunk 3: Backend Additive Upgrade Flow
Status: Pending

Scope:
- allow existing eligible users to add `vendor` role instead of failing as duplicate
- preserve duplicate-account prevention

Deliverables:
- backend request/controller/service changes
- focused backend tests

## Chunk 4: Runtime Verification
Status: Pending

Scope:
- verify upgrade flow from real user state
- confirm session/role payload remains coherent after upgrade

Deliverables:
- runtime verification notes
- follow-up notes for store onboarding entry if needed

## Progress Rule
- do not mix identity-linking policy, backend additive role flow, and store onboarding into one unbounded change
- keep upgrade logic independently verifiable from later store-setup behavior
