# Product-authoring P8.4 — guarded activation verification

Status: **verification passed on 2026-09-16**

The implementation is committed as backend `ad9fc56` and pushed to
`product-authoring-pluggable-families/p8-guarded-activation`. This verification
record is committed and pushed in brain commit `83e707b`.

## Automated evidence

- ProductManagement suite: **147 passed, 611 assertions**.
- Explicit-file containerized Pint: passed.
- Targeted PHPStan for the changed service, readiness, requests, and
  controller: passed with no errors.
- Architecture checks: passed.
- `git diff --check`: passed.
- Octane workers reloaded with the canonical infra compose file.
- Route listing confirms activation, rollback, and readiness endpoints.

The suite covers administrator activation of a ready wholesale candidate,
rollback to the previous retail profile, idempotent mutation behavior,
reprofile protection when products already exist, vendor authorization denial,
existing import processing, and retail create/update regressions.

## Browser and runtime scope

P8.4 changes backend mutation endpoints only; no vendor or buyer UI changed,
so there is no new browser surface to validate in this slice. In-app browser
operational walkthroughs and controlled activation evidence remain P8.5 work.
Wholesale activation remains opt-in and fail-closed outside the explicit admin
endpoint.

## Residuals

- Full upload/queue browser E2E evidence remains the P8.5 operational task.
- No release branch merge or broad wholesale category activation is included.
