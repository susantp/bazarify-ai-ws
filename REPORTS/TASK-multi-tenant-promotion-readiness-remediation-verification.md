# Multi-tenant promotion-readiness remediation verification

## Problem statement

Verify remediation slices R1–R3 and record their story merges, then track the
R4 cross-repository checks and authorized Consumer release promotion. This
report does not claim the overall remediation or release promotion is
complete.

## Confirmed facts

- Backend story is `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f` after R1 and R3.
- Vendor story is `bba23242f1807a9c99724758604e7834d136ecbd` after R2.
- Vendor local, `origin/multi-tenant/main` tracking and live GitHub
  `refs/heads/multi-tenant/main` all resolve to `bba23242f1807a9c99724758604e7834d136ecbd`.
- Vendor worktree is clean on `multi-tenant/main`; R2 feature commit is an
  ancestor of the story merge. Backend local, tracking and live
  `multi-tenant/main` refs all resolve to
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`. Feature `37fdf1c` is an
  ancestor of that merge; the backend worktree is clean. Backend
  `release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0`.

## Assumptions and root cause analysis

- Existing R1 and R2 policies/capability semantics are preserved; tests check
  their positive and negative role boundaries.
- An initial standalone `tsc` overlapped Next's `.next/types` regeneration and
  reported missing generated page types. After the production build completed,
  standalone TypeScript passed. This was check ordering, not a source defect.

## Affected modules

- R1 backend store provisioning request/controller and feature tests.
- R2 vendor capability policy, five operational pages, workspace switcher and
  capability tests.

## Verification steps and outcomes

### R1 — backend

- Focused `StoreCreationTransactionalOnboardingTest`: 5 passed, 28 assertions.
- Configured PHPStan analysis: 20/20 targets, no errors.
- Containerized Pint on the three changed PHP paths and `git diff --check`:
  passed.
- Feature commit `3053fd1cf7716936cf229914e70cd37184ba6484` is an ancestor of
  backend story merge `820b33e1b2fbcc35b8929c57ada0896392d02b6e`.

### R2 — vendor

- `bun test tests/workspace-capabilities.test.ts`: 4 passed, 60 assertions.
- `bunx tsc --noEmit`: passed.
- Touched-file `bunx eslint`: passed.
- Touched-file `bunx prettier --check`: passed.
- `bun run build`: passed, including Next's TypeScript phase and route
  generation.
- Post-merge focused Bun test and `git diff --check`: passed.
- Direct platform/tenant role-check scan: operational page checks are gone;
  role predicates remain only in centralized workspace/capability domain
  functions.
- Residue scan: no session-authored TODO/FIXME, placeholder, or stub was
  introduced; new capability members are consumed by the target routes and
  covered by the capability tests.
- `bunx tsc --noEmit --noUnusedLocals --noUnusedParameters --pretty false`
  reports existing TS6133/TS6192 diagnostics in untouched files; no diagnostic
  names an R2-touched file.
- Feature commit `cefcd06c404501e0639af946008a5d803f888c74` is an ancestor of
  vendor story merge `bba23242f1807a9c99724758604e7834d136ecbd`. Local,
  tracking and live remote story refs match; worktree is clean.

### R3 — backend negative contract proofs

- `BuyerTenantPayloadIsolationTest`: 1 passed / 83 assertions. Product detail,
  category browse, cart and order responses retain public product/store/order
  identities while excluding tenant membership, role/permission pivot and
  authorized-store projections and private fixture UUIDs.
- `AdminTicketControllerTest`: 2 passed / 27 assertions. Platform admin's
  existing positive path remains green; vendor, tenant-admin, sales-manager
  and operator receive 403 for raw-ticket index, show, comment and transition.
  Ticket status and comment count remain unchanged after the denied attempts.
- Post-merge combined run: 3 passed / 110 assertions. Containerized Pint
  `--test`, `git diff --check`, and the touched-path residue scan passed.
- R3 changed no API producer, schema, policy or runtime behavior, so no
  Consumer/mobile contract update or app smoke was required for this slice.
- Feature commit `37fdf1c64583f7f72764c0b9b5bb11dd1b472512` was locally
  merged with `--no-ff`, pushed via the story destination branch, and verified
  as an ancestor. Local, tracking and live story refs agree at
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`.

## Residual risks and remaining work

- R4 still needs the final full ecosystem requirement-to-evidence matrix and
  residue audit. Backend and vendor `release-next` promotion remains outside
  this report and requires separate approval.

### R4 — Consumer image promotion

- Consumer source branch `codex/consumer-image-build-fix` was verified at
  `4d3eb129055319f5ae234fd9b31dd95b8456df2c`; destination `release-next` was
  verified at `98af461a8b34901ccf4e4281b33519090da3a8a2` before the approved
  local `--no-ff` merge.
- Local merge commit `3b063529efc8b312edab2bdb02f99bae8fc2db8e` was pushed via
  the local `release-next` branch. After push, local, tracking and live
  `refs/heads/release-next` all resolved to that SHA; the feature commit is an
  ancestor and the worktree is clean.
- Post-merge `bun run test`: 9 tests passed / 16 expectations. `bunx tsc
  --noEmit` and `bun run build` passed. `bun run lint` exited 0 with 0 errors
  and 29 warnings in untouched Consumer files/config.
- `infra/build-image.sh consumer arm` built
  `techbizz/consumer:latest-arm` successfully from the merged checkout using
  Bun 1.4.2, frozen lockfile install, Next Webpack production build,
  TypeScript, static generation and standalone export. No running service was
  restarted.
- The first `docker compose ... build consumer` invocation reported
  `No services to build` because the production Compose service references a
  prebuilt image and has no `build:` target. The existing infra image helper
  was then used and completed successfully.
- Before infra merge, local `bazzarify-config` and its tracking ref were
  `b1c69638fa203d7ec1b676718e8c539740e74e6c`; feature and tracking refs are
  `ebff74445bfdda4619d41e1fb5bde2117a360d1d`. Both Compose files validate
  with the declared env files, `bash -n build-image.sh` and feature diff check
  pass. The only worktree untracked paths are the pre-existing operator
  artifacts `mysql/` and `nginx/sites/main-site.conf`; they were not changed,
  staged or deleted.

### R4 — infra tenant-host promotion

- Infra source `codex/multi-tenant-slice-f-infra` was verified at
  `ebff74445bfdda4619d41e1fb5bde2117a360d1d`; destination
  `bazzarify-config` was verified at `b1c69638fa203d7ec1b676718e8c539740e74e6c`
  before the separate user-approved local `--no-ff` merge.
- Local merge commit `7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96` was pushed via
  local `bazzarify-config`. After push, local, tracking and live refs all
  resolve to that SHA; source is an ancestor. The tracked worktree is clean;
  only the pre-existing untracked operator files `mysql/` and
  `nginx/sites/main-site.conf` remain, untouched.
- Both Compose configurations validated with the declared env files;
  `bash -n build-image.sh` and merge diff check passed. The existing
  `build-image.sh nginx arm` helper built `techbizz/nginx:latest-arm`
  successfully. No running service was restarted.
