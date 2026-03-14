# Task Report

## Title
Vendor browser auth helper plan

## Planned Implementation
- Install a browser automation package as a vendor dev dependency.
- Add a local script in the vendor repo for authenticated browser verification.
- Use the existing development login button rather than introducing a separate fake browser auth path.
- Add a package script for discoverability.
- Update the vendor runtime runbook to distinguish:
  - CLI auth checks
  - browser auth checks

## Verification Strategy
- Ensure the vendor app is running on port `3001`.
- Run the browser verification script.
- Confirm it can:
  - reach `/login`
  - use `Dev Login`
  - navigate to an authenticated vendor page
  - verify expected authenticated/no-store UI state
