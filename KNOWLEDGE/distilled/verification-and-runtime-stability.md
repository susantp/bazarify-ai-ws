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

## Mobile Design-System Runtime Boundaries

- The mobile design system targets React Native and React Native Web. A native
  dependency is not automatically web-compatible because it is imported by a
  React Native screen; keep platform-specific behavior behind an owned adapter
  and verify the web import graph separately.
- Slice 1's web export exposed three concrete boundaries: native-only
  `react-native-pager-view`, Lexical's native runtime, and Expo Router's
  `file.png` asset loading. The fixes use the owned Carousel, an isolated
  runtime-neutral Lexical converter, and a Metro-compatible asset/dependency
  selection. Treat those adapters as compatibility contracts during later
  design-system work.
- JS/style edits can use Metro reload. Changes to Expo SDK, native modules,
  plugins, or generated native configuration require a rebuilt development
  client before native verification. See
  `RUNBOOKS/local-sibling-runtime.md` → Native rebuild boundary.

## Affected Repositories Or Modules
- `backend` sibling (`/Users/apache/techbizz/bazzarify/src/backend`)
- `bazzarify-vendor`
- `bazzarify-consumer`
- `bazzarify-app`

## Implementation Anchors
- Backend test runtime:
  - `/Users/apache/techbizz/bazzarify/src/backend/phpunit.xml`
  - `/Users/apache/techbizz/bazzarify/brain/RUNBOOKS/backend-tests-runbook.md`
- Backend style/static analysis:
  - `/Users/apache/techbizz/bazzarify/src/backend/composer.json`
- Frontend toolchains:
  - `/Users/apache/techbizz/bazzarify/src/vendor/package.json`
  - `/Users/apache/techbizz/bazzarify/src/consumer/package.json`
  - `/Users/apache/techbizz/bazzarify/src/mobile/package.json`

## Source References
- `MEMORY/behavioral-inconsistencies/phpunit-memory-exhaustion-tests-2026-02-23.md`
- `MEMORY/behavioral-inconsistencies/vendor-lint-and-backend-pint-stabilization-2026-02-22.md`
- `MAP/behavior-map.md`
- `RUNBOOKS/backend-tests-runbook.md`
- `RUNBOOKS/local-sibling-runtime.md`
- `REPORTS/TASK-mobile-design-system-slice1-verification.md`
- `REPORTS/TASK-mobile-expo-sdk-57-xcode27-upgrade-verification.md`
- `REPORTS/TASK-mobile-native-runtime-ecosystem-regression-verification.md`
- `RECONCILIATION/LAST_SCAN.md`
