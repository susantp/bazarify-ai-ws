# Task Report

## Title
Vendor browser auth helper analysis

## Problem Statement
CLI auth verification is now available, but UI-level vendor verification still lacks a browser-capable local path for login, hydration, client transitions, and form interaction checks.

## Confirmed Facts
- Local vendor runtime already exposes a `Dev Login` button in development mode.
- The new CLI auth helper is suitable for SSR/protected-route checks but cannot verify browser interaction or client-side behavior.
- The user explicitly allowed adding the required browser-capable driver as a development dependency.

## Root Cause Analysis
- The repo had no browser automation dependency or reusable local script to drive authenticated vendor UI checks.
- That left a gap between HTTP/session verification and actual user-behavior verification.

## Solution Direction
- Add a browser automation dependency in the vendor repo.
- Add a small verification script that:
  - opens the live local vendor app
  - authenticates through the development login path
  - verifies an authenticated vendor UI route
- Document this as the browser-side complement to the CLI auth helper.
