# Local Sibling Runtime Startup Configuration

Date: 2026-08-29

## Problem statement

Agents could restart the vendor and consumer siblings with invented commands or
wrong ports, and native verification could use the wrong platform API endpoint
block. The durable Brain guidance did not provide one shared runtime authority.

## Confirmed facts

- `bazzarify-vendor/package.json` declares `dev`; the required local port is
  `3001`.
- `bazzarify-consumer/package.json` declares `dev`; the required local port is
  `3000`.
- `bazzarify-app/package.json` declares `start`, `android`, and `ios` scripts;
  Metro uses `8082`.
- The ignored mobile `.env` contains separate Android, iOS, and LIVE blocks for
  `EXPO_PUBLIC_ROOT_URL`, `EXPO_PUBLIC_CONSUMER_URL`, and
  `EXPO_PUBLIC_AUTH_URL`. Android local endpoints target the consumer BFF on
  `3000`; iOS and LIVE blocks are intentionally commented in the current local
  configuration.
- The native buyer UI is owned by `bazzarify-app`; `bazzarify-consumer` is the
  proxy/BFF and schema boundary.

## Assumptions

- Port overrides remain supported by the current Next.js `dev` scripts through
  argument passthrough.
- The platform URL blocks remain the local environment authority unless the
  mobile repository changes its configuration mechanism.

## Root cause analysis

The startup contract and native endpoint-selection contract were distributed
between package manifests and an ignored environment file without a single
Brain runbook linking them to the repository ownership rules.

## Affected modules

- Brain runtime governance and route maps.
- Vendor and consumer local development processes.
- Native mobile local API configuration and runtime verification.

## Solution strategy

Create one shared runtime runbook, bind agents to declared package scripts,
record the exact local port topology, and document platform-specific endpoint
selection without persisting environment secrets. Keep vendor-specific browser
auth details in the existing vendor runbook.

## Side effects

No sibling application code, package manifest, lockfile, or mobile `.env` was
changed. The Brain active checkpoint now reflects the current P7 runtime state.

## Verification steps

- Read the vendor, consumer, and mobile `package.json` scripts.
- Read the current mobile `.env` platform blocks without copying secrets.
- Confirm route maps point to the shared runbook.
- Confirm the runbook commands and ports match the live local topology.
- Run `git diff --check` and inspect Brain status before any commit.
