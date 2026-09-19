# Product Authoring P5 Media Staging — Implementation

## Problem statement

Resumable product drafts needed durable media ownership without creating live
product image records before administrator review and finalization.

## Confirmed facts

- ProductManagement now owns a `product_draft_media` child table and model.
- Uploads use the existing product-image disk under a draft-scoped media path.
- The upload and delete routes use the existing draft update policy and
  optimistic draft version boundary.
- The media step payload records staged UUIDs, while review validation reads
  active staged media first.
- Abandon and explicit delete remove staged files and soft-delete their rows.
- Vendor Zod, route, server-action, and `useProductDraft` contracts consume the
  new upload/delete response without changing the aggregate product mutation.

## Assumptions

The existing product image service remains the future finalizer's authority for
creating live `Image` and `imageables` records. This slice does not publish,
approve, or commit a product.

## Root cause analysis

The previous draft boundary persisted only scalar step JSON and had no media
cleanup owner. Directly reusing the live image service would have violated the
private-draft boundary.

## Affected modules

- Backend ProductManagement draft media model, migration, request, service,
  controller, routes, and feature tests.
- Vendor product draft schema, route map, actions, hook, and fallback shape.
- Brain P5 reports; the reconciled source plan remains authoritative.

## Solution strategy

Stage each validated image as a draft-owned file plus metadata row. Maintain
staged UUIDs in the media step payload, expose metadata in draft responses, and
remove both row and file through explicit delete or abandon. Keep finalizer and
publication work separate.

## Side effects

Draft media consumes temporary product-image disk space until deletion,
abandonment, expiry cleanup, or a future finalizer copies it into live product
media. No live product or image relation is mutated here.

## Verification steps

See the paired verification report for focused tests, full ProductManagement
regression, static checks, Browser limitation, and residue audit.
