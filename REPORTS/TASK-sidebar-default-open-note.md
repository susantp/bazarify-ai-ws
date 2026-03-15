# Sidebar Default Open Note

## Decision
- Vendor desktop sidebar default-open state is intentionally `false` in `/Users/apache/techbizz/bazzarify-vendor/src/components/ui/sidebar.tsx`.

## Reason
- The overlay sidebar pattern now preserves content width instead of pushing the page.
- Starting collapsed better fits that pattern and reduces initial visual crowding on data-dense admin/vendor pages.

## Scope
- This is a vendor UI behavior preference, not a cross-repo architecture rule.
