# Task Report

## Title
Vendor CLI auth helper plan

## Planned Implementation
- Add a script under the vendor repo, likely `scripts/vendor-auth-session.ts`.
- Reuse existing environment contracts:
  - `API_URL`
  - `APP_KEY`
  - `SESSION_SECRET`
- Support:
  - explicit credential/password input
  - dev-login defaults as an option
  - optional output to cookie-jar/header files
- Add a package script for discoverability.
- Document the helper in the vendor runtime runbook and change-log.

## Verification Strategy
- Run the helper with dev credentials.
- Confirm it returns:
  - backend token
  - resolved vendor user UUID
  - signed `session` cookie value
- Use the output to request a protected vendor route and confirm authenticated access semantics.

## Guardrails
- No fake local session authority.
- No hardcoded auth token defaults.
- Keep the helper for development verification, not application runtime use.
