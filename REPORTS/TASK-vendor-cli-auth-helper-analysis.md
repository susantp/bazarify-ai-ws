# Task Report

## Title
Vendor CLI auth helper analysis

## Problem Statement
Vendor runtime verification still depends too heavily on browser interaction. The repo needs a CLI-friendly authenticated path so future checks can verify protected vendor routes, SSR redirects, and response bodies without depending on manual login every time.

## Confirmed Facts
- Vendor login already uses the real backend credential flow via `/auth/vendor/login/credentials` in `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/login.ts`.
- Vendor user fetch uses the real authenticated endpoint `auth/vendor/user` in `/Users/apache/techbizz/bazzarify-vendor/src/modules/auth/domain/auth-actions.ts`.
- Vendor session authority is the signed `session` cookie created in `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`.
- Local development already exposes a dev-login credential path in the UI, but CLI verification still lacks a reusable artifact for authenticated HTTP checks.

## Root Cause Analysis
- The repository has a browser-facing dev-login shortcut but no CLI helper that can convert the same real auth flow into a signed session artifact for curl or scripted HTTP verification.
- That leaves a gap between “static checks” and “browser automation,” especially for SSR/protected-route verification.

## Solution Direction
- Add a vendor-local script that:
  - logs in through the real backend endpoint
  - fetches the real vendor user
  - signs the same `session` JWT shape the app uses
  - prints and optionally writes a curl-usable cookie/header artifact
- Keep it development-oriented and explicit; do not add fake token injection or bypasses.
