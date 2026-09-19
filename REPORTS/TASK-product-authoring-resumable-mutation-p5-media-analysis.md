# Product Authoring P5 Media Staging — Analysis

## Problem statement

The resumable draft workflow has a media step, but uploaded files are not yet
persisted independently of the step JSON. The existing image service creates
live `Image` and `imageables` records immediately, which would publish draft
media before review and finalization.

## Confirmed facts

- `ProductDraftService::review()` validates `media.images` from the media step
  payload and creates the reusable administrator review ticket.
- `ImageService::handleImages()` writes permanent product-image files and live
  image relations; it is not safe for draft staging.
- ProductManagement owns module migrations and the `product-images` disk.
- Draft authorization is already enforced by `ProductDraftPolicy` and the
  controller's `update` authorization.

## Assumptions

- Staged media can use the existing public product-image disk under a draft
  namespace; no live `Image` or `Imageable` rows are created until a future
  finalizer slice.
- The first media contract stores original metadata and a stable staged UUID;
  variant-specific media and finalizer copying remain follow-up work.

## Root cause analysis

The draft workflow was implemented around scalar step payloads first. It has no
draft-media aggregate, upload/delete transport, or cleanup boundary, so a UI
file selection cannot survive a reload without either losing the file or
misusing the live image service.

## Affected modules

- Backend ProductManagement draft model, migration, service, controller, route,
  request, and focused feature tests.
- Brain report and active checkpoint after verification.
- Vendor contract audit; UI upload wiring remains the next consumer slice if
  the backend boundary verifies cleanly.

## Solution strategy

Add a `ProductDraftMedia` child table/model owned by a draft. Upload stores the
file under `drafts/{draft_uuid}/media`, records metadata and checksum, and
returns the staged identity. Delete and abandon remove only staged files and
rows. Draft serialization exposes staged media, and review validation reads the
staged media identity without creating live image relations.

## Side effects

Staged files are temporary public-disk objects until cleanup or finalization.
The future finalizer must copy them into the canonical product-image structure
inside its transaction/compensation boundary; this slice deliberately does not
publish or mutate products.

## Verification steps

- Focused upload, ownership, delete, abandon-cleanup, and review coverage.
- Containerized Pint, PHPStan, syntax, and relevant ProductManagement tests.
- Vendor producer/consumer contract audit and existing static checks.
- In-app Browser read-only draft route smoke after the API boundary is wired.
- Residue audit before the Verification Gate.
