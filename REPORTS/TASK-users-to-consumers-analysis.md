# Task Report

## Title
Rename admin `/users` surface to `consumers`

## Phase
Analysis

## Problem Statement
The vendor admin sidebar exposes both `/users` and `/vendors`, but those routes represent different actor sets. The `/users` surface is actually an admin view over consumer accounts rather than a generic user concept, so the current naming weakens the sidebar information architecture.

## Confirmed Facts
- Vendor admin currently links `Users` to `/users`.
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/users/page.tsx` renders the admin visibility surface introduced in Chunk 6.
- The backend fetch contract remains `/auth/admin/users`, which is acceptable for this slice because the task is route/UI naming, not a backend actor-model rewrite.
- Backend and domain language elsewhere already use `consumer` as the canonical end-user actor term.

## Recommended Direction
- Rename the vendor admin route surface from `/users` to `/consumers`.
- Update visible labels and empty-state copy to use `Consumers`.
- Keep module internals and backend endpoints stable for now to avoid unnecessary churn.
