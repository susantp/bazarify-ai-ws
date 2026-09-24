# Mobile design-system remaining-slices plan — after Slice 116

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

Slice 116 completed visible empty/error feedback for vendor product grids. The
continuation checkpoint then identified four bounded gaps in vendor, home, and
search query surfaces. This plan sequences those fixes and a final story audit.
Implementation is deferred until the user resumes the work.

## Confirmed facts

- The current story checkpoint is `mobile-design-system/main` at `6b075b3`;
  mobile `release-next` is `8737b32` and is outside this story cycle.
- `components/vendor/VendorBanner.tsx` owns the store query and currently reads
  only `data` and `isLoading`; the query also exposes `isError` and `refetch`.
- `modules/vendor/components/VendorCategories.tsx` renders `error.message`
  directly and has no success-empty presentation.
- `components/home/cards/JustForYou.tsx` uses `randomUUID()` when a product
  UUID is missing and adds a positional child key; it supplies no explicit
  empty/error feedback.
- `app/(public)/(tabs)/search/[query].tsx` displays a route-level generic error,
  passes no list empty/error component, and adds a positional product-card key.
- Slice 116 added optional `listErrorComponent` delegation to
  `modules/core/components/InfiniteProductGrid.tsx` and established the owned
  vendor product-grid feedback composition. Query hooks already expose
  `refetch` for retry.
- The shared fetch boundary logs `[fetch-boundary]` and captures failures in
  Sentry. The follow-up UI slices must reuse it and must not add duplicate
  transport diagnostics.

## Roadmap and boundaries

The work remains on the mobile design-system story. Each implementation slice
must start from the latest `mobile-design-system/main`, use a feature branch,
pass its verification gate, then merge and push to the story. Do not promote to
`release-next` without separate explicit approval.

### Slice 117 — vendor banner query feedback

Show the owned `ErrorState` with retry when the initial store query fails and no
cached store data exists. Retry calls the existing `refetch`. If a background
refresh fails while usable cached data remains, keep the current banner visible.
Preserve successful rendering, query keys, API shape, and follow/chat behavior.

Acceptance: focused tests cover initial error, retry/recovery, normal success,
and stale cached data after refresh failure.

### Slice 118 — vendor category query feedback

Replace raw `error.message` rendering with the shared owned error feedback and
retry through the existing categories query. Show the shared empty state after
a successful query with no categories. Keep category navigation and the
existing category card layout unchanged.

Acceptance: tests cover loading, failed query without leaking raw transport
messages, retry, successful empty response, populated response, and category
navigation callback.

Runtime finding (2026-09-24): the local Consumer BFF checkout has no
`/api/v1/consumers/vendors/{vendorUuid}/categories` route, and the mobile
request returns 404. Slice 118 preserves its planned mobile-only boundary and
does not claim live vendor-category success. Reconcile this Consumer
integration dependency separately before claiming the complete vendor
categories journey works through the local stack.

### Slice 119 — home recommendations identity and feedback

Reuse `InfiniteProductGrid` and the owned feedback composition for Just For You.
Retry with the existing query's `refetch`; provide recommendation-specific
empty/error copy. Remove render-time random identity and positional child keys.
Use the stable product UUID as collection identity; if the response can contain
rows without one, establish the safe row-handling rule from the current schema
and report evidence in the slice plan before implementation. Preserve home
layout and pagination behavior.

Acceptance: focused tests prove error retry, empty results, populated product
rendering, and stable identity across rerenders. No UUID is generated during
render.

### Slice 120 — search result feedback and identity

Move search result empty/error presentation into the owned list feedback
composition; retry with the existing search query's `refetch`. Remove the
positional product-card key and preserve stable product UUID identity. Preserve
the search route, active filters, filter count, query text, pagination, and
filter-sheet state when showing/retrying feedback. Keep transport details out of
user-visible copy.

Acceptance: focused tests cover failed query/retry, successful empty results,
populated results with stable keys, and unchanged filter interactions.

### Slice 121 — design-system continuation closeout

Run a read-only, route-mapped reconciliation against the accepted mobile audit
and all implementation/verification reports through Slice 120. Confirm the
owned feedback components have no duplicate caller-specific primitives, list
identity is domain-stable on migrated product lists, no new NativeWind/Tailwind
or `className` residue exists, the story has no uncommitted changes, and the
feature/story refs and reports are paired. Recheck the audit's explicit
ownership and cross-platform requirements against the current implementation
and record any existing, out-of-scope finding separately rather than silently
expanding this feedback sequence.

Acceptance: zero unresolved items inside Slices 117–120; all reports and
feature/story history are reconciled; all story checks pass; no promotion to
`release-next` is implied. If the audit finds a new in-scope behavior gap, do
not claim closeout: record a separately bounded plan before implementation.

## Shared verification and delivery

For Slices 117–120, use Bun and scripts declared by the mobile repository:
focused Jest, TypeScript, lint, Prettier, and `git diff --check`. Run the
existing Android/iOS app through its already-running development server and
verify the changed surface in the in-app/native UI when available; do not spawn
a duplicate runtime. Follow mobile buyer verification through the native app,
not Expo web. Reuse existing runtime and scripts; investigate and repair
verification failures within the slice scope instead of recording them as
unresolved excuses.

At each slice gate, record touched files, checks, runtime evidence and boundary,
then follow Brain's verification and residue rules before commit and merge.
The user has explicitly approved committing, pushing, and merging each slice
after verification. Update the story checkpoint after each merge. Stop after
Slice 121.

## Completed Slice 120 — search result feedback and identity

Implementation and verification reports are paired at:

- `REPORTS/TASK-mobile-design-system-slice120-search-feedback-implementation.md`
- `REPORTS/TASK-mobile-design-system-slice120-search-feedback-verification.md`

The search route now uses the owned empty/error states through
`InfiniteProductGrid`, retries through the existing query's `refetch`, and
uses product UUID identity. Focused tests also prove the active query and
selected filter survive the error/retry path. No query hook, API, Consumer,
schema, pagination, or filter-sheet behavior was changed.

Verification passed: five focused suites / 16 tests, TypeScript, touched-file
lint and Prettier, diff check, Consumer and Metro HTTP checks, mobile host-IP
comparison, and a valid category-filtered Consumer search request. The native
Home screen renders in the booted simulator. The Search screen itself is not
visually verified: iOS is waiting for an `Open in Bazarify?` confirmation and
this host has no launchable Simulator GUI or tap-control tool. The simulator's
original undecided location permission was restored after the attempted
recovery. This boundary is recorded; it is not reported as a successful visual
check.

Feature commit `8bba91c` is pushed on
`codex/mobile-design-system-slice120-search-feedback` and fast-forwarded and
pushed to `mobile-design-system/main` at the same commit. Mobile
`release-next` remains `8737b32`.

## Slice 121 audit outcome

The final audit report is `REPORTS/TASK-mobile-design-system-slice121-final-audit.md`.
Slices 117–120 have paired implementation/verification reports, the merged
story checks pass, source has no NativeWind/Tailwind/className residue, and the
feature/story remote refs agree. The existing Consumer vendor-category route
still returns 404 and remains a separate cross-repository integration finding.
The iOS Search screen could not be visually inspected because the simulator is
waiting on an `Open in Bazarify?` system confirmation and this host has no
Simulator GUI or tap-control tool. The report does not claim that screenshot
verification passed.

## Assumptions and non-goals

- Existing query keys, endpoints, schemas, authorization, and backend behavior
  remain authoritative and unchanged.
- Shared components own generic visuals and actions; each caller owns its copy
  and domain-specific behavior.
- Cached server data remains useful during a failed background refresh.
- This continuation is limited to the four evidenced query/list feedback gaps
  and their final reconciliation. It does not reopen already delivered
  NativeWind removal, cross-platform carousel, or theme-cohesion slices.
