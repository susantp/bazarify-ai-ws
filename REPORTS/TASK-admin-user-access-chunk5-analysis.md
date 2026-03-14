# Task Report

## Title
Admin user access roadmap chunk 5 navigation and IA cleanup

## Phase
Analysis

## Problem Statement
The current platform-admin user list/detail flow still lives under `consumers`, which is too narrow for the actual authority model. Backend truth is canonical `users`, and the current route naming makes the UI sound actor-specific even though the platform-admin surface is intended to become role-filtered global user management.

## Confirmed Facts
- Backend canonical entity naming remains `users`.
- The current vendor/admin surface is still mounted at `/consumers` and `/consumers/[uuid]`.
- The current sidebar still exposes the entry as `Consumers`.
- Earlier discussion already accepted that this should be corrected as a follow-up instead of blocking the previous chunks.

## Recommended Direction
- Move the current super-admin surface from `/consumers` to `/users`.
- Rename the sidebar entry from `Consumers` to `Users`.
- Keep the current summary/detail behavior otherwise unchanged for this chunk.
- Preserve backend authority and keep future role/status narrowing inside the page, not in the route name.
