# Product Authoring P5 Review Finalizer — Analysis

## Problem statement

Administrator review tickets can currently move a submitted draft into review
or request changes, but an approved ticket has no finalizer. The draft can be
reviewed without ever becoming a catalog product, and staged media has no
approved path into live product media.

## Confirmed facts

- `ProductDraftService::recordAdminReview()` transitions the reusable product
  review ticket and records comments, but the request contract excludes
  `approved` and no finalizer is called.
- Existing product persistence is owned by the registered product strategy;
  retail and wholesale strategies already create/update products, variants,
  specifications, and categories through one boundary.
- Staged media is stored under the draft-owned product image disk namespace and
  is represented by `product_draft_media`; no live `Image` rows are created at
  upload time.
- `ProductStatus::PENDING` exists for a non-public catalog product, while
  publication is a separate product-status action.
- Edit drafts already carry a target product UUID. The draft metadata column is
  available for an immutable target-update snapshot without a new table.

## Assumptions

- Approval is the commit point for both create and edit drafts. A create draft
  creates a new product; an edit draft updates its target only after approval.
- A target product changed after an edit draft started must block approval and
  leave both the ticket and draft unchanged for an explicit retry/rebase path.
- Product-level staged media is copied through the existing image service; the
  variant-media/finalizer expansion remains a later bounded slice.
- The existing ticket boundary remains the workflow authority; no standalone
  state-machine framework is introduced.

## Root cause analysis

The review ticket and draft status projection were implemented before the
approved transition had a domain-owned commit operation. The persistence
strategies and staged-media contract exist independently, but no transaction
joins them at approval time.

## Affected modules

- Backend `ProductDraftService`, approval request/controller boundary, and
  draft-start metadata capture.
- Product-management feature tests for approved create/edit behavior,
  optimistic conflict, staged-media projection, and cleanup.
- Brain implementation and verification reports for this bounded slice.

## Solution strategy

Add a finalizer inside `ProductDraftService` that validates the captured draft
payload, resolves the captured authoring profile, persists through the existing
product strategy, copies staged product media, removes staged rows/files, and
marks the draft `committed` in one database transaction. Extend admin review
to accept `approved`; transition the ticket and invoke the finalizer together
so a failure rolls back the approval. Capture the target product's update
timestamp when an edit draft starts and reject stale approval with a conflict.

## Side effects

- Approved create drafts produce a `PENDING` product; approved edit drafts
  update the target to `PENDING` and keep publication separate.
- Staged media is removed only after the live image projection succeeds.
- No vendor code, publication endpoint, or ticket-search behavior changes in
  this slice.

## Verification steps

- Focused backend approval/finalizer tests for create, edit, staged-media
  cleanup, stale edit conflict, and failed approval rollback.
- Product-management regression suite, containerized Pint, targeted PHPStan,
  route listing, and `git diff --check`.
- Browser verification of the existing admin ticket contract remains a later
  vendor slice; this backend slice must prove the response envelope and
  persisted status/product side effects directly.
