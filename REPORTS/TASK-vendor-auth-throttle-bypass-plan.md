# Task Report

## Title
Vendor auth throttle bypass plan

## Planned Implementation
- Define a dedicated `vendor-auth` rate limiter in the auth module route provider.
- Move vendor guest routes from `throttle:3,1` to `throttle:vendor-auth`.
- Gate the bypass on:
  - local/development environment only
  - explicit request header from verification helpers
  - deterministic verification persona credentials only
- Update the CLI auth helper to send the verification header.
- Let the browser helper inherit the same behavior through the CLI session flow.

## Verification Strategy
- Seed the verification personas.
- Re-run repeated CLI auth for seeded personas without `Too Many Attempts.`.
- Re-run browser verification for:
  - `vendor_no_store`
  - one store-backed persona
- Confirm normal route access still behaves as expected after authentication.

## Guardrails
- Do not disable throttling globally.
- Do not bypass throttling for arbitrary local credentials.
- Document the bypass as verification-only infrastructure, not general developer login behavior.
