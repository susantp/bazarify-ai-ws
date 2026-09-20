# Product Authoring P5 Media UI — Analysis

## Problem statement

The backend draft-owned media contract and vendor draft hook exist, but the
draft shell still renders the legacy `ImageUploader` path. A file selected in
the media step therefore remains local UI state and can still flow toward the
live aggregate image mutation instead of surviving a draft save/resume.

## Confirmed facts

- Backend commit `bfbc890` exposes draft-scoped multipart upload/delete routes
  and returns staged media metadata without creating live image rows.
- Vendor commit `21f30e8` exposes `uploadMedia` and `removeMedia` through
  `useProductDraft`, but `ProductAuthoringStepContent` does not consume them.
- `ImageUploader` already owns file validation, previews, count limits, and
  remove affordances; the smallest safe change is to add optional staged-media
  callbacks and preserve the existing aggregate path by default.
- The draft shell has the authoritative draft UUID/version and can pass staged
  media state into the media step without changing the legacy create/edit form.

## Assumptions

- The first UI slice stages one product image at a time through the draft hook;
  variant image/finalizer copy remains outside this slice.
- Draft media metadata does not expose a public URL, so resumed staged media
  will show metadata/status until the finalizer provides a serving projection.
- Existing create/edit aggregate behavior remains unchanged when the draft
  shell is not active.

## Root cause analysis

The reusable media renderer was extracted before the draft controller existed.
Its callback accepts a `File[]` batch for the legacy aggregate mutation, while
the draft API requires one file plus the draft optimistic version. The missing
adapter is at the UI/state boundary, not in the backend contract.

## Affected modules

- Vendor product authoring step renderer and image uploader.
- Vendor draft shell/controller consumer.
- Brain implementation and verification reports for this bounded slice.

## Solution strategy

Add an optional staged-media adapter to `ImageUploader` and
`ProductAuthoringStepContent`. In draft mode, each validated file is uploaded
through `useProductDraft.uploadMedia`, the returned draft replaces local state,
and staged UUIDs are removed through `removeMedia`. Keep the legacy callbacks
as the default path for aggregate create/edit. Show staged metadata/status in
the draft media step and leave finalizer/publication behavior untouched.

## Side effects

- Browser verification will create and abandon one ready-vendor draft fixture.
- No live product image or product record should be created by this slice.
- A staged file is temporary and must be removed by explicit delete or draft
  abandon; finalizer cleanup remains a later slice.

## Verification steps

- Vendor TypeScript, touched-file ESLint, Prettier, production build, and diff
  checks.
- In-app Browser with the seeded ready-vendor persona: open media step, upload
  a temporary image, confirm staged state, remove it, and abandon the draft.
- Backend focused media tests remain the producer evidence; no backend code is
  expected in this UI-only slice.
