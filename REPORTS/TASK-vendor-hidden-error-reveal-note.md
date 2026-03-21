# Vendor Hidden Error Reveal Note

Date: 2026-03-22

## Rule
- When vendor runtime testing only shows a generic segment fallback, reveal the hidden failure with narrow logs before making further architectural assumptions.

## Preferred Log Points
- route page bootstrap
- server action or transport wrapper used by that route
- route-local error boundary

## Why
- the generic fallback text often hides the real source:
  - stale compile failure
  - server redirect/throw
  - payload-shape issue
  - post-bootstrap exception
- one reload with targeted logs is usually higher signal than multiple speculative patches

## Current Example
- Product edit route initially looked like a `use(undefined)` problem.
- Targeted logging plus clean dev-server restart exposed the real blockers:
  - stale CSS compile failure
  - stale generated build artifacts under the repo root
