# Mobile development endpoint resolution — Luna handoff

Plan authored 2026-10-02. Mode: PLAN_ONLY. Status: implemented, verified, locally merged to the story and release branches, and pushed on 2026-10-05. This was a new development-runtime task, not another commerce slice.

## Problem and accepted intent

The laptop moves between networks. The native app currently needs a fixed LAN IP in three endpoint variables and manual Android/iOS block switching. Local development must instead discover the current host automatically when the existing `bun run start` starts Expo, and choose Android's current nip.io convention versus iOS's plain IP in one configuration boundary. Production endpoint configuration remains separate.

The user explicitly assigned Sol to prepare the plan and Luna to implement it. No mobile edits, branch creation, native rebuild, service restart, or promotion were performed in this planning task.

## Confirmed facts and checkpoints

Repository identities are governed by `CORE/SOURCE_OF_TRUTH.md`; paths below cite that authority.

- Brain `main` and fetched `origin/main` agree at `69bca1b3aeb61460b4a0e7932beec539976e1ac9`; it was clean before these planning documents.
- Mobile `/Users/apache/techbizz/bazzarify/src/mobile` is clean on `release-next`. HEAD, local release, and fetched `origin/release-next` agree at `38d6e68c9bb255aa84342d178543f34e38a6a8a7`. Origin is `git@github.com:susantp/bazzarify-app.git`. These are checkpoints to recheck, not instructions to reset later work.
- `modules/core/configs/app.ts` owns `publicRootUrl`, `publicAuthUrl`, and `publicConsumerUrl`, each currently read from a fixed `EXPO_PUBLIC_*_URL` with existing deployment fallbacks. No platform selection exists there.
- `modules/core/utils/axios.ts` consumes the Consumer URL for public requests and joins root URL with the existing module path for authenticated requests. `modules/auth/services/oAuthLogin.ts` consumes the auth URL for browser OAuth initiation. These are the two current importer paths found by the source scan.
- `package.json` declares `start: expo start --port 8082`, and Android/iOS/web variants using the same port. Consumer runs on 3000. Metro's port is not the API port.
- Expo SDK 57 and `expo-constants` ~57.0.20 are already installed. No new dependency is necessary.
- Installed CLI `node_modules/@expo/cli/build/src/start/server/middleware/ManifestMiddleware.js` constructs `hostUri`; `.../UrlCreator.js` chooses the LAN gateway address unless localhost, tunnel, proxy, or an explicit packager hostname applies. Installed Constants types expose optional `expoConfig.hostUri`.
- Existing `scripts/start.sh` is not wired to package scripts; it checks localhost:3000 before invoking Bun. Do not wire it in or add a second startup/IP-discovery system for this task.
- At plan authoring, `RUNBOOKS/local-sibling-runtime.md` prescribed manual platform blocks and IP comparison. That guidance was replaced during approved closeout after successful implementation.
- The old memory baseline predates current release refs. Current fetched repository refs supersede it for this task.

Authoritative framework references: [Expo Constants](https://docs.expo.dev/versions/latest/sdk/constants/), [Expo CLI LAN/localhost/tunnel modes](https://docs.expo.dev/more/expo-cli/), [React Native Platform.OS](https://reactnative.dev/docs/platform-specific-code), and [Expo environment-variable inlining](https://docs.expo.dev/guides/environment-variables/). Installed source above grounds the version actually in this workspace.

## Root cause and proof boundary

Fixed URLs are selected before the Axios instances are created. Network changes and platform changes therefore require configuration edits. Expo already discovers the development-server host: reuse that host rather than introducing another network-interface detector or rewriting `.env` at startup.

`hostUri` identifies Metro, not Consumer. It can contain localhost or a tunnel hostname. The API origin must be resolved separately and tested on devices; neither source inspection nor a manifest alone proves Consumer reachability. Android's nip.io choice is this workspace's current convention, not a universal Android requirement. DNS or network isolation can still fail and must be diagnosed at verification.

## Scope and preservation

Application changes: mobile configuration and its tests/package test registration only. Brain changes: this plan, implementation/verification reports, active checkpoint, and replacement of obsolete endpoint runbook guidance after approval. Consumer may be inspected and run through its declared scripts to verify reachability; no Consumer/backend/vendor/infra application changes are planned.

Preserve mobile → Consumer BFF → backend, API envelope schemas, token/header handling, session redirects, OAuth callback scheme/paths, all commerce behavior, and current UI. No payment or order mutation is needed. Preserve production URL behavior and existing unsupported-platform/web behavior. Do not replace Axios, add a network monitor, rebuild native clients, or change native transport policies speculatively.

## Locked resolution contract

1. Adapt framework inputs once in `modules/core/configs/app.ts`: `__DEV__`, `Platform.OS`, `Constants.expoConfig?.hostUri`, and static dot-notation public env reads. Keep the resolver itself framework-independent and synchronous.
2. Non-development builds and platforms other than Android/iOS retain the three currently configured URL values and existing fallbacks exactly. Ignore all development origin/host information there. This task does not repair old deployment fallback domains.
3. For native development, allow one optional, explicitly supplied `EXPO_PUBLIC_DEV_API_ORIGIN` to override automatic discovery. It is a full http(s) origin including any nondefault port, with no credentials, query, fragment, or non-root path. Reject malformed values with a stable `DEV_API_ENDPOINT_INVALID` diagnostic; do not silently use another server. A root trailing slash is allowed and normalized. This escape hatch supports remote BFFs, localhost/tunnel Metro, VPNs, or IPv6 API hosts without platform edits. Use the override exactly on both platforms; do not add nip.io to it.
4. Without that override, parse hostUri using URL parsing (supply a scheme when absent). Accept only a valid, non-loopback RFC1918 IPv4 LAN address for automatic native API discovery. Reject absent/malformed hosts, localhost/127.x, IPv6, tunnel/public/custom DNS hosts, credentials, and unexpected query/fragment/path. Do not transform a tunnel address into a Consumer URL or reuse Metro's port.
5. Automatic origin: Android `http://<LAN_IPV4>.nip.io:3000`; iOS `http://<LAN_IPV4>:3000`. Derive root `/api/v1`, auth `/api/v1/auth`, and Consumer `/api/v1/consumers` from that single origin. The strings above are templates, never fixed machine addresses.
6. If automatic discovery cannot resolve a supported LAN host, stop resolution with the stable `DEV_API_ENDPOINT_UNRESOLVED` diagnostic explaining LAN startup or the explicit override. Do not silently use stale three-variable local URLs or live fallbacks in native development. Record the invalid input category, not secrets or complete environment contents. This fail-fast contract applies only to native development; it avoids apparently successful startup against the wrong API.
7. Emit one concise development-only resolution diagnostic, `DEV_API_ENDPOINT_RESOLVED`, including platform, source (Expo LAN or explicit override), and sanitized API origin. No tokens, keys, credentials, or full `.env` output. Do not log on every request.
8. Restart the existing Metro process after changing networks; then reload the existing app so its module-level Axios instances use the newly resolved origin. Live network roaming without restart is outside this slice. Do not promise a new host is detected on every request.

## File placement and touchpoints

| Path in mobile | Planned responsibility |
| --- | --- |
| `modules/core/configs/apiEndpoints.ts` (new) | Typed pure endpoint resolver and input/result types. Keep origin validation and hostname handling cohesive in this file; no React Native imports or general networking framework. |
| `modules/core/configs/app.ts` | Framework/env adapter; substitute only the three URL fields, preserve the rest of the exported app contract. |
| `modules/core/configs/__tests__/apiEndpoints.bun.test.ts` (new) | Bun-native resolver cases; no native module imports and no Node assertions. Tests belong with configuration, not UI primitives. |
| `package.json` | Include the new suite in `test:bun`; ensure Jest does not collect Bun-only tests using the existing explicit ignore convention. Preserve declared runtime scripts. |

Read and verify the Axios and OAuth consumers before editing; they should require no implementation changes. No barrel, duplicated platform config file, startup wrapper, lockfile, or app.config/native changes are expected. If actual installed behavior requires expanding these paths, present the evidence first rather than improvising a second approach.

## Implementation sequence — one delivery slice

### A. Reconcile and confirm runtime input

From each repository's own root, fetch with the documented elevated network access and inspect status, worktrees, current refs and ancestry. Do not overwrite unrelated edits. Create dedicated mobile story `mobile-dev-endpoints/main` from the verified current `release-next` and feature `codex/mobile-dev-endpoint-resolution` from that story in the existing checkout. If either exists, inspect its refs before reuse; never force-move it. The plan did not itself authorize release promotion; separate approval was required and received from the user on 2026-10-05.

Before implementation, confirm the existing Metro status on 8082 and inspect only sanitized hostUri from its Android/iOS manifest through the LAN address (a localhost request can advertise localhost). Compare to the current active laptop LAN address. Read installed Constants manifest-to-expoConfig mapping if needed. Report actual inputs and whether Consumer is listening on3000. Use existing runtime guidance and declared Bun scripts; no duplicate Metro/Consumer processes.

### B. Implement and run direct checks

Implement the resolver, adapter and test registration. Tests must cover Android/iOS from the same input; two different LAN addresses simulating a network change; 10/172.16–31/192.168 private ranges and invalid octets; Metro port ignored; all three consistent paths; explicit-origin precedence and trailing slash; invalid origins including credentials; absent/localhost/tunnel/public/IPv6 automatic hosts and their diagnostics; remote/IPv6 explicit origins; non-development and web retaining the original configured endpoints even when dev inputs exist. No duplicate suffix or double slash is allowed. Do not test one platform by manually mutating `.env` for the other.

Run from mobile:

```sh
bun test modules/core/configs/__tests__/apiEndpoints.bun.test.ts
bun run test:bun
bunx tsc --noEmit
bunx eslint modules/core/configs/app.ts modules/core/configs/apiEndpoints.ts modules/core/configs/__tests__/apiEndpoints.bun.test.ts
bunx prettier --check modules/core/configs/app.ts modules/core/configs/apiEndpoints.ts modules/core/configs/__tests__/apiEndpoints.bun.test.ts package.json
git diff --check
```

Also verify the app adapter itself with existing Jest/native mocks or a narrow adapter test in the existing runner: the pure resolver tests alone cannot prove Constants, `__DEV__`, static env reads and Platform.OS are wired correctly. Verify production gating without creating an unnecessary native release build.

### C. Native/runtime verification

- Reuse existing Consumer3000; if absent, use its declared `bun run dev`. Confirm the listener is reachable through the detected LAN address, not just localhost.
- Reuse existing Metro8082 and installed Android/iOS development clients. Reload JavaScript; this change should not require a native rebuild. Follow `RUNBOOKS/local-sibling-runtime.md` for ADB and simctl/XCTest support, including the proven fallback for Device Hub accessibility. Do not repeat failing accessibility calls or claim a locked Mac alone prevents Android verification.
- From both native clients, capture the resolution diagnostic and render a data-backed Home/category/storefront read. Verify actual successful Consumer request(s) and absence of new transport errors. Switching Android/iOS must not change `.env`. Avoid placing a new order or modifying accepted commerce QA fixtures.
- Confirm both nip.io DNS resolution and Consumer Host-header routing for Android. Use actual device evidence; host curl is supporting proof only. On iOS verify the raw IP endpoint independently.
- Simulate a second LAN input through the pure resolver tests; if an actual alternate network is available, restart Metro and repeat device proof. Do not fabricate a second physical network test. Record this distinction.
- Validate explicit override, invalid/missing-host diagnostics, and production unchanged behavior through tests; native LAN rendering is the required live path. OAuth URL construction must keep the existing redirect path/scheme without needing an external-provider login.

### D. Evidence, residue, approval and delivery

Create paired implementation/verification reports under this task's stem. Record exact baseline/feature refs, commands/results, native platform inputs/origins and requests, production/edge-case proof, and any real unresolved boundary. Inspect all new exports/importers, test-runner separation, touched-path markers and obsolete config guidance; apply `SKILLS/residue-cleanup/SKILL.md`. Do not call this complete if either native path remains unverified.

Present Brain's Verification Gate before cleanup, final documentation updates or commits. After explicit approval, replace (not append a conflicting alternative to) the manual-platform-block subsection and related troubleshooting in `RUNBOOKS/local-sibling-runtime.md`. Describe LAN discovery, override, port separation, restart requirement and exact failure guidance. Do not edit or copy ignored secret `.env` contents into Brain; obsolete platform blocks are no longer operative because native dev resolution does not read those URLs. If local operator config is adjusted, preserve unrelated values and record only public variable names.

Commit/push only after authorization. Feature-to-story delivery requires an approved local destination checkout and `git merge --no-ff`, post-merge focused checks, push of the local destination, source ancestry and local/tracking/live ref reconciliation following `RUNBOOKS/git-branch-promotion.md`. Brain is committed/pushed independently from its root. Stop before any story-to-`release-next` promotion; that requires a separate approval. Planning approval alone does not authorize a merge.

## Side effects and explicit assumptions

Native local development will prefer detected LAN endpoints even if the existing three deployment URL variables contain old local values. Deliberate remote development therefore uses the explicit origin override. nip.io adds external DNS dependence; successful Metro connectivity does not prove API connectivity. Consumer must be bound to a device-reachable interface and network isolation/firewall must permit3000. VPNs may make Expo choose an unsuitable interface: inspect its advertised host and use an explicit reachable origin rather than modifying Expo internals. Automatic IPv6/tunnel inference is deliberately unsupported; override is the supported path.

The implementation, verification and delivery completed after this plan was approved. Final state is recorded in `REPORTS/TASK-mobile-dev-endpoint-resolution-implementation.md` and `REPORTS/TASK-mobile-dev-endpoint-resolution-verification.md`. User approval for the story and `release-next` merges was given on 2026-10-05. The release promotion is complete; no further implementation slice remains.

## Luna prompt

Continue from Brain Active Context and `REPORTS/TASK-mobile-dev-endpoint-resolution-plan.md`. You are the implementation worker. Reconcile refs from the owning roots and confirm actual Expo hostUri and Consumer reachability first. Implement this single slice on the specified feature/story topology: reuse Expo LAN discovery, choose Android nip.io versus iOS raw IP centrally, enforce the development override/failure contract, and preserve production and auth/commerce behavior. Run the named Bun/type/lint checks and both native read smokes without switching `.env`, duplicating runtimes or placing an order. Record exact evidence and present Brain's Verification Gate before cleanup/commit/docs reconciliation. Follow local story-merge approval gates; do not promote release-next.
