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

The ignored local `.env` may contain secrets; never commit it or copy secret
values into Brain documentation. Native development resolves the Consumer
origin from the LAN host Expo advertises in `Constants.expoConfig.hostUri`. It
uses the plain IPv4 host on iOS and `<IPv4>.nip.io` on Android, both on Consumer
port `3000`. Metro remains on port `8082`; its port is not reused for API
requests. `Platform.OS` selects the host format, so do not edit `.env` when
switching between Android and iOS.

For local native checks:

1. Start the consumer BFF on `3000` before launching the app.
2. Use the declared mobile scripts from
   `/Users/apache/techbizz/bazzarify/src/mobile/package.json`:

   ```bash
   bun run start
   bun run android
   bun run ios
   ```

3. Verify buyer behavior in an Android or iOS native runtime. Do not use the
   consumer web root or Expo web as a substitute for buyer verification.

`EXPO_PUBLIC_DEV_API_ORIGIN` may override automatic discovery for remote BFFs,
VPN-specific routing, tunnel/localhost Metro sessions, or IPv6 API hosts. Set
it to the reachable Consumer origin only; do not include credentials, an API
path, query, or fragment. The override is used as-is on both platforms and
does not receive a `.nip.io` suffix. Native development fails with
`DEV_API_ENDPOINT_UNRESOLVED` when Expo advertises no supported private IPv4
LAN host and no override is set, or `DEV_API_ENDPOINT_INVALID` when the
override is malformed. It does not fall back to stale per-platform `.env`
URLs. Non-development builds and web continue to use the configured
`EXPO_PUBLIC_ROOT_URL`, `EXPO_PUBLIC_AUTH_URL`, and `EXPO_PUBLIC_CONSUMER_URL`
values and their existing app defaults.

After the laptop joins a different network, restart Metro with `bun run start`
so Expo advertises the new LAN host, then reload the installed app. Existing
module-level API clients use the resolved origin at app startup; live network
roaming is not detected until restart/reload. Check the single sanitized
`DEV_API_ENDPOINT_RESOLVED` log for platform, source and origin when confirming
which development endpoint was selected.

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

When macOS reports `loginwindow` as frontmost, Device Hub desktop input
cannot take focus even if the host event permission check passes. Stop
retrying desktop activation. Use `simctl` for iOS inspection and the Android
procedure below for interactive native proof when either platform satisfies
the acceptance criteria. For an iOS-specific interaction or an OS prompt
that requires the user, request the specific action once.

### Android native verification while macOS is locked

Use the existing Android QA emulator and Metro even when macOS is locked.
Run ADB from the host using its absolute SDK path. Request host escalation if
the managed shell cannot reach the ADB server. The current SDK is at
`/Users/apache/Library/Android/sdk`.

```sh
android_sdk="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
"$android_sdk/emulator/emulator" -list-avds
"$android_sdk/platform-tools/adb" devices -l
```

Reuse the listed QA device if it is online. If none is running, start the
existing QA AVD with no desktop window and keep that process running.
The current host verified this with
`Pixel_3a_API_34_extension_level_7_arm64-v8a`.

```sh
"$android_sdk/emulator/emulator" -avd <listed-qa-avd> -no-window -no-audio -no-snapshot-save
```

Select its serial from `adb devices -l` and wait until
`adb -s <serial> shell getprop sys.boot_completed` returns `1`. Attach the
installed Bazarify development client to the running Metro on port 8082
with its current LAN address. For this project, supplying a loopback URL
through `adb reverse` can make automatic API resolution fail with
`DEV_API_ENDPOINT_UNRESOLVED`. Verify the sanitized
`DEV_API_ENDPOINT_RESOLVED` log and that the local Consumer endpoint
answers before running checkout.

```sh
"$android_sdk/platform-tools/adb" -s <serial> shell am start -a android.intent.action.VIEW \
  -d 'bazzarify://expo-development-client/?url=http%3A%2F%2F<host-LAN-IP>%3A8082' \
  -p com.techbizz.bazzarify
```

Use `adb shell uiautomator dump` or `adb exec-out screencap -p` to inspect
the app and `adb shell input` for interaction. Confirm the screen after each
action. This path completed native COD checkout and database reconciliation
while macOS was locked on 2026-11-26. On 2026-11-30 host ADB also captured the
Android screen and opened Account. The app's logged Consumer origin matched
the host LAN address and the Consumer service answered HTTP 200.

#### ADB reverse fallback for Android Consumer traffic

When the AVD cannot reach the current host LAN/nip.io Consumer origin but host
ADB can reach the running services, keep Metro's development-client connection
on the host LAN URL and forward only the Consumer port through ADB. Start the
declared Mobile script with the local Consumer origin override; the override's
loopback URL reaches the host only because of the matching ADB reverse rule.
Do not assume `127.0.0.1` reaches the host without that rule. This fallback
was verified on 2026-12-01 with the existing AVD, Metro on 8082 and Consumer on
3000 while the Mac desktop was unavailable.

```sh
"$android_sdk/platform-tools/adb" -s "$android_serial" reverse tcp:3000 tcp:3000
EXPO_PUBLIC_DEV_API_ORIGIN=http://127.0.0.1:3000 bun run start
```

Attach the existing development client to Metro using the current host LAN
address on port 8082. Confirm Metro logs
`DEV_API_ENDPOINT_RESOLVED` with `platform=android`,
`source=explicit-override` and the intended Consumer origin. Then verify an
app-owned screen fetch and the host Consumer response. `adb reverse --list`
confirms the emulator mapping. Prefer the ordinary automatic LAN discovery
when it works; remove the reverse rule after the verification session when it
is no longer needed.

A working ADB capture and input path establishes host access. A logged-out
screen, HTTP rejection, or failed user lookup belongs to app/API triage.
Request a Mac unlock only for a specific desktop action that failed and has
no approved fallback. Report the operation and observed failure.

#### Local synthetic buyer session

For Slice F, the reusable seeded QA buyer is
`slice-f-qa-20261130@iana.org`, UUID
`01a22c1e-47a7-7169-81a1-1628e313a1ad`. On 2026-12-01 its normal Android
login and authenticated Account lookup succeeded, and its order list included
`ORD-20261130-171628-7115a85a`. On 2026-12-05 the same owner completed one
fresh native COD checkout, producing `ORD-20261205-235314-f0e86bc9`; Android
Details/Tracking and authenticated Consumer tracking matched its persisted
promise and totals. These orders are proof fixtures; do not submit checkout
again to reproduce accepted evidence.

1. Open **Account** in the Android app. Reuse a signed-in local synthetic
   buyer if available. Otherwise use **Account → Login** with the recorded
   seeded QA buyer. Confirm the local backend/database target and exact buyer
   UUID before any fixture or credential operation.
2. If the existing seeded account's password is unusable, reset only that
   synthetic buyer in the local development database using Laravel Tinker.
   Generate a fresh disposable password at runtime and pass it to the Tinker
   process over stdin; do not put it in command arguments or environment
   variables, echo it, or retain it in files, shell history, logs, screenshots
   or Brain. Do not run this against a shared or non-local environment. Preserve
   the buyer UUID, address and orders. Then sign in through the normal Android
   **Account → Login** screen; do not bypass authentication or treat a database
   row/token creation alone as native sign-in proof.
3. Confirm Account shows the intended buyer and the authenticated
   `/api/v1/auth/user` lookup resolves to that same buyer. Keep credentials and
   tokens out of diagnostics. Do not enroll another buyer just because a
   password needs a local reset.
4. Before any separately authorized checkout, inspect the buyer's order list
   and persisted orders for an existing proof result. Reuse an accepted proof;
   submit only when the current task explicitly authorizes a new durable order,
   and never retry an ambiguous submission.
5. For an auth failure, capture the sanitized route, HTTP status and error
   classification. Trace the app request through Consumer's
   `/api/v1/consumers/auth/login/credentials` or
   `/api/v1/consumers/auth/register/credentials` to the matching backend route.
   After credential success, check Consumer's `/api/v1/auth/user` lookup.
   Identify the failing operation before retrying or requesting user action.

#### iOS Device Hub fallback

Device Hub accessibility enumeration can fail even while the Mac is unlocked
and the simulator works. If Computer Use returns `-10005 timeoutReached` for
Device Hub, check one ordinary Mac app to distinguish a Device Hub-specific
failure, then stop retrying that accessibility call. From the host, use
`xcrun simctl list devices booted` to identify the existing device and
`xcrun simctl io <UDID> screenshot <temporary-path>` to inspect its actual
screen. The repository's `bun run start` followed by `i` still opens the iOS
client; the accessibility failure is not evidence that Expo launch failed.
Use `simctl` for its supported app lifecycle, URL, and privacy operations.
`simctl io` has no tap command. The user authorized host interaction as the
fallback for this Device Hub failure. The tested host path below supports
actual input even when Device Hub's Computer Use enumeration fails. Follow
the active tool policy when selecting a host fallback; authorization does not
remove confirmation requirements for sensitive UI actions.

1. From the host, inspect the current Device Hub window with
   `CGWindowListCopyWindowInfo([.optionOnScreenOnly,.excludeDesktopElements],
   kCGNullWindowID)` and select its owner `Device Hub`. Capture that window with
   `screencapture -x -o -l <window-number> <temporary-path>`; `-o` excludes shadow.
2. Read the image's original dimensions with `sips -g pixelWidth -g pixelHeight`.
   Convert an observed image target into desktop points using the current
   window bounds: `screenX = bounds.X + imageX * bounds.Width / imageWidth`,
   and the equivalent Y formula. Use original image pixels, not a resized chat
   preview. Do not reuse the example coordinates below after window movement.
3. Check host input permission, activate Device Hub, verify foreground focus,
   and deliver the event **in the same host process**. A separate activation
   command can lose focus before the click; a click may then hit Codex instead.
   This guarded command was tested for Home → Cart and Cart → Home:

```sh
# Replace 884 331 with coordinates from the current window capture.
swift - 884 331 <<'SWIFT'
import AppKit
import CoreGraphics
let args = Array(CommandLine.arguments.suffix(2))
guard args.count == 2, let x = Double(args[0]), let y = Double(args[1]) else {
    fatalError("Supply observed screen x y")
}
guard CGPreflightPostEventAccess() else { fatalError("Host input permission missing") }
guard let app = NSRunningApplication.runningApplications(withBundleIdentifier: "com.apple.dt.Devices").first else {
    fatalError("Device Hub not running")
}
guard app.activate(options: [.activateAllWindows]) else { fatalError("Activation failed") }
Thread.sleep(forTimeInterval: 1)
guard NSWorkspace.shared.frontmostApplication?.bundleIdentifier == app.bundleIdentifier else {
    fatalError("Device Hub did not take focus")
}
let point = CGPoint(x: x, y: y)
let source = CGEventSource(stateID: .hidSystemState)
for kind in [CGEventType.mouseMoved, .leftMouseDown, .leftMouseUp] {
    CGEvent(mouseEventSource: source, mouseType: kind, mouseCursorPosition: point, mouseButton: .left)?.post(tap: .cghidEventTap)
    Thread.sleep(forTimeInterval: 0.1)
}
Thread.sleep(forTimeInterval: 1)
print("Delivered input at", point)
SWIFT
```

4. Capture a fresh native `simctl` screenshot and inspect the resulting screen.
   Event delivery or a passing permission probe alone is not proof of a tap.
   If input permission is false, request the specific macOS Accessibility grant
   once; do not bypass macOS consent. On 2026-09-30 the host permission was true
   and actual forward/back navigation passed despite continuing AX timeouts.

Do not restart Metro or rebuild the app to repair Device Hub accessibility.
The working fallback solves the verification interaction blocker; it does not
claim that Device Hub's AX enumeration bug is repaired. Evidence:
`REPORTS/TASK-tenant-store-commerce-operations-verification.md` → Slice F iOS
host access and Device Hub recovery.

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
- If native API calls fail, inspect `hostUri` and
  `DEV_API_ENDPOINT_RESOLVED`, check the resolved raw-IP/`.nip.io` address from
  the device, and confirm Consumer is reachable on `3000`. For tunnel,
  localhost, VPN-specific, or IPv6 routing, set
  `EXPO_PUBLIC_DEV_API_ORIGIN`; do not restore manual platform URL blocks.
- For the macOS 27 native visual flow, follow “Reuse the running native
  runtime” above before starting or rebuilding anything.
- If the package script itself changed, treat the current `package.json` as the
  authority and update this runbook in the same Brain change.

## Related authority

- Sibling identity and roots: `CORE/SOURCE_OF_TRUTH.md`
- Vendor-authenticated browser checks: `RUNBOOKS/vendor-runtime-verification.md`
- Native ownership boundary: `CORE/ROUTE_MAP_MOBILE.md`
- Consumer proxy boundary: `CORE/ROUTE_MAP_CONSUMER.md`
