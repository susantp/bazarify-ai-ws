# Task Report

## Title
Admin user access roadmap chunk 1 access matrix

## Phase
Analysis

## Problem Statement
The current backend admin user index is a broad global list available to both `super-admin` and `admin`, and the vendor/admin UI now exposes a `Consumers` surface without a locked policy for actor visibility, detail scope, or action scope.

## Confirmed Facts
- Backend role authority currently recognizes:
  - `super-admin`
  - `admin`
  - `vendor`
  - `consumer`
- Current backend user index endpoint allows both `super-admin` and `admin`.
- Current vendor/admin `Consumers` page still fetches the broad backend `users` index contract.
- Backend should keep `users` as the canonical cross-role entity.
- UI surfaces may use narrower actor labels than backend entity naming.

## Key Tension
- Platform administration needs broad user visibility.
- Vendor operations should not become a global consumer directory.
- Query shape should stay summary-first in lists and load richer data only on detail pages.

## Recommended Direction
- Lock an explicit access matrix before authorization and UI refactors.
- Treat `super-admin` as the default global user-management authority.
- Treat vendor as transaction-scoped only, not directory-scoped.
- Leave whether `admin` matches `super-admin` or is reduced as an explicit product-policy decision instead of an accidental implementation side effect.
