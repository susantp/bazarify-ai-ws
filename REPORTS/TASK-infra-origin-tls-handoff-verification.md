# Infra origin TLS handoff — verification

## Problem statement

Provide a cross-machine handoff for the Infra TLS question without changing
Infra, production, credentials, historical reports, or memory.

## Confirmed facts

- At handoff, `bazzarify-config` is the active/latest Infra line; no
  `release-next` promotion was performed.
- A Cloudflare Origin CA certificate and matching private key are tracked. The
  certificate public SHA-256 fingerprint is recorded in the canonical Infra
  runtime handoff.
- Production use remains unknown. Existing evidence is local-only; no documented
  authorized read-only production-origin procedure or deployment record was
  found. A Cloudflare edge certificate does not establish the origin certificate.
- The user canceled all `pgdata.tar.gz` inspection/restore/query work. Do not
  resume without separate authorization.

## Assumptions

None. Recheck configured refs and approved access documentation before any
future verification.

## Root cause analysis

The runtime runbook had local startup guidance but no durable handoff for
production origin certificate status, evidence limits, or the archive-work
cancellation.

## Affected modules

Brain Infra route map and existing local sibling runtime runbook. No sibling
repository or service changed.

## Solution strategy

Add the concise status and safe read-only decision path to the existing runtime
runbook and point to it from the Infra route map. Record the archive cancellation
without resuming its investigation.

## Side effects

Documentation only. No memory, historical report, Infra file, production
resource, credential, or temporary resource changed.

## Verification steps

- Check the route map points to the canonical runbook section.
- Confirm the public fingerprint, unknown production status, edge/origin
  distinction, authorization boundary, and archive cancellation are present.
- Run `git diff --check` and inspect the exact documentation diff.
