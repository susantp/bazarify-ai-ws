# Task Analysis

## Title
Brain update for memory-efficient selection design

## Problem Statement
The store-onboarding selector redesign exposed a missing architectural rule in the workspace brain: frontend/admin surfaces, especially authenticated Next.js routes on constrained infrastructure, must avoid eagerly loading large option universes on initial render when the UI only needs current selections plus incremental discovery.

## Confirmed Facts
- The vendor store-onboarding route previously loaded up to 500 sellable categories on first render and passed them through the server-to-client boundary.
- That design created avoidable cold-route pressure from fetch, parse, serialization, and hydration costs.
- The backend already supported paginated, filtered category search, so the overfetch was a frontend data-loading decision rather than a backend capability constraint.
- Current brain docs already prefer summary-first contracts and separate detail payloads, but they do not explicitly state the corresponding UI/data-loading rule for large selection surfaces.

## Root Cause Analysis
- The brain documented canonical contracts and actor ownership, but not a practical performance constraint for how selection UIs should consume those contracts.
- Without that rule, it is too easy to implement “load everything and filter locally” pickers that work functionally but create avoidable memory spikes on small servers.

## Solution Strategy
- Add a frontend/server-render architectural rule favoring search-first or paginated discovery for large selectable datasets.
- Record the store-onboarding redesign as a behavior anchor for this pattern.
- Update change log and active task state so future work can reuse the rule directly.
