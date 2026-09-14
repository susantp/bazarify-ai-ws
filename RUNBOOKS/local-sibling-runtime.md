# Local Sibling Runtime Startup

Date: 2026-08-29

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

## Native app endpoint selection

The local-only `/Users/apache/techbizz/bazzarify/src/mobile/.env` is the configuration
authority for the native app's API endpoints. It is ignored and may contain
secrets; never commit it or copy secret values into Brain documentation.

The file intentionally keeps one platform block active at a time, with the
same three variable names for each target:

```text
ANDROID (currently active for the local device/emulator)
EXPO_PUBLIC_ROOT_URL=http://192.168.11.65.nip.io:3000/api/v1
EXPO_PUBLIC_CONSUMER_URL=http://192.168.11.65.nip.io:3000/api/v1/consumers
EXPO_PUBLIC_AUTH_URL=http://192.168.11.65.nip.io:3000/api/v1/auth

IOS (currently commented; use the host-LAN address for the simulator/device)
#EXPO_PUBLIC_ROOT_URL=http://192.168.11.65:3000/api/v1
#EXPO_PUBLIC_CONSUMER_URL=http://192.168.11.65:3000/api/v1/consumers
#EXPO_PUBLIC_AUTH_URL=http://192.168.11.65:3000/api/v1/auth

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
The live block must remain commented during local development.

## Recovery

- If a requested port is occupied, inspect the owning process and repository
  before stopping it. Do not silently move the service to another port.
- If native screens show a proxy 404 or the wrong HTML app, first verify that
  port `3000` is the consumer BFF rather than the vendor server.
- If native API calls fail, check the active `.env` platform block, the host
  address reachable from the device/simulator, and the consumer BFF before
  changing application code.
- If the package script itself changed, treat the current `package.json` as the
  authority and update this runbook in the same Brain change.

## Related authority

- Sibling identity and roots: `CORE/SOURCE_OF_TRUTH.md`
- Vendor-authenticated browser checks: `RUNBOOKS/vendor-runtime-verification.md`
- Native ownership boundary: `CORE/ROUTE_MAP_MOBILE.md`
- Consumer proxy boundary: `CORE/ROUTE_MAP_CONSUMER.md`
