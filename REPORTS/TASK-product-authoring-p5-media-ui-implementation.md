# P5 media UI wiring implementation

## Scope

This slice connects the existing vendor draft media hook to the already
staged-media backend contract. The legacy aggregate `ImageUploader` path
remains the default for non-draft create/edit rendering.

## Changes

- `ImageUploader` accepts an optional draft adapter. Draft uploads call the
  existing `useProductDraft.uploadMedia` callback sequentially and render the
  returned staged media metadata with draft delete actions.
- `ProductAuthoringStepContent` threads staged media and callbacks into the
  media section. A resumed draft media step can render from the draft payload
  even when the older category context has not rehydrated yet.
- `ProductAuthoringDraftForm` supplies stable upload/delete callbacks from the
  existing draft controller. No backend, database, finalizer, or publication
  code changed.

## Behavior boundary

Staged media shows filename, size, status, and removal affordance. It does not
pretend that a staged file is a live product image; finalizer projection into
live product media remains a later slice. Existing aggregate create/edit
callers retain local previews and their current save behavior.

## Verification outcome

TypeScript, touched-file ESLint, Prettier, `git diff --check`, and the vendor
production build passed. The in-app Browser check used the seeded ready-vendor
persona, advanced a temporary draft through setup, category details, and
options to Images and media, staged `public/scooter.png`, and confirmed the
staged filename, size, and status. A fresh tab resumed the same draft at step
4 with the staged row and `Draft resumed`; browser console warnings and errors
were empty. The temporary draft was abandoned after verification, and the
backend confirmed status `abandoned`, zero media rows, no media directory, and
no remaining files. No live product or image row was created.
