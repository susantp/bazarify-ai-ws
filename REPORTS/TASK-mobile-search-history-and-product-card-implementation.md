# Mobile Search History And Product Card Implementation

## Decisions
- mobile search history is backend-owned, not app-owned
- anonymous actor continuity is allowed, but the anonymous actor id must be minted by backend and only cached by the app after backend returns it
- authenticated users use their own user-scoped search history and do not depend on anonymous actor ids
- recent-search persistence stays synchronous in Redis because it is a tiny authoritative write and does not justify queue indirection
- product card visual cleanup is app-side presentation work, but the reusable card remains one shared component instead of multiple drifting copies

## Backend
- added consumer search history storage in Redis through a dedicated service
- added consumer search history endpoints for:
  - list
  - remember
  - remove
  - clear
- anonymous actor ids are now minted on backend when no actor id is provided
- authenticated user history stays isolated from anonymous actor history

## Consumer Proxy
- added authenticated/anonymous-capable proxy routes for `/api/v1/consumers/search/history`
- proxy forwards:
  - `x-api-token` when authenticated
  - `x-actor-id` when an anonymous actor id already exists on device
- proxy validates the canonical payload shape including returned actor context

## Expo App
- replaced the hardcoded search-history array with backend-driven history actions/hooks
- app now stores only the backend-issued anonymous actor id for continuity
- search submit writes history in a fire-and-forget way so navigation is not blocked
- search screen now supports:
  - list
  - clear all
  - remove one
  - replay an entry
- consolidated category/search grid cards onto the shared product card and improved:
  - image framing
  - width behavior
  - spacing
  - title clamping
  - inventory badge presentation
