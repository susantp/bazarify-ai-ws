# Multi-tenant Slice C implementation

## Problem statement

Connect selected tenant identity to backend authorization and vendor session transport as one coordinated slice, before converting product/order resources.

## Confirmed facts

- Slice B story bases were backend `b6ff49b64f5a1ebd7163eaec63615b284e9a6223` and vendor `84a2ffccd8181cf5155acebcf36f518407f514dd`.
- Backend feature `codex/multi-tenant-slice-c-backend` is `5efce03278837a7fa78056fd1555b83ebdf7165d`; vendor feature `codex/multi-tenant-slice-c-vendor` is `7d3ade4c14667cb3667fad9b1aa52cbeaeeaac30`.
- The merged story commits are backend `b710b7b62a552f30119ed5a577264ae6fa69ec5a` and vendor `01576b78993beea4eee86c35348e5e7a7fa9704e`.

## Assumptions and root cause analysis

- Membership, not a Spatie role pivot or selected header, is the proof of tenant access.
- Vendor requires selected workspace transport, while backend remains the authority that validates membership and store scope on each tenant request.
- Slice C was not deployable safely as backend-only or vendor-only work; selected context and role scope moved together.

## Affected modules

- Backend Tenancy context resolver, middleware, membership/workspace endpoints, platform authority and tenant access services; auth, vendor, product, order, dashboard and route middleware boundaries/tests.
- Vendor auth user schema/session, workspace actions and selector, tenant request header, workspace routes, store guard and sidebar navigation.
- Consumer/mobile were audited for this contract and did not require tenant-selection changes; buyer requests retain public marketplace context.

## Solution strategy

- Resolve one explicit tenant per tenant request from the server-forwarded `X-Bazarify-Tenant` selection, then validate active membership and any selected store before authorization or binding.
- Keep platform requests on the reserved permission scope and buyer requests in marketplace context; a tenant header cannot grant platform authority.
- Return membership and authorized-store choices to vendor, store selected tenant in server session, and send the header only on tenant requests.
- Preserve separate roles for one user across two tenants and clear permission context/relations across requests and jobs.

## Side effects

- Replaced the single-store vendor session projection with tenant memberships, selected workspace and authorized stores; no compatibility alias remains.
- Added coordinated route/context enforcement and workspace selection. Infra and tenant subdomain routing remain deferred to Slice F.
- No `release-next` branch was changed.

## Implementation checkpoint

- Backend feature `5efce03278837a7fa78056fd1555b83ebdf7165d` merged locally with `--no-ff` and pushed as backend story `b710b7b62a552f30119ed5a577264ae6fa69ec5a`.
- Vendor feature `7d3ade4c14667cb3667fad9b1aa52cbeaeeaac30` merged locally with `--no-ff` and pushed as vendor story `01576b78993beea4eee86c35348e5e7a7fa9704e`.
- Local, tracking and live story refs match; both worktrees are clean. Next is Slice D1, as defined by `TASK-multi-tenant-architecture-plan.md`.
