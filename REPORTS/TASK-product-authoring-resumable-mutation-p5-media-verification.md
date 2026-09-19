# Product Authoring P5 Media Staging — Verification

## Problem statement

Verify the draft-owned media boundary and its vendor contract consumer after
resuming the interrupted P5 implementation.

## Confirmed facts

- Backend focused `ProductDraftControllerTest`: 7 tests / 57 assertions.
- Full ProductManagement suite: 159 tests / 689 assertions.
- Changed backend application PHPStan: no errors.
- Changed backend Pint: pass; Octane workers reloaded.
- Vendor TypeScript, ESLint, Prettier, diff check, and production build pass.
- Route listing includes the POST/DELETE draft-media endpoints.
- Multipart upload tests prove no live `Image` rows are created; delete and
  abandon remove staged files and soft-deleted metadata rows.
- The media step payload retains staged UUIDs and removes them on delete.

## Assumptions

The browser smoke is read-only and should inspect the existing draft surface;
upload mutation is covered by backend tests and was not attempted in Browser.

## Root cause analysis

The in-app Browser could not reach the locally started vendor server and
returned `ERR_CONNECTION_REFUSED` for both the canonical vendor host and local
loopback URL. No browser mutation or fixture was created.

## Affected modules

Backend ProductManagement and vendor product draft contract files listed by
`git diff`; Brain P5 implementation/verification reports.

## Solution strategy

Treat the backend tests and static checks as the evidence for this API boundary,
record the Browser environment limitation, and keep finalizer/publication work
as the next bounded slice.

## Side effects

- The vendor dev server was started through the declared `dev` script for the
  smoke attempt; no application data was submitted.
- PHPStan still reports two pre-existing diagnostics when run against the
  touched test file: an always-true enum assertion and an undefined dynamic
  `owner_user_uuid` property. The changed application files are clean.
- Media upload UI wiring into the aggregate renderer and the finalizer copy
  into live images remain outside this verified slice.

## Verification steps

Residue audit completed for the touched paths:

- New vendor actions are consumed by `useProductDraft`.
- New routes/requests/models have controller/service consumers.
- No session-authored TODO/FIXME, placeholder route, alias, or stub was added.
- Implementation and verification reports are paired.

## Browser recovery addendum (2026-09-19)

The earlier connection-refusal note is superseded by a successful retry. The
canonical hostname was absent from `/etc/hosts`; the approved loopback mapping
was restored, the vendor package-script server was restarted, and the Browser
was switched from the admin/no-store session to the seeded ready-vendor
persona. In a fresh in-app Browser tab at
`http://vendor.larashops.local:3001/products/create`:

- a uniquely named temporary draft was created from Setup with
  `Verification Electronics`;
- `Save and continue` advanced to Category details and showed `1 completed / 4
  remaining` plus the saved product/category summary;
- a separate fresh tab reopened the same route at Category details with the
  exact summary and `Draft resumed`;
- the draft was abandoned through the backend cleanup boundary and a final
  reload showed an empty Setup step with no resume card;
- Browser console warnings and errors were empty.

The first failed attempt used the admin/no-store persona and therefore could
not create a store-owned draft; it was absent on cleanup. This is a fixture
and runtime recovery issue, not a media-contract failure. Upload UI wiring
into the aggregate renderer and finalizer/publication remain outside this
slice.
