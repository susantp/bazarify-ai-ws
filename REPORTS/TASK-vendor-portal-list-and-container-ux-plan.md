# Vendor portal list and container UX — plan

## Problem statement

Vendor portal pages use inconsistent content width and several list tables expose secondary record fields that make the viewport feel stretched.

## Confirmed facts

- `PageContainer` is the shared shell for the vendor portal's authenticated pages.
- The main list surfaces are vendors/users, products, categories, orders, product imports, and sliders.
- Vendor table column identity was previously susceptible to duplicate keys when shared and feature-specific columns were composed.
- Detail routes already provide the place for secondary record information.

## Assumptions

- A responsive Tailwind container is appropriate for all `PageContainer` surfaces; tables retain their own local overflow behavior.
- Product/category/order list reductions should retain fields needed for scanning, filtering decisions, status/action decisions, and navigation.

## Root cause analysis

The shared page shell did not enforce a default content width, while list definitions accumulated timestamps, ownership, and payment metadata that belong in detail views or are not needed for the primary list decision.

## Affected modules

- Vendor shared page shell: `src/modules/core/components/server/PageContainer.tsx`.
- Category/product pages and order list table columns.
- Brain UI information-architecture and table-density guidance.

## Solution strategy

- Make the shared page shell containerized by default, with an explicit opt-out available for a genuinely full-bleed surface.
- Keep only decision-useful list columns: identity, category/sku, status, progress, totals, dates where operationally meaningful, and actions.
- Preserve detail-page fields and local table scrolling.

## Side effects

- All pages using `PageContainer` receive the same responsive horizontal insets and breakpoint-based max width.
- Category/product/order list payloads are unchanged; only their projections change.

## Verification steps

- Prettier and TypeScript checks for touched vendor files.
- Duplicate-key audit across all modified column arrays.
- Confirm no server-side API/schema contract changes are required.
- Build/type-check residuals must be distinguished from pre-existing unrelated errors.
