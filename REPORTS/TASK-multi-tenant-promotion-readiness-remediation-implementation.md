# Multi-tenant promotion-readiness remediation implementation

## Approved release promotion (2026-09-27)

After R5 closure, both application story refs were re-fetched and checked
against their local/tracking/live refs. Backend story
`ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e` was merged **locally** with
`--no-ff` from backend `release-next` at
`108104180a83595ad1fdc7888717fedf1038b3a0`, producing release merge
`6a1112930005c339f6db21425abab15b2791c7b9`. Vendor story
`bba23242f1807a9c99724758604e7834d136ecbd` was merged **locally** with
`--no-ff` from vendor `release-next` at
`84a2ffccd8181cf5155acebcf36f518407f514dd`, producing release merge
`145883157e4de78ae1d55e1e78de64e829df612b`. Each destination branch was
tested, pushed from its local checkout and ref-reconciled. No remote refspec
substitution was used.

## R5 proof-integrity closure (2026-09-27)

Backend feature `0a7fb0ccb2ac54ea164377faff6abfee57f7f5cf` repairs only
`Modules/Vendor/tests/Feature/StoreCreationTransactionalOnboardingTest.php`.
The denial test reads Spatie's configured model morph key and the user's
actual morph type, asserts the two tenant role assignments exist, then
compares exact persisted role, tenant, domain, membership, store, category and
onboarding snapshots after each missing, foreign, inactive and host-mismatched
request. Onboarding's initial pending status is read from storage rather than
from the original model object. The review also extended Luna's initial
tenant-ID-only snapshot to tenant and domain rows.

After the approved Verification Gate, the feature was merged **locally** with
`--no-ff` into backend `multi-tenant/main` at
`ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`, then the destination branch
was pushed. Local, tracking and live story refs match; the feature commit is
an ancestor. Vendor source is unchanged. Neither `release-next` changed.

The sections below preserve the earlier R1–R4 delivery history.

## Problem statement

Close the pre-promotion gaps recorded in the remediation plan without changing
the accepted tenant architecture or promoting application story branches to
`release-next`.

## Confirmed facts

- Backend R1 prevents an authenticated actor from provisioning a different
  route-bound user's store. The existing route is retained, and equality is
  enforced before mutation.
- Vendor R2 centralizes whole-order management, cross-store product import
  management and platform store-onboarding settings in the existing
  `WorkspaceCapabilities` contract.
- Backend story `multi-tenant/main` is at merge
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`; its R1 feature commit is
  `3053fd1cf7716936cf229914e70cd37184ba6484`.
- Vendor story `multi-tenant/main` is at merge
  `bba23242f1807a9c99724758604e7834d136ecbd`; its R2 feature commit is
  `cefcd06c404501e0639af946008a5d803f888c74`.

## Assumptions

- Existing platform/tenant capability rules and backend policies are
  authoritative. R2 only centralizes the existing presentation decisions.
- Public buyer payload and raw-ticket permissions remain unchanged; R3 adds
  explicit proof for those boundaries.

## Root cause analysis

Pre-promotion verification did not map every accepted requirement to the
responsible code path and an explicit negative assertion. R1 addressed an
identity mismatch in store creation; R2 completed the role-check conversion in
vendor operations. At that checkpoint, R3 and R4 remained necessary before
promotion readiness could be claimed.

## Affected modules

- Backend Vendor store setup request/controller and transactional onboarding
  feature tests.
- Vendor workspace capability domain, order/import/onboarding pages and
  workspace selection affordances.
- Brain remediation plan, active context and paired execution reports.

## Solution strategy

- Retain store creation's route contract, but require authenticated actor and
  bound target to be the same vendor; use that actor consistently in request
  validation and controller locking.
- Replace page-level role checks with the existing capability function and
  reuse the workspace domain's platform administrator predicate.
- Keep public API authority in backend policies; add boundary proofs in R3.

## Side effects

- No schema, API response, invitation flow or backend authorization policy was
  changed by R2.
- No backend or vendor `release-next` ref was changed.
- R2's stricter unused-locals scan reports existing diagnostics in untouched
  editor and order-management files; no R2-touched file appeared in those
  diagnostics.

## Implementation checkpoint

- R1 feature commit `3053fd1` was locally merged with `--no-ff` into backend
  `multi-tenant/main` at `820b33e` and pushed. The user authorized this merge
  after its verification gate.
- R2 feature commit `cefcd06` was locally merged with `--no-ff` into vendor
  `multi-tenant/main` at `bba2324` and pushed. Local, tracking and live refs
  match, and the feature commit is an ancestor of the story tip.
- R3 feature commit `37fdf1c64583f7f72764c0b9b5bb11dd1b472512` was locally
  merged with `--no-ff` into backend `multi-tenant/main` at
  `e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f` and pushed. Local, tracking and
  live refs match; the feature commit is an ancestor and the backend worktree
  is clean. R3 changes only tests: public buyer payloads retain their store
  identity while omitting tenant/staff projections, and raw tickets remain
  inaccessible and unmodified by vendor and tenant staff.
- During R4, Consumer image feature `4d3eb129055319f5ae234fd9b31dd95b8456df2c`
  was approved and locally merged with `--no-ff` into Consumer `release-next`
  at `3b063529efc8b312edab2bdb02f99bae8fc2db8e`, then pushed. Local,
  tracking and live refs match, and the source feature is an ancestor. The
  merged Consumer tests, typecheck, production build and ARM image build
  passed; lint reported 0 errors and 29 warnings.
- During R4, infra feature `ebff74445bfdda4619d41e1fb5bde2117a360d1d` was
  separately approved, locally merged with `--no-ff` into `bazzarify-config`
  at `7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96`, and pushed. Local, tracking
  and live refs match; the feature is an ancestor. Production and development
  Compose configurations pass, the build helper passes shell syntax, and the
  merged ARM Nginx image builds successfully. No services were restarted.
  Existing untracked infra operator files remain untouched.
- R4's requirement-to-evidence matrix and full story-diff residue scan are
  recorded in the paired verification report. Backend and vendor
  story-to-`release-next` promotions remain separate approval gates.

## R4 closure — selected-tenant store setup

- Backend feature commit `82ff9a63ccfe20920ab45ea35979e6a0de3502c3` changes
  the existing provisioning boundary to receive the resolved tenant context.
  Store setup locks and rechecks that exact active membership and tenant; a
  true first-store flow remains gated by the middleware scope and a locked
  no-membership check. Store ownership, role, category and denial rules are
  preserved.
- `TenantProvisioningTest` and `StoreCreationTransactionalOnboardingTest`
  cover selected-tenant creation for a vendor with multiple active
  memberships, missing/foreign/inactive/mismatched context denials without
  mutation, existing-store cross-tenant retries, solo bootstrap, accepted
  invite setup, category grants and transaction rollback.
- The feature was locally merged with `--no-ff` into backend
  `multi-tenant/main` at `716a1adecab22b7c729704352093e8eddbd7726f` and pushed
  from that destination branch. Local, tracking and live story refs match;
  the feature is an ancestor and the worktree is clean. Neither backend nor
  vendor `release-next` changed.
- In-app Browser completion, backend test/PHPStan/Pint/Octane results and
  fixture residue counts are recorded in the paired verification report.
