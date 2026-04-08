# Task Analysis

## Title
Store-onboarding category selector redesign

## Problem Statement
The vendor store-onboarding settings route eagerly loaded up to 500 sellable categories during initial server render, then serialized that payload into a client-side picker. On resource-constrained production infrastructure, that design risks cold-route memory spikes and container restarts. The UI also conflated selected categories with the full searchable option universe.

## Confirmed Facts
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/settings/store-onboarding/page.tsx` fetched store types and all sellable categories on first render.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/store-actions.ts` loaded sellable categories through `actionGetCategories({ filter: { sellable: true }, perPage: "500", sort: "name" })`.
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/components/client/StoreOnboardingManagement.tsx` rendered the full category list inside a command-style picker and derived selected-category names from that same preloaded array.
- The backend categories index already supports filtering and pagination through `filter[name]`, `filter[sellable]`, `perPage`, and `page`.
- Existing onboarding store types already include the currently selected onboarding categories, so initial render does not need the entire sellable category universe to show current state.

## Root Cause Analysis
- The route optimized for implementation simplicity rather than memory footprint.
- Preloading the full category universe made local search easy, but forced first render to pay the cost of:
  - authenticated fetch
  - large payload parse
  - server-to-client serialization
  - hydration/render of a large picker list
- The UI model lacked a separation between:
  - selected categories
  - transient search results

## Solution Strategy
- Stop preloading global sellable categories on initial render.
- Preserve selected categories from the onboarding set as the initial source of truth.
- Fetch paginated sellable categories only when the admin searches in the picker.
- Keep save, bulk preview, and bulk apply behavior unchanged.
