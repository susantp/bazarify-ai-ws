# Cross-sibling dependency security remediation — verification

## Problem statement

Confirm that the four `main`-targeted dependency remediation PRs contain clean
security audits and that package updates preserve build/runtime compatibility
without source changes.

## Confirmed facts

- Branches and commits: vendor `69a4772`, backend `435ddee`, consumer
  `305c4c3`, app `4d7a306`.
- Merged PRs: [vendor #5](https://github.com/susantp/bazzarify-vendor/pull/5),
  [backend #51](https://github.com/susantp/ecommerce/pull/51),
  [consumer #6](https://github.com/susantp/bazzarify-consumer/pull/6),
  [app #36](https://github.com/susantp/bazzarify-app/pull/36). All targeted
  `main`, were mergeable with no pending reviews, and merged on 2026-09-17.
  Merge commits: vendor `bb81591`, backend `b7af417`, consumer `3f3d667`, and
  app `6922c24`.
- No application source files changed. The P7/P8 feature branches remain
  untouched.

## Assumptions

- Dependency-only build/test failures unrelated to changed manifests are
  reported as observed; they are not expanded into behavior work in this PR.
- Native buyer behavior is owned by the Expo app and is not validated through
  Expo web or the consumer proxy.

## Root cause analysis

Each repository had a distinct vulnerable dependency graph. Consumer's two
lockfiles initially disagreed, and removing Scalar to reduce the graph would
have broken `/api-docs`; verification caught that import and the dependency was
restored before commit.

## Affected modules

The four siblings' dependency manifests and lockfiles only; see the companion
implementation report for the exact paths and commits.

## Solution strategy

Run package-manager audits, type/build checks, the backend test suite, app
platform bundle exports, and a Codex in-app Browser smoke where a local web
runtime can be reached. Inspect each git diff and pushed branch afterward.

## Side effects

The consumer and app use dependency overrides to resolve vulnerable
transitives. Consumer keeps Scalar; Next.js builds its API docs route. No app
source behavior changed.

## Verification results

| Repository | Audit and build checks | Additional result |
| --- | --- | --- |
| Vendor | `bun audit`: no advisories; lint passed. | Production build still fails while prerendering `/_global-error` with React `useContext`; the vendor PR documents reproduction on unchanged `main`. |
| Backend | npm audit: 0; Composer audit: no advisories; Vite build passed. | Pest: 236 passed, 3 skipped, 5 failed. Failures were the architecture return-type check, the `tempnam` security preset check, and three `ProductStoreOwnershipEnforcementTest` cases returning 403. No source files changed. |
| Consumer | npm audit: 0; Bun audit: no advisories; `tsc --noEmit` and production build passed, including `/api-docs`. | ESLint fails with a circular-configuration error from the current legacy ESLint configuration. |
| App | Bun audit: no advisories; Expo dependency check passed using the local offline SDK map; iOS and Android production bundle exports passed. | Lint and typecheck report existing missing-test-dependency, formatting, and type errors. Jest cannot load `@testing-library/react-native`. |

## In-app Browser

The first attempt did not complete: port 3000 belonged to the unrelated
`elegance-auto-spa` checkout and was left untouched, while the vendor app was
not reachable on port 3001. That result was superseded by the follow-up smoke
below.

### Follow-up smoke (2026-09-17)

- Confirmed no vendor dev server was running. The declared command on port 3001
  failed with `EADDRINUSE`; no process was stopped to free it. Started the same
  `package.json` dev script with the explicit fallback port 3013. Its first
  restricted-sandbox invocation also failed with `EADDRINUSE`; rerunning that
  same script with local network access enabled started Next successfully:
  `bun run dev -- --port 3013`.
- The Codex in-app Browser opened
  `http://vendor.larashops.local:3013/`. `/` redirected to `/login` (HTTP 307),
  and the rendered page had title `Login`, one `Email/Phone` textbox, and one
  `Sign In` button. Browser logs contained React DevTools info and the HMR
  connection only; there were no console errors.
- The initial navigation call timed out while waiting, but subsequent tab
  inspection confirmed the final URL, title, controls, and rendered DOM. This
  was an unauthenticated page-load smoke, not a full vendor workflow regression.
- Stopped the server started for this check and closed its Browser tab. Removed
  the generated untracked `AGENTS.md` and `CLAUDE.md`; the vendor worktree is
  clean. Port 3000 and its unrelated process were left untouched. No host
  browser was used.

## Git and cleanup

- `git diff --check` passed for all remediation branches before commit.
- Backend, consumer, and app commits were pushed to their security refs; vendor
  branch was already pushed.
- The vendor-generated untracked `AGENTS.md` and `CLAUDE.md` files were
  removed. The app's already-running Metro process and unrelated port-3000
  service were not stopped or modified.
- All four remediation PRs were merged after GitHub reported each cleanly
  mergeable. No required failing CI checks or pending reviews were reported;
  the local verification gaps listed above remain documented as existing
  issues outside the dependency-only scope.
- Residue audit: the implementation/verification report pair exists; this
  follow-up changed no application source, exports, aliases, or route stubs,
  and added no unowned action items. The generated vendor instruction files
  were removed; all five local worktrees are clean after Brain closeout.
