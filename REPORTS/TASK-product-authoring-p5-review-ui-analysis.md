# Product Authoring P5 Review UI — Analysis

## Problem

The admin review detail screen displayed an Approved status, but every status
change used the generic admin-ticket endpoint. Product-review approval must
call the product-draft review endpoint so approval invokes finalization and
keeps ticket, draft, product, and staged media behavior in one backend
transaction.

## Confirmed facts

- The reusable ticket endpoint is correct for generic ticket metadata and
  priority updates.
- Product-draft review transitions are owned by
  `PATCH /product-management/product-drafts/{draft}/review`.
- The vendor ProductDraft schema did not accept the backend's approved review
  state or a null reviewer when an approval has no comment.
- The in-app Browser already has an admin review queue/detail surface and the
  local verification persona can access it.

## Scope decision

Keep the reusable ticket boundary. Route product-review status transitions
through the draft review action, retain the generic ticket action for priority
and non-product ticket updates, and leave comments as the existing ticket
activity operation. No publication behavior is added in this slice.
