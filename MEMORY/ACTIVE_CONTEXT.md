# Active Context — tenant store commerce operations

Date: 2026-09-29. Current mode: APPLY_SLICE_F_LOCATION_DETOUR. Slices B, C, D, and E are
committed, locally merged, pushed, and ref-reconciled in their existing story
branches. Slice E feature commits: backend
`dd564956b62f9fe17120de715a6785f703ccd926`, Vendor
`de7ef4b1682e0007dafe23cf6afdcd804d3d3244`, Consumer
`d783080b0c239b22404105acd9eb8f349d430d80`, and mobile
`4d9fd3d45d45427d422faac14f71acdee8950860`. Story merge commits are backend
`12a9cc005f090803f18493c08babe3f19d8ec426`, Vendor
`28e143d943c635520908422bd8e251ad4061e5e5`, Consumer
`23b1048e22ecb817210219b905364b0be7f14401`, and mobile
`fa9e550ab0cd103785287a5ba79bcacb6736544b`. Local, tracking, and live story
refs agree; feature commits are ancestors, and worktrees are clean. `release-next`
refs remain unchanged. Next action: Slice F whole-flow/native coverage and the
online-provider decision from these verified story refs; do not promote to
`release-next` without separate approval.

Slice F has started on the existing feature branches. Before the native iOS
smoke, the app displayed a blocking location alert over Home. `TabLayout` and
`HomeScreen` both call `useLocation`; the hook requests foreground permission
on mount and raises `Alert.alert` after denial. The user directed this location
permission UX to be the immediate simulator-unblocking detour, then resume the
original commerce verification. Implement an inline, theme-owned explanation
with “Not now” and an explicit location CTA; request OS permission only after
the CTA, preserve coordinate refresh for previously granted users, and keep
browsing functional when access is declined. For denied access, offer the
settings path without a blocking modal. The OS consent sheet itself remains
native and only follows the explicit CTA.

Mobile checkout feature branch `codex/tenant-store-slice-f-mobile-residue` has
uncommitted Slice F changes. Backend and Consumer Slice F work is also
uncommitted on `codex/tenant-store-slice-f-storefront`; Vendor remains clean on
its story branch. Android detail verification and the Slice F tests are
recorded in the current session summary; iOS Home was rendered on the existing
Bazarify iPhone 17 Pro iOS 26.5 simulator via the documented `simctl`
screenshot fallback after Device Hub accessibility timed out. Metro on 8082
was already running and must be reused. No code cleanup, delivery, or
`release-next` promotion has occurred. The location detour must be verified
first; then return to Slice F and present its Verification Gate before any
cleanup, reports beyond the approved plan/checkpoint, commit, push, or story
merge.

Native verification input recovery (2026-09-30): Device Hub AX enumeration
still times out, but host screenshots and actual taps now work. The tested
same-process activation/focus/input procedure in
`RUNBOOKS/local-sibling-runtime.md` verified Home → Cart → Home on the existing
iOS device. Use that procedure with freshly observed window coordinates;
do not repeat AX, Metro, or simulator discovery loops. The Cart/Home frames
showed an AntDesign font-loading warning, which remains a separate Slice F
runtime finding. No order was submitted by the recovery check. Recovery
guidance is recorded in Brain; commit and push this documentation checkpoint.

Infra's concrete runtime host allowlist change is commit
`2eefb57653825556eb8f7bf5ed8ecb6e9f391eec`, pushed to the existing
`bazzarify-config` branch. The pre-existing local untracked
`mysql/` and `nginx/sites/main-site.conf` artifacts remain untouched.

Slice D feature commits: backend
`b0fed034dc3ca8a593c647c745139d924f90a9c5`, vendor
`34da22230bfcbcd1e9b1399ad30a3e6d99a804f8`, Consumer
`2c6f2882ca137ffa7c0199f861a0c54aebb467d0`, and mobile
`8921a02ea584276638fce5c12c692a0ba4f16d74`. Story merge commits are backend
`bcc01ff75b2f951a61122f73908b8f2b6fe17f1f`, vendor
`62186aabca0eb83ec7f35128356c4cd4e7474573`, Consumer
`fdb0954ed2bfa2c9583c67686472ac8f945a934c`, and mobile
`1d9456f28e9b0c820bbbf4e0df3a062bd868ddff`. For all four, local, tracking,
and live story refs agree; feature commits are ancestors and worktrees are
clean. Backend `release-next` remains
`6a1112930005c339f6db21425abab15b2791c7b9`; vendor remains
`145883157e4de78ae1d55e1e78de64e829df612b`; Consumer remains
`3b063529efc8b312edab2bdb02f99bae8fc2db8e`; mobile remains
`eebb0a7d0a35d9d03ced1737c57ef7f3b3f22daa`. No release promotion occurred.

The implemented boundary is tenant-owned stores with one current vendor
assignment authority. Order-item `created_by_user_uuid` remains product-author
audit provenance; `store_uuid` is seller/operational scope. Store assignment,
membership, onboarding/category setup, and vendor UI are implemented. Brain
plan, behavior map, and paired reports are updated. User approved the
Verification Gate and feature-to-story delivery. The in-app Browser could not
visually prove the revised order-item UI; details are in the Slice B reports.
Backend focused tests, PHPStan, Pint and Octane reload passed in the previous
verification run, but this continuation could not rerun them because its
Docker API socket was absent. Vendor post-merge typecheck, focused Bun test,
ESLint and Prettier passed.

Slice C contract: COD is the only operational method; card, IME Pay, and
ConnectIPS are removed from the active buyer selection. Orders start pending,
and per-store allocations snapshot the effective profile and payee, reconcile
to the order total in minor units, and become collected only from an
authorized, idempotent receipt confirmation. Existing fake collection and
synthetic order seed paths were removed. The explicitly authorized development
database reset/reseed completed; resulting counts were zero orders, paid
orders, allocations, and transactions. No deployed data was involved.

Verification after story merge: backend focused Slice C suite 16 passed/92
assertions; the complete suite had passed 361/3 skipped/2,048 assertions before
merge. PHPStan 20/20, changed-path Pint, and Octane reload passed. Consumer and
mobile each passed 3 Bun schema tests and `bunx tsc --noEmit`. Residue audit
passed; details and limits are in the paired Slice C report sections. No native
whole-checkout smoke was claimed; that remains Slice F.

Slice D adds tenant-authorized, item/allocation-scoped COD refund requests,
decisions, and confirmed cash returns. `qty_refunded` and payment status change
only after return evidence is confirmed; buyer payloads omit staff evidence.
Post-merge focused checks passed in all four repositories. The Browser proof
gap was later closed: a disposable order was created through the authenticated
local Vendor app, a refund request was submitted and rendered successfully,
and the fixture plus related records were audited away. This exposed and fixed
Vendor's rejection of backend ISO timestamps carrying `+00:00`. The Vendor
fix is committed and pushed as `c1711ad29b493280b1332c31b1cb157474297216`
on `codex/tenant-store-slice-d-refund-datetime`; code checks pass and the
feature refs agree. After separate approval, it was locally merged with
`--no-ff` into Vendor story `tenant-store-commerce-operations/main` at
`39155e2383b2a6768869c15d861804b7c4640a7b`, then the story destination was
pushed and local/tracking/live refs reconciled. The Vendor worktree is clean;
`release-next` remains `145883157e4de78ae1d55e1e78de64e829df612b`. The Browser
proof used `localhost:3001`; the configured vendor hostname did not expose the
local order in that session. COD remains the only operational payment method;
no return confirmation or settlement was performed.

Slice E delivery operations is now complete and ref-reconciled. Slice F owns
whole-flow/native/browser proof and any separate actual online-provider
decision. Do not promote any story branch to `release-next` without separate
approval. The user explicitly authorized canonical
development schema replacement and reset/reseed without backfills,
compatibility aliases, or obsolete migration residue; never apply that reset to
deployed data.

## Completed prior checkpoint — multi-tenant release promotion

Date: 2026-09-27. Current mode: APPLY_COMPLETE. The multi-tenant backend and
vendor stories were approved, locally merged with `--no-ff` into their own
`release-next` branches, post-merge verified, pushed and ref-reconciled.
Backend release is `6a1112930005c339f6db21425abab15b2791c7b9`; vendor
release is `145883157e4de78ae1d55e1e78de64e829df612b`. Local, tracking and
live refs agree, both story tips are ancestors, and both worktrees are clean.
Backend post-merge suite: 356 passed, 3 skipped / 1,979 assertions; PHPStan
passes. Vendor post-merge Bun tests: 22 passed / 93 expectations; production
build and lint pass. No further tenant-story merge is pending. GitHub's vendor
push reported dependency alerts on its default branch; those alerts were not
audited in this promotion.

Previous R5 checkpoint (historical):
R5 proof integrity was verified and delivered to the backend story. The denial test uses the configured role
pivot morph key and mapped user morph type, proves two real tenant role
assignments, and compares persisted role, tenant, domain, membership, store,
category and onboarding snapshots after each of four denials. Backend feature
`0a7fb0ccb2ac54ea164377faff6abfee57f7f5cf` was locally merged with
`--no-ff` and pushed to backend `multi-tenant/main` at
`ec7d2c1b79788c6d48e52cc38db6fa94d6fc8e0e`. Local, tracking and live story
refs agree; the feature is an ancestor and the backend worktree is clean.
Focused tests pass 13/73, full backend suite 356 passed and 3 skipped/1,979
assertions, PHPStan and changed-path Pint pass. Vendor source and story remain
unchanged at `bba23242f1807a9c99724758604e7834d136ecbd`. Backend
`release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0` and
vendor `release-next` remains `84a2ffccd8181cf5155acebcf36f518407f514dd`.
At that checkpoint, neither promotion had yet been approved or performed.

Previous R4 delivery checkpoint (historical):
The pre-promotion remediation plan is
`REPORTS/TASK-multi-tenant-promotion-readiness-remediation-plan.md`,
subsidiary to the accepted architecture plan. R1 store-provisioning authority
and R2 vendor capability conversion are implemented, verified, locally merged
into their existing story branches, pushed and ref-reconciled. Backend
`multi-tenant/main` is `716a1adecab22b7c729704352093e8eddbd7726f`; vendor
`multi-tenant/main` is `bba23242f1807a9c99724758604e7834d136ecbd`. Neither
`release-next` branch changed.

R3 is complete and pushed to backend `multi-tenant/main`. Feature commit
`37fdf1c64583f7f72764c0b9b5bb11dd1b472512` is an ancestor of story merge
`e8201db0149fa1149ea5e5c11d7d1fc77c5d3e0f`; local, tracking and live refs
match, and the backend worktree is clean. Focused verification passed 3 tests /
110 assertions, covering buyer payload omission and raw-ticket denial with no
mutation. Backend `release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0`.

R4 is now closed. Backend commit
`82ff9a63ccfe20920ab45ea35979e6a0de3502c3` honors the selected active tenant
for store setup with multiple memberships, while preserving solo bootstrap,
ownership, category grants and denials. It is an ancestor of the local,
tracking and live backend story merge above; the worktree is clean. Direct API
coverage passed 13 tests / 72 assertions, the full suite passed 356 tests /
1,978 assertions (3 skipped), PHPStan, changed-path Pint and Octane reload
passed. In-app Browser solo and accepted-invite flows each created one store
with 12 configured categories in the expected tenant, reached `ready`, and
survived reload. The temporary QA users and all related data/tokens were
removed and audited to zero. Vendor source was unchanged. Backend
`release-next` remains `108104180a83595ad1fdc7888717fedf1038b3a0`; vendor
`release-next` remains `84a2ffccd8181cf5155acebcf36f518407f514dd`. Both
story-to-release promotions require separate approval and were not performed.

The Consumer image feature `4d3eb129055319f5ae234fd9b31dd95b8456df2c` was
approved, locally merged with `--no-ff`, and pushed to Consumer `release-next` at
`3b063529efc8b312edab2bdb02f99bae8fc2db8e`; local, tracking, and live refs
match, the feature is an ancestor, and the worktree is clean. Post-merge Bun
tests (9 / 16 expectations), typecheck, production build, and ARM image build
passed; lint had 0 errors and 29 warnings.
Paired execution evidence is in the remediation implementation and
verification reports.

Infra feature `codex/multi-tenant-slice-f-infra` at
`ebff74445bfdda4619d41e1fb5bde2117a360d1d` was separately approved, locally
merged and pushed to `bazzarify-config` at
`7f7cb8ecfdb2e6508914181f1ec3cb40ec008d96`; local, tracking and live refs
match. Both Compose configurations, the image-helper shell syntax, and the
ARM Nginx image build passed; no service was restarted. The infra worktree
retains the untouched, pre-existing untracked operator artifacts `mysql/` and
`nginx/sites/main-site.conf`. Backend/vendor `release-next` promotions remain
separate approval gates.

## Previous checkpoint — multi-tenant architecture

Date: 2026-09-27. Current mode: APPLY_COMPLETE. The multi-tenant architecture
plan is complete through Slice G plus the final queued-import tenant-context
closure. Feature/story commits are pushed and local/tracking/live refs agree.
Do not promote story branches to `release-next` without separate approval.

Full-stack image/runtime follow-up (2026-09-27): vendor, Consumer, and Nginx
images built successfully; all long-running Compose services are Up, with
FrankenPHP, PgBouncer, and Postgres healthy. FrankenPHP `/health`, vendor
`/login`, Consumer categories, and both Nginx local host routes returned 200.
The runtime check and the initial wrong-Compose-file recovery are recorded in
`REPORTS/TASK-multi-tenant-slice-g-verification.md`. No migration or database
data change occurred. The host HTTPS probe used `--insecure` because the local
`.local` hostname is not covered by a trusted local certificate.

Delivery: Vendor image commit `241eaca5fb966ae2ef58ba5117af97dfedc7183d`
is locally no-ff merged and pushed to `multi-tenant/main` at
`4e24c87dd0f44a105fb9f2105f4f0e4117d46f5a`. Consumer image commit
`4d3eb129055319f5ae234fd9b31dd95b8456df2c` is pushed on a feature branch
based on Consumer `release-next`; it is not merged. Infra build-helper commit
`ebff74445bfdda4619d41e1fb5bde2117a360d1d` is pushed on the existing
tenant-host feature. No `release-next` branch was changed.

The queue-context closure feature is
`codex/multi-tenant-queue-context-closure` at
`84133dd76401cb539c4a5b851e175ffa82f30b0e`; its local no-ff merge is backend
`multi-tenant/main` at `837f5ff4358c5612e6513c9a0aac15a638c585ed`. The story
worktree is clean and matches `origin/multi-tenant/main`; the feature is an
ancestor. Backend `release-next` remains
`108104180a83595ad1fdc7888717fedf1038b3a0`.

Verified live vendor story is `88f281007e9a5a0463b3d082a8bb9cc7a52629d5`,
with feature `d5f60f11df664390893da38568a1fd76595fb959`; vendor `release-next`
remains `84a2ffccd8181cf5155acebcf36f518407f514dd`. Neither release branch was
changed. Infra tenant-host feature `9a9e8e65cc3061b80da3f83d13872d45d30b8925`
remains pushed on its feature branch; infra has no story branch, and
`bazzarify-config` remains `b1c69638fa203d7ec1b676718e8c539740e74e6c`.
Local infra `mysql/` and `nginx/sites/main-site.conf` remain untouched.

Queue context verification: job tests 3/3 (11 assertions), controller suite
33/33 (181 assertions), Pint, PHPStan 20/20 and the existing queue-worker boot
all pass. The complete test and delivery evidence is in
`REPORTS/TASK-multi-tenant-queue-context-closure-implementation.md` and
`REPORTS/TASK-multi-tenant-queue-context-closure-verification.md`.

Bun-only JavaScript/TypeScript guidance is already binding in
`CORE/DIRECTIVES.md` and M-27: use Bun scripts, Bun APIs and `bun:test`; do not
use Node.js or Node-compatible test/assert substitutes, and check Bun's own
API before claiming a capability is absent. The full-plan scan found no
`node:test`, `node:assert`, or bare `assert` imports in application source/test
trees.

Slice G Browser proof covers tenant-admin multi-store visibility, dual-member
switching without cross-tenant leakage, single-store vendor scope and the
platform super-admin dashboard. These four cases were rerun in the Codex
in-app Browser against the existing local vendor app on 2026-09-27; the direct
Browser run had no console errors/warnings and its temporary QA session was
signed out. Earlier slice/runtime verification and remaining deployment proof
boundaries remain in their paired reports below.

## Previous checkpoint — Git branch promotion guidance correction

Date: 2026-09-25

## Current Brain task

The user asked to make branch promotion guidance explicit after a Mobile
feature was pushed directly to remote story and `release-next` refs without
local destination merges. The remote pushes advanced the refs, but local
`mobile-design-system/main` and `release-next` remained at `8bba91c` and
`8737b32`, respectively; both were later moved to `eebb0a7` with forced branch
pointer updates rather than local fast-forward merges. The Mobile feature,
story, and release refs now agree at `eebb0a7`; the only Mobile worktree is clean on
`codex/mobile-runtime-helper-guidance`.

Brain now has a destination-branch merge and ref-reconciliation runbook, a
binding pointer from `CORE/DIRECTIVES.md`, and M-25 in the mistake ledger. The
active task report and verification are recorded in
`REPORTS/TASK-git-branch-promotion-guidance-*`. Changes passed local
verification and residue audit; the user approved Brain commit and push after
the Verification Gate. The separate Consumer vendor-category 404 follow-up
remains unstarted.

## Historical mobile design-system checkpoint — Slice 121

## Slice 121 audit evidence

- At the Slice 121 checkpoint, feature branch
  `codex/mobile-design-system-slice120-search-feedback` and story branch
  `mobile-design-system/main` were at `8bba91c`; `release-next` was at
  `8737b32`. A later approved runtime-helper promotion advanced feature,
  story, and release remote refs to `eebb0a7`; see the current Brain task above.
- Slice 120 adds owned empty/error feedback to the search result grid, retries
  with the existing query refetch, preserves active query/filter state, and
  uses product UUID list identity. Its implementation/verification reports
  are paired under `REPORTS/TASK-mobile-design-system-slice120-search-feedback-*`.
- On the merged story, the focused suite passes 5 suites / 16 tests; TypeScript,
  touched-file lint, Prettier, diff, and source-residue checks pass. The mobile
  `.env` IP matches the host. Existing Consumer and Metro return HTTP 200; a
  valid category-filtered search through Consumer returns HTTP 200.
- Slice 121 audit report:
  `REPORTS/TASK-mobile-design-system-slice121-final-audit.md`. Its final remote
  and report-pair reconciliation is complete. Source has no NativeWind,
  Tailwind, or `className` matches.
- Native visual check: after the user accepted iOS's `Open in Bazarify?`
  prompt, the iPhone 17 Pro rendered Search History and its expected empty
  state with no error overlay. The Search route intentionally hides the tab
  bar (`href: null`, `tabBarStyle: { display: "none" }`). DeviceHub's Computer
  Use bridge still timed out, so the screenshot was captured with the existing
  simulator using `xcrun simctl`; it remains session-local and was not copied
  into Git or Drive. Location permission remains at its prior undecided state.
- Separate existing integration finding: Consumer has no vendor-category proxy
  route and that request returns 404. Slice 118 records this; it is outside the
  Slice 117–120 mobile UI changes and must remain visible in final reporting.
- The ordered scope and closeout evidence are in
  `REPORTS/TASK-mobile-design-system-slice117-vendor-banner-query-feedback-plan.md`;
  overall delivery history is in
  `REPORTS/TASK-mobile-design-system-story-continuation-plan.md`.

## Closeout

Slice 121 is audit-only and complete; all implementation slices in the
approved 114–120 continuation are merged and pushed. The later runtime-helper
promotion advanced the remote story and `release-next` refs to `eebb0a7`; local
refs have since been aligned to that commit. No mobile source change or merge
commit was needed for Slice 121. Next follow-up is the separately scoped
Consumer vendor-category proxy 404; it has not started.

## Completed work

- Mobile design-system Slice 114 removed the NativeWind/Tailwind runtime,
  dependencies, configuration, generated type declarations, and unused helper.
  The project now uses the owned Bazarify design-system contracts and React
  Native styling.
- Feature commit `9361c05` and story merge `ac70a4f` are pushed. The mobile
  checkout is `mobile-design-system/main` at `ac70a4f`, matching
  `origin/mobile-design-system/main`; its tracked working tree is clean.
  `release-next` was not changed.
- Implementation and verification evidence:
  `REPORTS/TASK-mobile-design-system-slice114-remove-nativewind-runtime-implementation.md`
  and
  `REPORTS/TASK-mobile-design-system-slice114-remove-nativewind-runtime-verification.md`.
- Verification passed: TypeScript, touched-file Prettier, diff check, Expo
  config resolution, and Android/iOS/web static export (135 routes). Repository
  source and Bun lock have no remaining NativeWind, Tailwind, or `className`
  references. No tests were added for the configuration/dependency cleanup.
- No native Android or iOS smoke was completed. Static export is not native
  runtime evidence. The verification report records this boundary.
- Residue review: paired implementation/verification reports exist; the slice
  adds no exports, aliases, TODO/FIXME markers, or placeholder routes. The
  story repository has no tracked modifications.

## Completed task — mobile runtime and ecosystem regression

Date: 2026-09-24. This work is underway on feature branches; do not promote the
mobile story to `release-next` without a separate explicit approval.

Completed and pushed:

- Mobile feature branch `codex/mobile-runtime-ecosystem-fix`, commit
  `263166f4f7f8f55a20276d8a5e8405dba17cc8a8`. The iOS helper now uses Bun,
  selects the generated `Bazarify` workspace, stops if prebuild did not create
  it, and builds at the supported iOS 15 minimum. After native verification,
  this commit was fast-forwarded into `mobile-design-system/main` and pushed;
  that story branch now points to `263166f`.
- Consumer feature branch `codex/consumer-home-sliders-proxy`, commit
  `fbf6909a265f510a71bb3c14143d0e5762aaf0dc` (includes prior
  `fc78747971d8f499d81073532d33e1f5029986b1`). Adds the mobile home-sliders BFF
  route and payload schemas, and accepts the backend's valid `parent: null` for
  root categories. A focused BFF regression test covers the root category.
- iOS prebuild cleared and regenerated the ignored native project; fresh
  CocoaPods installation succeeded with ExpoMaps and Reanimated 4.1.7 present.
  Xcode build passed, the app installed and launched on the already-booted iOS
  simulator, and the buyer home UI appeared behind the location-permission
  prompt.
- Consumer verification passed: 2 route tests, TypeScript, touched-file
  Prettier, diff check, and live BFF request (HTTP 200 with the expected
  paginated slider payload). The category screen initially exposed a second
  live error: the BFF returned 502 because its Zod schema rejected the
  root-category `parent: null`. After widening the schema and pushing consumer
  commit `fbf6909`, the same live category request returned HTTP 200 and the
  existing Android app navigated from Home through Mens Fashion to Products.
  The screen left Loading and no new Metro errors appeared after the repeat.
- Android native rebuild used the already-running AVD and existing Metro port.
  The first Gradle attempt exposed host JDK 27, unsupported by the Kotlin
  settings plugin; a scoped JDK 17 selection made the declared Android helper
  complete (`BUILD SUCCESSFUL`). The APK installed and launched; ExpoMaps was
  autolinked and the buyer Home and category screens rendered. The first
  category attempt failed on the BFF 502 above; the repeated navigation after
  its fix reached Products.
- `bunx expo install --check` passed. `bunx expo-doctor` reported 15/18 checks;
  that initial result exposed a conflicting `@babel/core` direct range and
  stale or unmaintained packages. Those causes were fixed in mobile commit
  `8737b3283fad023e4a9cc84ec7f043b05f3563b8`: Babel ranges now agree; unused
  Heroicons, proposal plugin, and Underscore dependencies were removed;
  Markdown uses the maintained Ron Radtke fork; AJV overrides are scoped to
  compatible major ranges; and Jest-discovered tests use Jest APIs. Expo
  Doctor now passes 18/18.
- The Doctor cleanup feature branch `codex/mobile-expo-doctor-cleanup` was
  pushed, fast-forwarded into `mobile-design-system/main`, and pushed at
  `8737b32`. With explicit approval, `mobile-design-system/main` was
  fast-forwarded into mobile `release-next`; both remote refs now point to
  `8737b3283fad023e4a9cc84ec7f043b05f3563b8`. The mobile checkout is clean.
- Final cleanup verification passed: 124 Jest suites / 162 tests, TypeScript,
  Expo install check, Expo Doctor 18/18, lint with zero errors (14 warnings),
  touched-file Prettier, diff check, and Android/iOS/web Expo export for 135
  routes. The already-running Android emulator displayed Home over the existing
  Metro server; filtered logs showed no matching app exception. No fresh native
  binary build was needed for this JS/dependency-only slice.
- Residue audit passed: no new exported symbols, touched-file unused-local or
  unused-type diagnostics, TODO/FIXME markers, or placeholder stubs. Paired
  implementation and verification reports are recorded in Brain.
- Backend remains clean on `release-next`. At this earlier ecosystem
  regression checkpoint, mobile `release-next` was `75c4eb3`; theme cohesion
  reconciliation later found mobile `release-next` at `8737b32`. Consumer
  `release-next` was recorded as `d251e5e` at that earlier checkpoint.
- Verification details and the schema root cause are recorded in
  `REPORTS/TASK-mobile-native-runtime-ecosystem-regression-verification.md`.

Historical follow-up at this checkpoint: Consumer changes remained on
`codex/consumer-home-sliders-proxy`; see the task report for that repository's
separate delivery status.

The mobile local `.env` remains ignored local configuration and must not be
committed or copied into Brain.

## Completed task — Expo SDK 57 / Xcode 27 compatibility

Date: 2026-09-24. This task was verified and delivered on its feature branch;
do not promote it to `release-next` without a separate explicit approval.

- Mobile dependency/config changes were committed as `5f91c4a` and pushed to
  `origin/codex/mobile-theme-cohesion`; `release-next` remains unchanged.
- The user's theme edits were excluded from the SDK upgrade commit and handled
  as the separate mobile theme cohesion task below.
- Expo was upgraded from SDK 54 / CLI 54.0.27 to SDK 57 / React Native 0.86.3.
- Ignored iOS and Android projects were regenerated with CNG and CocoaPods
  installed successfully.
- The first Xcode 27 build installed but the app quit immediately because the
  generated project lacked the iOS scene lifecycle required by the SDK. The
  durable correction is `expo-build-properties` with
  `ios.enableSceneSupport: true`; `expo prebuild --clean` regenerated the
  ignored native projects with `UIApplicationSceneManifest` and
  `EXExpoAppSceneDelegate`.
- The first post-fix Metro run exposed the separate SDK 57 Expo Router rule
  rejecting application imports from `@react-navigation/*`. Those three
  imports were repointed to `expo-router/react-navigation` and
  `expo-router/js-tabs`.
- Final verification passed: Metro bundled 3,590 modules; the
  `bun run start` → `i` flow opened through Device Hub; the iPhone 18 Pro
  simulator remained alive and visibly rendered Bazarify; no new crash report
  appeared. TypeScript, Expo install check, Prettier, diff check, and the full
  Jest suite (124 suites / 162 tests) passed; lint has zero errors and 15
  warnings.
- Implementation and verification evidence:
  `REPORTS/TASK-mobile-expo-sdk-57-xcode27-upgrade-implementation.md` and
  `REPORTS/TASK-mobile-expo-sdk-57-xcode27-upgrade-verification.md`.
- The task-specific branch `codex/mobile-expo-sdk57-xcode27` exists at the same
  clean base.

## Completed task — mobile theme cohesion

Date: 2026-09-24. Verified, committed, and pushed on the feature branch.

- Mobile `codex/mobile-theme-cohesion` is at
  `1e83934116f1041ce75953a80c22e639b5f37340`, pushed to origin. It contains the
  SDK 57 base commit `5f91c4a` and theme fix `1e83934`.
- Remote `mobile-design-system/main` was fast-forwarded and pushed to
  `1e83934116f1041ce75953a80c22e639b5f37340`. Mobile `release-next` remains at
  `8737b3283fad023e4a9cc84ec7f043b05f3563b8`.
- Theme fix verified on iOS and Android in system light and dark modes. Android
  native debug build succeeded; implementation and verification reports are
  paired at `REPORTS/TASK-mobile-theme-cohesion-implementation.md` and
  `REPORTS/TASK-mobile-theme-cohesion-verification.md`.
- The feature and story branches both point to `1e83934`; the story contains
  SDK 57 base `5f91c4a` and theme fix `1e83934`. Story-to-release promotion
  remains pending its separate approval.

## Completed mobile design-system Slice 115 — vendor product identities

Date: 2026-09-24.

- Feature commit `6546f9e` and story merge are pushed. Feature and
  `mobile-design-system/main` both point to `6546f9e`; mobile `release-next`
  remains at `8737b32`.
- `VendorProducts` and `VendorTopProducts` now use required product UUIDs as
  list identities and no longer add positional card keys.
- Verification passed: TypeScript, focused lint, touched-file Prettier, and
  `git diff --check`. The UI and data behavior are unchanged.
- Reports:
  `REPORTS/TASK-mobile-design-system-slice115-vendor-product-identities-implementation.md`
  and
  `REPORTS/TASK-mobile-design-system-slice115-vendor-product-identities-verification.md`.

## Completed mobile design-system Slice 116 — product-grid feedback

Date: 2026-09-24. Feature branch
`codex/mobile-design-system-slice116-product-grid-feedback` is pushed at
`6b075b3` and merged into `mobile-design-system/main` at the same commit.
`release-next` remains at `8737b32`.

- Added opt-in error-state rendering to `InfiniteProductGrid` and a shared
  vendor composition using the owned EmptyState/ErrorState components.
- Wired vendor product lists with caller-supplied empty/error copy and retry
  through their existing React Query `refetch` methods. Search keeps its
  route-level error handling; the home card is tracked as a follow-up.
- Verification passed: 2 focused Jest suites / 4 tests, TypeScript, lint,
  touched-file Prettier, and `git diff --check`.
- The host Computer Use bridge timed out for Device Hub and Xcode. No native
  module or build configuration changed; no new native build was run.
- Reports:
  `REPORTS/TASK-mobile-design-system-slice116-product-grid-feedback-implementation.md`
  and
  `REPORTS/TASK-mobile-design-system-slice116-product-grid-feedback-verification.md`.
- The remaining vendor, home, and search feedback findings from this slice
  checkpoint were handled in Slices 117–120; see the continuation plan and
  paired reports above.
