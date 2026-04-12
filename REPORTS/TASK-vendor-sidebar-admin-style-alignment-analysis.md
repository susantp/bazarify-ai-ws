# Analysis

- Scope is limited to the vendor Next.js app sidebar chrome.
- Existing sidebar interactions already flow through shared sidebar tokens in `/Users/apache/techbizz/bazzarify-vendor/src/components/ui/sidebar.tsx`.
- The vendor sidebar still used light sidebar tokens plus extra per-item classes in `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`.
- The requested admin-like treatment can be achieved cleanly by updating sidebar design tokens in `/Users/apache/techbizz/bazzarify-vendor/src/app/globals.css` and removing redundant local overrides.

## Decision

- Use sidebar token changes as the source of truth.
- Keep the hover/active inversion behavior in the shared sidebar component instead of adding one-off color classes.
