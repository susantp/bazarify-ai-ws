# Product Authoring P5 Review Finalizer — Implementation

## Scope

This slice completes the backend approval boundary for resumable product
drafts. It preserves the reusable administrator ticket boundary and existing
product strategy ownership. It does not add a publication action, vendor UI,
or a standalone state-machine framework.

## Changes

- `ProductDraftAdminReviewRequest` now accepts the `approved` review state.
- `ProductDraftController::adminReview()` maps a stale edit revision to the
  existing response envelope with HTTP 409.
- `ProductDraftService::recordAdminReview()` performs approval and finalization
  in the same transaction as the ticket transition and optional comment.
- The finalizer validates the captured setup, category-details, options, and
  media payload, resolves the captured authoring profile, and delegates create
  or edit persistence to the registered `ProductPersistenceStrategy`.
- Approved creates produce a `PENDING` product. Approved edits update the
  target product and force it to `PENDING`; publication remains a separate
  authorized operation.
- Draft-owned staged product media is copied through the existing strategy/
  image boundary and is deleted only after the live projection succeeds.
  Staged rows and files therefore do not remain after a successful commit.
- Edit drafts capture the target product update timestamp when they start.
  Approval rejects a changed target with a typed conflict exception, leaving
  the review ticket and draft state unchanged for a later retry or rebase.
- The committed draft records its committed product UUID and completion time
  in existing metadata and advances to the `committed` status.

## Deliberate boundaries

The implementation is backend-only. Variant-media finalization, vendor review
controls, separate publication, and broader admin workflow types remain later
bounded slices. No existing direct create/edit mutation path is changed.
