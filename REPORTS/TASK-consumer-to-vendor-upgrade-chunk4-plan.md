# Task Plan

## Title
Consumer to vendor additive upgrade roadmap chunk 4 runtime verification

## Immediate Plan
- keep the verified backend additive-upgrade behavior as the authority baseline
- keep the vendor success-copy wiring in place
- treat local OTP-provider binding as the only blocker for full live browser proof

## Verification Options
- preferred:
  - add a controlled local verification override for vendor signup runtime
- fallback:
  - accept split verification:
    - backend focused tests for identity and role behavior
    - vendor static verification for user-facing success copy

## Decision Rule
- do not weaken production verification-provider behavior just to simplify tests
- if a local override is introduced later, it must be explicitly local-only and documented
