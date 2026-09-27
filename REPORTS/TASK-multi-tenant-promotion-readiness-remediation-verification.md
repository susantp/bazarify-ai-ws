# Multi-tenant promotion-readiness remediation verification

## Problem statement

Verify remediation slices R1–R3 and record their story merges. This report does
not claim the overall remediation or release promotion is complete.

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

- R4 still needs full ecosystem verification, the requirement-to-evidence
  matrix, and infra/Consumer delivery reconciliation.
- No `release-next` branch was changed. Release promotion remains outside this
  report and requires separate explicit approval.
