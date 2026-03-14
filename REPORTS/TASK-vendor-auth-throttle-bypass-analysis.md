# Task Report

## Title
Vendor auth throttle bypass analysis

## Problem Statement
Local verification now has deterministic vendor personas, but repeated CLI/browser logins against those personas trip the vendor auth route throttle and block runtime verification before the real UI flow is exercised.

## Confirmed Facts
- Vendor auth guest routes currently use `throttle:3,1`.
- The throttle is applied at the route layer for vendor signup and login.
- The local verification helpers authenticate by calling the real vendor login endpoint.
- Repeated persona checks can trigger `Too Many Attempts.` even though the target of the task is post-auth route or UI behavior.

## Constraints
- Production throttling must remain intact.
- The bypass must not become a general local auth bypass.
- The bypass should only exist for the deterministic verification workflow.

## Solution Direction
- Replace the hardcoded vendor auth throttle with a named limiter.
- Keep the default vendor throttle unchanged for normal requests.
- Allow `Limit::none()` only when all of the following are true:
  - environment is local/development
  - request carries an explicit verification header
  - the credential belongs to an approved verification persona
