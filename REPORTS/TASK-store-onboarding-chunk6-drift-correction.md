# Task Report

## Title
Store onboarding rollout chunk 6 drift correction

## Phase
Follow-Up Correction

## Problem
The first Chunk 6 implementation introduced a local `/api/admin/users` route so the `/users` client page could fetch admin data. That worked tactically, but it drifted away from the repository’s existing client-hook -> server-action or server-page -> backend fetch patterns.

## Correction
- Removed the local `/api/admin/users` route.
- Re-anchored `/users` to a server-driven page:
  - the page resolves query params and fetches admin users on the server
  - the client component now only renders rows and pushes URL query changes for filters
- Kept the reusable filter UI, but removed backend orchestration from the client.

## Outcome
- `/users` now follows the existing repository direction more closely.
- The Chunk 6 visibility slice no longer introduces an extra internal API layer.
