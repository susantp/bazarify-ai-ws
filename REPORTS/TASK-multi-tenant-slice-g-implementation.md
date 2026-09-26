# Multi-tenant Slice G — implementation and delivery

## Scope

Close out the accepted multi-tenant implementation after Slice F: reconcile
all relevant refs, deliver verified feature commits, merge backend and vendor
features locally into their existing story branches, and audit repository
residue. `release-next` promotion remained outside this authorization.

## Previously delivered Slice F commits

| Repository | Feature commit | Destination commit | Result |
|---|---|---|---|
| Backend | `a7e356fd34851eca4ec43e556d19bd48f0e6d951` | `d734feaaa8c2f03b0e044074e31ae8412019233f` on `multi-tenant/main` | Local no-ff merge, then destination push |
| Vendor | `61aa5a0aa050cea4287c35ab25211d71ab3e7794` | `e19d7b0bbbc4e92f7fd3e781b3110c3bff06f887` on `multi-tenant/main` | Local no-ff merge, then destination push |
| Infra | `9a9e8e65cc3061b80da3f83d13872d45d30b8925` | None | Feature pushed; infra has no story branch |

The infra `bazzarify-config` branch remains at
`b1c69638fa203d7ec1b676718e8c539740e74e6c`. Local `mysql/` and
`nginx/sites/main-site.conf` artifacts were not staged or changed.

## Slice G feature and story delivery

| Repository | Feature branch / commit | Story branch / merge commit | Result |
|---|---|---|---|
| Backend | `codex/multi-tenant-slice-g-browser-fixture-backend` / `798b88f5285526ff72879572f8ace15083d885ec` | `multi-tenant/main` / `0806e595a1e7474ac75a4400ec387063661151df` | Feature pushed; local no-ff merge performed; story pushed |
| Vendor | `codex/multi-tenant-slice-g-browser-fixture-vendor` / `d5f60f11df664390893da38568a1fd76595fb959` | `multi-tenant/main` / `88f281007e9a5a0463b3d082a8bb9cc7a52629d5` | Feature pushed; local no-ff merge performed; story pushed |

Local, tracking and live feature/story refs match. Both story worktrees are
clean. Backend `release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0`;
vendor `release-next` remains `84a2ffccd8181cf5155acebcf36f518407f514dd`.
Neither was changed.

## Bun-only enforcement

Brain M-27 and `CORE/DIRECTIVES.md` require Bun for JavaScript/TypeScript
commands, scripts, tests and APIs. Node.js, Node modules, Node-compatible
test/assertion substitutes, npm and npx are not fallbacks. Slice G's browser
check uses the existing declared Bun script, Bun APIs and the repository's
Playwright dependency. A typed Bun runtime declaration replaces the former
Node subprocess APIs in that script.

## Slice G Browser gate and UI correction

Local fixture support was added in backend feature branch
`codex/multi-tenant-slice-g-browser-fixture-backend` as an explicit,
local-environment-only tenant workspace seeder. It is not part of the general
database seed path. The fixture creates two tenants, scoped tenant-admin and
vendor users, one dual-member with different roles, three stores, one assigned
operator store, onboarding-ready vendor records, and a platform super-admin.

Vendor feature branch `codex/multi-tenant-slice-g-browser-fixture-vendor` adds
the four Browser workflows and a small client-side workspace switch form. It
shares the existing server-side membership validation, refreshes the current
Router tree after a successful sidebar switch, and keys the selected control to
the current tenant so UI and session do not diverge. The initial workspace
chooser retains its redirect to the dashboard.

Residue review found each added component/action/script helper has a consumer,
the backend fixture is explicitly invokable and local-only, both implementation
and verification reports exist, and no session-authored TODO/FIXME, alias,
placeholder, or Node test/assert import remains. The repository-wide strict
unused-locals pass reports existing diagnostics in untouched editor/core/slider
files; none are in the Slice G touched files.

The final vendor change was tested on its feature branch, locally merged into
the existing `multi-tenant/main` story branch, and pushed. Backend fixture and
vendor Browser code are delivered at the SHAs above. Local `release-next`
branches remain outside the scope.

## Scope boundary

The backend and vendor `release-next` branches were intentionally unchanged.
Promotion from either story branch requires separate explicit approval.

## Full-stack image delivery follow-up — 2026-09-27

The Slice G ecosystem check exposed container-build defects without requiring
tenant API changes. Vendor and Consumer Dockerfiles were updated to use Bun
1.4.2 for dependency installation, build, and runtime. Vendor copies its patch
directory before frozen install. Consumer uses the Bun 1.4 lockfile format
and its repository-declared Webpack build path. Infra's image helper now
returns a failing status when Docker build fails and quotes the image name in
the removal command.

| Repository | Feature delivery | Story delivery | Result |
|---|---|---|---|
| Vendor | `codex/multi-tenant-vendor-image-build-fix` / `241eacac` | `multi-tenant/main` / `4e24c87` | Feature pushed; local no-ff merge and story push completed |
| Consumer | `codex/consumer-image-build-fix` / `4d3eb12` | None | Isolated feature pushed from current `release-next` base `d251e5e`; no tenant contract or destination merge |
| Infra | `codex/multi-tenant-slice-f-infra` / `ebff744` | None | Existing tenant-host feature updated and pushed; infra has no story branch |

No `release-next` branch was changed. The local Consumer branch created from
the stale pre-release feature was not used; the delivered image fix starts at
the current Consumer `release-next` and was built and routed successfully.
Local infra MySQL and Nginx operator files were not staged or modified.
