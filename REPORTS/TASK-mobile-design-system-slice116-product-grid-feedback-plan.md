# Mobile design-system Slice 116 — product-grid feedback plan

Date: 2026-09-24
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`

## Problem statement

Marketplace vendor product lists show a blank region when the query fails and no UI when a successful query returns no products. The existing owned `EmptyState` and `ErrorState` components are not wired into those list surfaces.

## Confirmed facts

- Vendor store product services use `fetchDataAndValidate` with the consumer-facing product response schema; these routes are not fixture-backed.
- `InfiniteProductGrid` is used by the vendor store lists, marketplace search,
  and the home “Just For You” card.
- `InfiniteProductGrid` currently renders an empty nested view for `isError` and defaults `ListEmptyComponent` to `null`.
- The design system already provides `EmptyState` and `ErrorState` components with optional actions.
- The vendor store uses the same grid in the store overview and products route.

## Assumptions

- Empty/error states should be data-driven components passed by the owning surface, keeping user copy and domain wording at the UI edge.
- Retry should call the existing React Query `refetch` function; it must not change query keys or API requests.

## Root cause analysis

The generic infinite product list handles loading and pagination, but its error branch was left as an empty placeholder and its empty-list fallback was `null`. Parent surfaces therefore had to handle errors inconsistently or showed no feedback.

## Affected modules

- `modules/core/components/InfiniteProductGrid.tsx` — accept and render an optional error-state component.
- Vendor product list composition — supply shared EmptyState/ErrorState views and a retry action for the vendor store.
- Focused tests for the state and retry contracts.

## Solution strategy

Keep the grid generic. Add an optional `listErrorComponent` alongside the existing `listEmptyComponent`; render it in the error branch. Create one small vendor-owned feedback composition that uses design-system `EmptyState` and `ErrorState`, and wire both vendor product lists to it. The error action invokes `queryResult.refetch`. Do not hardcode vendor copy in the generic grid or change loading/pagination behavior.

## Side effects

Vendor product lists gain visible empty and error feedback with an explicit
retry action. Search keeps its existing route-level error handling. The home
card's current state and key behavior is unchanged here and is tracked as a
separate follow-up. API, product schema, and query behavior remain unchanged.

## Verification steps

- Focused tests cover empty and error content, retry action, and grid rendering of the supplied error component.
- Run the declared Bun TypeScript/lint/format scripts and `git diff --check`.
- Follow the story topology: feature branch from current story, verify, commit and push feature, then merge and push story under the user's standing cycle approval. Keep `release-next` unchanged.
