# Problem Statement
Define the internal identity contract and the exact first endpoint set for the first Spring Boot migration slice.

## Confirmed Facts
- Spring Security can read bearer tokens from a custom header and validate custom JWTs.
- Current vendor product-management reads are all server-side and authenticated.
- Current product policy decisions depend on actor role plus store ownership context.

## Assumptions
- The migration should optimize for parity and reversibility over elegance in the first slice.
- Spring will initially use servlet-style Spring MVC with virtual threads enabled later, not WebFlux-first reactive design.

## Root Cause Analysis
- The first slice fails if Spring cannot independently answer:
  - who is the actor?
  - what roles/permissions do they carry?
  - what store scope applies?
  - should this request be routed to Spring at all?

## Affected Modules
- Same local modules listed in the analysis report.

## Solution Strategy
- Internal identity contract
  - Use one short-lived signed JWT in a trusted internal header.
  - Recommended header: `X-Bazzarify-Internal-Auth: Bearer <jwt>`
  - Spring validates signature, issuer, audience, issued-at, expiry, and required claims.
  - Spring only accepts the header from trusted internal traffic paths; browsers must never mint or supply it directly.
- Recommended claims
  - `sub`: canonical user UUID
  - `jti`: unique request/auth assertion id
  - `iss`: current trusted issuer (`vendor-bff` or `laravel-auth-bridge`)
  - `aud`: `bazarify-vendor-spring`
  - `iat`, `exp`: short TTL, recommended 60-120 seconds
  - `roles`: array of role names
  - `permissions`: optional compact permission list for admin cases
  - `store_uuid`: nullable but required for vendor-scoped product routes
  - `user_type`: `vendor` | `admin` | `super_admin`
  - `source_token_ref`: optional opaque trace value only, not the raw Laravel token
  - `trace_id`: request correlation id
- First Spring endpoint slice
  - `GET /product-management/products`
  - `GET /product-management/products/{uuid}`
  - `GET /product-management/products/{uuid}/edit`
  - `GET /product-management/categories/assigned`
  - `GET /product-management/categories/{uuid}/view-parent-recursive`
  - `GET /product-management/categories/{uuid}/specifications`
- Explicitly defer from first slice
  - product create/update/delete
  - category create/update
  - image upload/delete
  - imports, validation, processing, rows
  - attributes/specifications global admin CRUD

## Side Effects
- The first slice will be rich enough to prove routing, auth translation, policy parity, and edit bootstrap shape without touching destructive flows.
- Spring services will still need DB access to current tables and relations for parity.

## Verification Steps
- Future implementation slice must verify:
  - JWT signature/claim validation
  - route-level access control
  - vendor store scoping equivalence
  - response envelope equivalence
  - exact payload shape for `products/{uuid}/edit`
  - rollback routing to Laravel
