# Active Task

## Title
Stabilize mobile auth, logout, and auth-domain redirection

## Status
Completed

## Scope
- audit logout, auth transition ownership, and auth-domain correction in the Expo app
- fix logout so session clearing, route-tree hold, and post-auth/post-logout navigation are coordinated by the auth lifecycle instead of timer-based root behavior
- centralize authenticated session writes so login and register use the same token/user persistence semantics
- clear stale private state and tighten protected redirect storage so auth transitions do not leak private state or invalid redirect targets
- verify the slice with targeted formatting, type-scan, and auth-surface consistency checks

## Reports
- `REPORTS/TASK-mobile-auth-logout-redirection-implementation.md`
- `REPORTS/TASK-mobile-auth-logout-redirection-verification.md`
