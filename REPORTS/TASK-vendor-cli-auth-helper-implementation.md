# Task Report

## Title
Vendor CLI auth helper implementation

## Implementation Summary
- Added `/Users/apache/techbizz/bazzarify-vendor/scripts/vendor-auth-session.ts`.
- Added `auth:session` script to `/Users/apache/techbizz/bazzarify-vendor/package.json`.
- The helper:
  - logs in through the real vendor credential endpoint
  - fetches the real vendor user
  - signs the same `session` cookie shape used by the vendor app
  - prints a curl-usable `Cookie: session=...` header
  - can optionally write cookie/header artifacts for repeated CLI checks

## Intended Use
- authenticated SSR/protected-route verification
- redirect checks
- response body and page-access checks
- fast local verification without browser interaction

## Explicit Limit
- This helper does not replace browser verification for client interaction, hydration, or UI behavior.
