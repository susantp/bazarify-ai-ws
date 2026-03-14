# Task Report

## Title
Admin user access roadmap chunk 4 detail surface split

## Phase
Analysis

## Problem Statement
The platform-admin user list is now authorization-scoped and summary-first, but it still has no drill-down path for inspecting a specific actor. Richer identity, store, and actor-specific context should not be pushed back into the list payload; it should live on separate detail surfaces.

## Confirmed Facts
- Backend canonical entity naming remains `users`.
- The current roadmap intentionally keeps list surfaces summary-first.
- The current `consumers` route-home is a known deferred IA correction and should not be coupled to the first detail-page slice.
- Actor-specific detail needs diverge:
  - consumer detail should focus on end-user profile context
  - vendor detail should include store-facing context

## Recommended Direction
- add super-admin-only detail endpoints/pages without broadening list payloads
- keep detail loading on demand from a selected row
- split detail rendering by actor context rather than making one overloaded admin profile page
