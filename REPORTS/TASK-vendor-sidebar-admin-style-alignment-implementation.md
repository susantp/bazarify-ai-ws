# Implementation

- Updated vendor light-theme sidebar tokens in `/Users/apache/techbizz/bazzarify-vendor/src/app/globals.css`:
  - base sidebar background now uses the brand color
  - sidebar foreground now uses white
  - accent surface now uses white with brand-colored text
  - border/ring values were adjusted to stay legible against the stronger base color
- Removed local `SidebarContent` and `SidebarMenuItem` color overrides from `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx` so the shared sidebar component owns hover and active styling.
- Added `font-medium` to `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/SidebarMenuButton.tsx` to better match the stronger admin-like treatment.
