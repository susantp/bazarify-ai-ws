# Task Report

## Title
Consumer to vendor additive upgrade roadmap chunk 3 backend flow

## Phase
Analysis

## Implementation Target
- allow guest vendor verification to upgrade an existing eligible `consumer` by phone
- keep true new-phone vendor signup working
- reject already-vendor and non-consumer existing users explicitly

## Guardrails
- do not create a second user when phone ownership already matches an eligible consumer
- do not silently widen the path for privileged or ambiguous existing identities
- do not fold store onboarding into role-upgrade mechanics
