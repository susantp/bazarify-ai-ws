# Multi-tenant Slice G — verification

## Code and ecosystem verification

The underlying Slice F implementation passed the checks recorded in
`TASK-multi-tenant-slice-f-verification.md`. Final relevant outcomes:

| Repository / check | Result |
|---|---|
| Backend full suite | 344 passed, 3 skipped, 1,820 assertions |
| Backend tenant-host suite | 4 passed, 12 assertions |
| Backend PHPStan / Pint | PHPStan 20/20, no errors; Pint passed on changed PHP files |
| Vendor Bun tests | 22 tests / 69 expectations; tests use `bun:test` |
| Vendor typecheck / lint / build / format | Passed; lint exit code 0 |
| Consumer regression | Bun tests 9 / 16 expectations; typecheck, lint and build passed |
| Mobile regression | Bun-invoked Jest: 128 suites / 178 tests; typecheck and lint passed |
| Slice G local fixture | Backend local-only seeder passed twice; PHP syntax and Pint passed |
| Slice G vendor checks | Bun tests 22 / 69 expectations, TypeScript, lint, production build, touched-file formatting and diff check passed |
| Slice G authenticated Browser | Tenant admin, dual-member switching, single-store vendor, and platform super-admin all passed |
| Compose configurations | Production and development configs both validated |
| Nginx routing config | Disposable syntax check passed; existing issuer-certificate `ssl_stapling` warnings remain |
| Source residue | No Node test/assert imports, TODO/FIXME, placeholder path or new dead symbol in changed code |

Slice F's verification report records that its login-route smoke did not
include an authenticated tenant-admin walkthrough. Slice G's separate
authenticated workflow results are recorded below. The Nginx routing config
was syntax-tested but Nginx itself was not started; that boundary remains
unchanged.

## Git reconciliation

Local and live remote refs match for the backend feature
`a7e356fd34851eca4ec43e556d19bd48f0e6d951` and story
`d734feaaa8c2f03b0e044074e31ae8412019233f`; the backend worktree is clean on
`multi-tenant/main`.

Local and live remote refs match for the vendor feature
`61aa5a0aa050cea4287c35ab25211d71ab3e7794` and story
`e19d7b0bbbc4e92f7fd3e781b3110c3bff06f887`; the vendor worktree is clean on
`multi-tenant/main`.

Infra feature `9a9e8e65cc3061b80da3f83d13872d45d30b8925` matches its live
remote. Infra has no story branch. Its `bazzarify-config` branch remains
`b1c69638fa203d7ec1b676718e8c539740e74e6c`. Only the pre-existing local
`mysql/` and `nginx/sites/main-site.conf` artifacts remain untracked there.

Backend `release-next` remains
`108104180a83595ad1fdc7888717fedf1038b3a0`; vendor `release-next` remains
`84a2ffccd8181cf5155acebcf36f518407f514dd`. Neither was changed.

## Slice G authenticated Browser verification

The isolated local fixtures were created by
`Modules/Tenancy/database/seeders/TenantWorkspaceBrowserVerificationSeeder.php`.
The explicit local-only seeder was run twice successfully to verify repeatable
setup. It is not registered with the general database seeder. The existing
vendor Browser auth script ran through the repository-declared Bun script at
`http://localhost:3001`; the already-running local application services were
reused.

All four required Browser cases passed:

- Tenant admin sees Alpha Store One and Alpha Store Two, with no Beta store.
- The dual-member user opens Alpha as an operator with only its assigned store,
  switches to Beta as sales manager, and switches back to Alpha. Each switch
  updates the dashboard and authorized store list immediately, and the choice
  persists after a fresh page load. No foreign store appeared in either view.
- The vendor sees only its owned Alpha store.
- Platform super-admin sees Platform overview, Tenant status, and Top stores on
  the same dashboard page.

The dual-member run exposed and verified a real UI defect. The shared sidebar
used the same-route selection action as the initial workspace chooser; returning
to `/` could leave the current Router tree on the previous tenant. The selected
tenant `<select>` also retained its uncontrolled value across a refreshed
Server Component tree. The sidebar now uses its own server action backed by the
same validation routine, a small client form calls `router.refresh()` after the
server action succeeds, and the select is keyed to the selected tenant UUID.
The browser check waits for the live dashboard/store view to change before
reloading to prove persisted selection.

### In-app Browser re-verification — 2026-09-27

The same four tenant-workspace cases were rechecked directly in the Codex
in-app Browser at the existing local vendor app on port 3001, using the
local-only QA fixtures. This closes the earlier proof-path gap; the separate
Bun/Playwright run above remains useful automated regression evidence.

- Tenant admin: QA Tenant Alpha showed its two authorized stores and no Beta
  workspace data.
- Dual member: Alpha showed only the assigned Alpha store; switching to Beta
  showed only the Beta store; switching back to Alpha and reloading preserved
  Alpha and its assigned-store scope.
- Vendor: the Alpha vendor showed only QA Alpha Store One.
- Platform super-admin: the same dashboard rendered Platform overview, tenant
  status, and top stores.
- Browser console showed no errors or warnings in the platform view. The
  temporary QA session was signed out and the temporary Browser tab was closed.

The automated authenticated Browser run used the existing Playwright
dependency through the declared Bun script to keep application JavaScript and
TypeScript tooling and APIs on Bun. The in-app Browser re-verification above
also completed the planned direct UI walkthrough. No Node.js command, Node
test/assertion API, npm, or npx was used for application checks.

External wildcard DNS and TLS certificate installation are not part of local
Slice G; deployed `TENANT_BASE_DOMAIN` must match the deployment DNS/cert.
Feature/story delivery is complete: backend feature `798b88f5285526ff72879572f8ace15083d885ec`
is locally no-ff merged and pushed to backend `multi-tenant/main` at
`0806e595a1e7474ac75a4400ec387063661151df`; vendor feature
`d5f60f11df664390893da38568a1fd76595fb959` is locally no-ff merged and pushed
to vendor `multi-tenant/main` at `88f281007e9a5a0463b3d082a8bb9cc7a52629d5`.
Feature/story local, tracking, and live refs agree, and both story worktrees
are clean. Backend and vendor `release-next` are unchanged; story-to-
`release-next` promotion remains a separate approval gate.

## Full-stack image and runtime regression — 2026-09-27

This follow-up rebuilt the changed service images and verified them in the
existing local ecosystem. It did not change backend, vendor, or consumer
application source behavior.

| Check | Outcome |
|---|---|
| Vendor image build | Passed with Bun 1.4.2; Next compile, TypeScript, page-data collection, static generation, and image build completed |
| Consumer image build | Passed with Bun 1.4.2 after regenerating the lockfile using Bun's lock-only command; frozen install, Next compile, TypeScript, static generation, and standalone export completed |
| Nginx image build | Passed; the existing `.dockerignore` excludes the local site config and log directory |
| Current Compose services | Consumer, FrankenPHP, Nginx, PgBouncer, Postgres, queue worker, Redis, and vendor are Up; FrankenPHP, PgBouncer, and Postgres report healthy; `storage-link` is Exited (0), as expected for its one-shot task |
| FrankenPHP health | Passed: `{"status":"ok","version":"1.0.0"}` |
| Vendor container route | Passed: `/login` returned HTTP 200 HTML using Bun `fetch` inside the running container |
| Consumer container route | Passed: `/api/v1/consumers/categories` returned HTTP 200 JSON using Bun `fetch` inside the running container |
| Nginx host routing | Passed: vendor `/login` and Consumer categories both returned HTTP 200 through local HTTPS host routing |
| Nginx config | Passed: `nginx -t` reports syntax OK and test successful; the existing issuer-certificate `ssl_stapling` warnings remain |

The first inline Bun probe used `process.exit` in an unexecuted failure branch.
Both routes returned 200, but that Node-compatible global violated the Bun-only
rule; I reran both probes with a thrown error for failure handling. M-27 records
the correction. The final route evidence above comes from the Bun-native rerun.

The local HTTPS routing probes used `curl --insecure` because the configured
Cloudflare Origin certificate is not trusted for the local `.local` hostname;
these probes verify route/status, not browser TLS trust. The existing Slice G
authenticated in-app Browser checks above remain the UI evidence.

Operational recovery: an initial `up` mistakenly selected the production
Compose file without `--no-deps`, which recreated shared-name dependencies and
replaced the source-mounted development FrankenPHP configuration. Postgres
returned healthy on its existing bind-mounted data; FrankenPHP was restored
using `docker-compose-dev.yaml`, and the already-created vendor, Consumer, and
Nginx containers were started with `--no-deps --no-recreate`. Final health and
HTTP probes above passed. No migration ran and no database data was changed.
The corrected prevention guidance is recorded in `MEMORY/DO_NOT_REPEAT.md`
M-26. Pre-existing untracked `infra/mysql/` and
`infra/nginx/sites/main-site.conf` operator artifacts were not edited, staged,
or deleted.

### Image feature delivery and final runtime — 2026-09-27

- Vendor image commit `241eaca5fb966ae2ef58ba5117af97dfedc7183d` was pushed to
  `codex/multi-tenant-vendor-image-build-fix`, then locally no-ff merged and
  pushed to Vendor `multi-tenant/main` at
  `4e24c87dd0f44a105fb9f2105f4f0e4117d46f5a`.
- Consumer image commit `4d3eb129055319f5ae234fd9b31dd95b8456df2c` was pushed
  to `codex/consumer-image-build-fix`, based directly on Consumer
  `release-next` tip `d251e5eca12a8acbc39b38a89d37ed2bc5249c8f`. The stale
  pre-release local feature branch was not used. Consumer has no tenancy
  contract change and no destination branch was moved.
- Infra commit `ebff74445bfdda4619d41e1fb5bde2117a360d1d` was pushed to the
  existing tenant-host feature `codex/multi-tenant-slice-f-infra`; infra has
  no story branch.
- The Consumer image built from its current release-next-based feature was
  started selectively with the production Compose file and `--no-deps`; the
  Vendor image was similarly refreshed (`--force-recreate` was necessary
  because its image tag was reused). Final in-container Vendor `/login`,
  Consumer categories, both Nginx host routes, and FrankenPHP `/health` all
  passed. Other long-running services remained up/healthy; the one-shot
  `storage-link` remained Exited (0).
- No `release-next` branch was promoted.
