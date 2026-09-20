# Product Authoring P5 Media UI — Verification

## Scope

This verification covers the vendor-only adapter that connects the existing
draft media controller to the media step. The legacy aggregate create/edit
path, backend draft media contract, finalizer, review, and publication were
not changed.

The vendor implementation is committed and pushed as `821723e` on
`codex/product-authoring-resumable-mutation-p2`.

## Automated checks

- `bunx tsc --noEmit --incremental false` passed.
- Touched-file ESLint passed with no errors or warnings.
- Prettier check passed for all three touched files.
- `git diff --check` passed.
- `bun run build` passed and generated the Next.js route list.
- The residue audit found no new TODO/FIXME, placeholder route, or stub in
  the touched files. The strict unused-locals scan reported only unrelated
  pre-existing diagnostics in editor/core files; none were in the touched
  authoring files. `TProductDraftMedia` has consumers outside its declaring
  schema file.

## In-app Browser verification

The declared vendor package script was started on port 3001 after recovering
the local runtime: Docker/Compose services were brought up, the approved
loopback host mapping was present, and the Browser was switched to the seeded
ready-vendor persona. The canonical host tabs retained a stale connection
error interstitial, so the same in-app Browser binding used a fresh
`localhost:3001` tab for the actual flow.

The flow created a temporary draft, entered setup values and a category,
saved through category details and options, and reached Images and media. The
Browser uploaded `public/scooter.png`; the UI showed the publication note,
filename, size, and `staged` status. A fresh tab resumed the exact draft at
step 4, showed `Draft resumed`, retained the setup summary, and rendered the
staged media row. Browser console logs were empty.

## Cleanup and side effects

The temporary draft UUID
`01a0bf0d-6378-7329-a3dc-c3a4a553eb4c` was abandoned after verification. The
backend check returned status `abandoned`, current step `media`, zero
`product_draft_media` rows, no draft media directory, and no files. No live
product or live image record was created. The vendor process was stopped after
the Browser check; no backend or database source files changed in this slice.

## Scope boundary

The staged-media UI is now wired and resumable. Finalizer projection into live
product media, complete review integration, private edit revision commit, and
separate publication remain the next bounded slice. Approval must remain
non-public until publication is implemented as its own action.
