# Local Sibling Runtime Startup

Date: 2026-09-25

This runbook is the canonical local startup and endpoint-selection procedure
for the Bazarify web siblings and the native buyer app. It prevents agents from
inventing parallel startup commands or pointing the native app at the wrong
service.

## Runtime ownership

- `bazzarify-vendor` is the vendor web portal and runs on local port `3001`.
- `bazzarify-consumer` is the consumer proxy/BFF and response-schema boundary;
  it runs on local port `3000`.
- `bazzarify-app` is the native buyer UI. Its native runtime uses Metro on
  port `8082` and communicates through the consumer BFF:
  `mobile → consumer → api`.
- The consumer root is not the buyer UI. Buyer product, cart, checkout, and
  order verification belongs to Android/iOS native runtime in `bazzarify-app`.

## Canonical web startup

Always inspect the target sibling's `package.json` before starting it and use
its declared script. Port overrides are passed through the script; do not
replace the script with a hand-written `next dev`, `bunx next dev`, or another
custom server command.

From `/Users/apache/techbizz/bazzarify/src/vendor`:

```bash
bun run dev -- --port 3001
```

From `/Users/apache/techbizz/bazzarify/src/consumer`:

```bash
bun run dev -- --port 3000
```

Verify the listeners before browser or native checks:

```bash
curl -I http://localhost:3001
curl -I http://localhost:3000
```

The vendor root may return a login redirect. The consumer root may return its
under-construction proxy landing page. Those responses still confirm that the
correct processes are bound; API and authenticated route checks must target
their actual paths.

## Bun-only JavaScript and TypeScript tooling

Use each sibling's declared Bun scripts (`bun run <script>`), `bunx` for
package executables, and Bun's built-in test API from `bun:test`. Do not replace
these with `node`, `node:test`, `node:assert`, `npm`, or `npx`; Node-compatible
imports inside the application do not authorize switching the project's
tooling or test runner. Keep Bun test files outside Next.js production
typechecking when its compiler cannot resolve Bun's test-only module.

## Native app endpoint selection

The local-only `/Users/apache/techbizz/bazzarify/src/mobile/.env` is the configuration
authority for the native app's API endpoints. It is ignored and may contain
secrets; never commit it or copy secret values into Brain documentation.

The file intentionally keeps one platform block active at a time, with the
same three variable names for each target:

```text
ANDROID (currently active for the local device/emulator)
EXPO_PUBLIC_ROOT_URL=http://<CURRENT_HOST_LAN_IP>.nip.io:3000/api/v1
EXPO_PUBLIC_CONSUMER_URL=http://<CURRENT_HOST_LAN_IP>.nip.io:3000/api/v1/consumers
EXPO_PUBLIC_AUTH_URL=http://<CURRENT_HOST_LAN_IP>.nip.io:3000/api/v1/auth

IOS (currently commented; use the host-LAN address for the simulator/device)
#EXPO_PUBLIC_ROOT_URL=http://<CURRENT_HOST_LAN_IP>:3000/api/v1
#EXPO_PUBLIC_CONSUMER_URL=http://<CURRENT_HOST_LAN_IP>:3000/api/v1/consumers
#EXPO_PUBLIC_AUTH_URL=http://<CURRENT_HOST_LAN_IP>:3000/api/v1/auth

LIVE (currently commented; remote consumer proxy)
#EXPO_PUBLIC_ROOT_URL=https://consumer.bazarify.com.np/api/v1
#EXPO_PUBLIC_CONSUMER_URL=https://consumer.bazarify.com.np/api/v1/consumers
#EXPO_PUBLIC_AUTH_URL=https://consumer.bazarify.com.np/api/v1/auth
```

For local native checks:

1. Start the consumer BFF on `3000` before launching the app.
2. Activate only the endpoint block matching the target platform; preserve the
   other blocks as comments.
3. Use the declared mobile scripts from
   `/Users/apache/techbizz/bazzarify/src/mobile/package.json`:

   ```bash
   bun run start
   bun run android
   bun run ios
   ```

4. Verify buyer behavior in an Android or iOS native runtime. Do not use the
   consumer web root or Expo web as a substitute for buyer verification.

The Android `nip.io` hostname resolves the development machine address for the
device/emulator. The iOS block uses the plain LAN address because the target
simulator/device may not resolve the Android-oriented hostname consistently.
The live block must remain commented during local development. The address in
`.env` is local configuration: compare it with the current host LAN address
before native verification; never treat the example above as the current
address or copy it into a local `.env`.

## Reuse the running native runtime

Before starting Metro, request `http://localhost:8082/status`. If it reports
`packager-status:running`, identify and reuse the existing mobile Metro
process. Do not launch another `bun run start`, move to another port, or kill
the process without first identifying its owner. For JavaScript or styling
changes, use the existing Metro terminal and press `r` to reload the app; a
native rebuild is not needed.

On this host's macOS 27 setup, use Device Hub to select and open the existing
iOS device/app. The Expo `bun run ios` / `bun run start` then `i` flow opens the
Device Hub handoff. If the device shows Expo's development-server list, select
the Bazarify server; if iOS asks whether to open Bazarify, accept that prompt.
Do not search for or launch the old standalone Simulator app when Device Hub
already shows the device. The current iOS build helper still prints that old
fallback when it finds no booted device; open/select the device in Device Hub
first, then use the repository helper.

If the host reports locked or an OS permission/open prompt blocks inspection,
ask the user for the specific unlock/tap action once, then continue with the
same device and Metro process. Do not repeat bridge/simulator discovery loops
while the host remains locked, and do not mark the obscured screen visually
verified.

## Native rebuild boundary

- JavaScript, style, and design-system component edits use the installed
  development client plus the existing Metro reload.
- Expo SDK, native dependency, config-plugin, or generated native project
  changes can make the installed development client stale. Rebuild and
  reinstall using the existing helpers from the mobile repository root:
  `bash scripts/ios-build-steps-dev.sh` or
  `bash scripts/android-build-steps-dev.sh`. These are build helpers, not
  `package.json` scripts; `bun run ios` and `bun run android` only launch Expo
  for an existing native client. The iOS clean prebuild runs CocoaPods as part
  of its helper. Confirm the native module is present in `app.config.ts` before
  rebuilding. A `Cannot find native module` message after a native dependency
  change is a stale-client/build signal to check, not a reason to rewrite
  screen code first.
- Android's verified build failed under host JDK 27 and passed with JDK 17
  scoped to that build. Keep the selection scoped; do not change global Java
  configuration.
- The native helper comments use Bun for Metro commands and Device Hub for the
  iOS no-device recovery. `bun run ios` and `bun run android` still launch Expo
  for an existing native client; the helper scripts build native binaries.

## Mobile tooling baseline

The current package scripts are Bun-owned. Use `bun run lint`, not a guessed
standalone ESLint invocation. Historical SDK 54 lint reports show an ESLint
9/AJV `missingRefs` / `defaultMeta` crash before source linting; that is not the
current baseline. The latest full check on the SDK 57 stack had zero lint
errors (14 warnings) and Expo Doctor passed 18/18. If the old crash returns,
capture the current package versions and full `bun run lint` output and
diagnose that installed toolchain before carrying forward a baseline waiver.

## Recovery

- If a requested port is occupied, inspect the owning process and repository
  before stopping it. Do not silently move the service to another port.
- If native screens show a proxy 404 or the wrong HTML app, first verify that
  port `3000` is the consumer BFF rather than the vendor server.
- If native API calls fail, check the active `.env` platform block, the host
  address reachable from the device/simulator, and the consumer BFF before
  changing application code.
- For the macOS 27 native visual flow, follow “Reuse the running native
  runtime” above before starting or rebuilding anything.
- If the package script itself changed, treat the current `package.json` as the
  authority and update this runbook in the same Brain change.

## Related authority

- Sibling identity and roots: `CORE/SOURCE_OF_TRUTH.md`
- Vendor-authenticated browser checks: `RUNBOOKS/vendor-runtime-verification.md`
- Native ownership boundary: `CORE/ROUTE_MAP_MOBILE.md`
- Consumer proxy boundary: `CORE/ROUTE_MAP_CONSUMER.md`
