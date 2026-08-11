# Brain architecture tightening implementation

## Problem statement

The new brain architecture was structurally sound but had three consistency issues: `AGENTS.md` duplicated a sibling absolute path, `RECONCILIATION/LAST_SCAN.md` described a different checkout and incorrectly marked reachable siblings unverified, and its framework claims were not refreshed from live manifests.

## Confirmed facts

- `CORE/SOURCE_OF_TRUTH.md` is the intended sole authority for sibling paths, remotes, and roles.
- All five configured sibling roots are reachable and resolve to independent git roots on this machine.
- The brain checkout is clean before implementation.
- Current live manifests confirm the framework versions recorded in the updated reconciliation scan.

## Assumptions

- Historical reports may retain retired paths because they are evidence records; this slice does not rewrite immutable history or bulk-archive reports.
- The reconciliation scan should record observed status without duplicating the canonical sibling path table.

## Root cause analysis

The architecture migration preserved compatibility redirects and historical reports, but the bootstrap text and reconciliation snapshot were not fully reconciled with the new authorship-home rule and current machine identity.

## Affected modules

- `AGENTS.md` — bootstrap layout pointer.
- `RECONCILIATION/LAST_SCAN.md` — current brain and sibling verification snapshot.

## Solution strategy

Remove the duplicated absolute path from `AGENTS.md`; refresh the reconciliation snapshot to the current checkout; report sibling reachability and live framework observations without creating a second path authority.

## Side effects

No sibling application code, contracts, or runtime behavior are changed. Historical report references remain untouched.

## Verification steps

- Confirm the working tree and branch state.
- Confirm redirects point to the new authorities.
- Search active brain guidance for retired authority paths.
- Confirm all sibling roots resolve as git roots and framework versions match manifests.
