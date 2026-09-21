# Product Authoring P5 Edit and Publication UI — Analysis

## Problem statement

The P5 backend publication boundary was complete, but direct edit approval had
no regression covering the full private-revision path and administrators had
no vendor surface to publish an approved product.

## Confirmed facts

- Approval must commit create and edit drafts as non-public `PENDING`.
- Publication is a separate administrator-only `PENDING -> ACTIVE` action.
- The existing generic status transition cannot bypass that action.
- Active vendor drafts are listed by the backend and carry the saved current
  step, target product, and step payloads used for resume.

## Solution strategy

Keep the backend authority unchanged. Add a direct edit finalization test that
asserts identity preservation, edited values, pending visibility, and active
draft index resume. Add a small admin-only publication action and view control
that consumes the existing endpoint; non-admin users must not see Publish.

## Scope boundary

No standalone state-machine framework, new lifecycle, or consumer/mobile
contract change is introduced.
