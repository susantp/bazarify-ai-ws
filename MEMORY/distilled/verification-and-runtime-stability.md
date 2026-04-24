# Domain
Verification And Runtime Stability

## Summary
Operational stability depends on environment-correct verification. Backend behavior is validated in containerized runtime, frontend repos use Bun-based workflows, and test/tooling failures often expose real behavioral drift once environment-specific blockers are removed.

## Architectural Invariant
- Verification must run in the environment that owns runtime behavior.
- Test-only stabilization is allowed when it preserves production behavior and exposes real regressions instead of hiding them.
- Tooling fixes must align with the repository’s actual package/runtime stack.

## Common Failure Modes
- Host-side assumptions for backend commands when the runtime authority is the containerized Laravel environment.
- Memory or Xdebug test settings masking real failures until stabilized.
- Frontend lint/build commands drifting from actual framework/runtime expectations.
- Treating verification blockers as isolated tooling issues when they hide domain regressions underneath.

## Affected Repositories Or Modules
- `backend` sibling (`/Users/apache/techbizz/bazzarify-docker/src/backend`)
- `bazzarify-vendor`
- `bazzarify-consumer`
- `bazzarify-app`

## Implementation Anchors
- Backend test runtime:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/phpunit.xml`
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- Backend style/static analysis:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/composer.json`
- Frontend toolchains:
  - `/Users/apache/techbizz/bazzarify-vendor/package.json`
  - `/Users/apache/techbizz/bazzarify-consumer/package.json`
  - `/Users/apache/techbizz/bazzarify-app/package.json`

## Source References
- `MEMORY/behavioral-inconsistencies/phpunit-memory-exhaustion-tests-2026-02-23.md`
- `MEMORY/behavioral-inconsistencies/vendor-lint-and-backend-pint-stabilization-2026-02-22.md`
- `MAP/behavior-map.md`
- `MEMORY/runbooks/backend-tests-runbook.md`
- `RECONCILIATION/LAST_SCAN.md`
