# Task Report

## Title
Sidebar drawer behavior cleanup

## Phase
Analysis

## Problem Statement
The desktop vendor sidebar currently reserves layout width through the shared sidebar gap element. When the sidebar expands or changes collapse mode, the main content area shifts horizontally, which is especially poor when wide admin tables are visible.

## Confirmed Facts
- The shared sidebar primitive lives at `/Users/apache/techbizz/bazzarify-vendor/src/components/ui/sidebar.tsx`.
- Desktop behavior currently reserves width through `sidebar-gap` and uses a fixed sidebar container.
- The auth layout at `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/layout.tsx` renders the sidebar and main content in one flex row.
- The preferred UX direction already recorded in the brain is overlay/drawer behavior on desktop so the main content width stays stable.

## Recommended Direction
- Keep the desktop sidebar container fixed/overlay.
- Remove the desktop gap reservation that pushes page content horizontally.
- Give the auth layout a stable content frame that does not depend on sidebar width.
- Reuse the existing sidebar primitive rather than building a second drawer system.
