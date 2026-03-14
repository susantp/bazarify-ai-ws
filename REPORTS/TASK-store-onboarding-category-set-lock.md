# Task Implementation

## Title
Store onboarding category set lock

## Locked Input
- Locked source: `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TEMPLATE-store-onboarding-default-category-set.md`
- Lock state: accepted as governed design input on 2026-03-15

## Locked Decisions
- Onboarding default categories are DB-backed and scoped by store type.
- Multiple onboarding sets exist by store type; one applicable set is used for the selected store type.
- Store creation must select a store type from DB-backed options.
- Vendor UI previews assigned categories for the selected type using summary + expandable detail.
- Categories are assigned synchronously during store creation in the same application service.
- Interrupted product-authoring flows return to intended route after store creation.
- Direct store creation lands on a success screen with assigned categories and CTA to create product.
- Superadmin manages one active onboarding set per store type.
- Changes to onboarding defaults affect future stores only unless explicitly bulk-applied.
- Per-store category removal uses inactive/disabled semantics rather than destructive removal.
- Product authoring remains blocked for zero-category stores, including legacy stores until remediated.
- Admin discovery should surface store/onboarding state from `/users` with reusable filtering/data-grid capability.

## Outcome
- The questionnaire should now be treated as locked design input rather than open-ended working notes.
