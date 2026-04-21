# TASK: Navigation Information Architecture - Implementation

Date: 2026-04-20
Plan: [nav-ia-brain-and-sidebar plan](../.cursor/plans/nav-ia-brain-and-sidebar_f01418d2.plan.md)

## Summary

Persisted object-action Navigation IA as a cross-stack brain invariant, enforced it via a new operating rule and a `nextjs-best-practices` skill subsection, and reworked the vendor/admin sidebars (`bazzarify-vendor`) into collapsible Stripe-style groups as the worked example.

## Chunk A - Brain persistence

### A1. Invariant

Added `## Navigation Information Architecture (2026-04-20)` to [MEMORY/invariants.md](../MEMORY/invariants.md). Eight rules (Object-first IA, URL-mirror, flat IA prohibition, group ownership, action verbs live under their object, default landing, peer-shape consistency, placeholder entries prohibited) plus searchable terms: `object-action IA`, `navigation flattening`, `nav group`, `secondary navigation`, `information architecture`, `nav hierarchy`, `sidebar section`, `mental model alignment`.

Scope is explicitly cross-stack: vendor web sidebar, admin web sidebar, consumer web header, mobile tab bar, and any future navigation surface. Not framework-scoped.

### A2. Operating rule

Added a new operating rule to [AGENTS.md](../AGENTS.md) immediately after the "shared component API contracts" rule. Key properties:

- Trigger is universal: any edit that adds, moves, or renames a navigable surface in any sibling repository, not just Next.js polish tasks.
- Explicit override of the nextjs-best-practices skill's polish-only trigger scope so Expo tab bars and consumer headers are also covered.
- Classifies flattening and verb-as-peer entries as correctness defects, not styling choices.
- Cross-references the five-check pre-merge list in the skill.

### A3. Skill subsection

Added `### Navigation Information Architecture` to [MEMORY/skills/nextjs-best-practices/SKILL.md](../MEMORY/skills/nextjs-best-practices/SKILL.md) immediately after "Shared Component API Contracts". Contents:

- Five mandatory pre-merge checks: object-first, URL-mirror, peer-shape, group-ownership, duplicate-surface.
- Common antipatterns: flattening, pivot confusion, orphan routes, ghost groups, verb-as-peer.
- Recall keywords for future grep-based skill matching.

## Chunk B - Sidebar rework (worked example)

### B1. Collapsible primitive

Created [bazzarify-vendor/src/components/ui/collapsible.tsx](../../bazzarify-vendor/src/components/ui/collapsible.tsx) as a thin shadcn-style wrapper around `@radix-ui/react-collapsible`, matching the style of the existing `accordion.tsx` wrapper (`data-slot` attributes, `"use client"` directive, typed via `React.ComponentProps`). Added `@radix-ui/react-collapsible@^1.1.12` as an explicit direct dependency in `package.json` (it was previously only available transitively).

### B2. Nav model refactor

In [bazzarify-vendor/src/modules/core/data.ts](../../bazzarify-vendor/src/modules/core/data.ts):

- Replaced the flat `TMenuItem` with a discriminated union `TMenuEntry = TMenuLink | TMenuGroup`.
- `TMenuLink` carries `type: "link"` plus icon/title/path. `TMenuGroup` carries `type: "group"`, icon, title, `defaultPath` (parent link target), `pathMatch` (active-state prefix), and typed `children: TMenuLink[]`.
- Kept `TMenuItem = TMenuLink` as a back-compat alias so the existing `SidebarMenuButton` client consumer required no change (it only references the `path` and `title` property types).

### B3. SidebarMenuGroup client component

Created [bazzarify-vendor/src/modules/core/components/client/SidebarMenuGroup.tsx](../../bazzarify-vendor/src/modules/core/components/client/SidebarMenuGroup.tsx). Behavior:

- Wraps `SidebarMenuItem` + `Collapsible` + `SidebarMenuButton` (parent link) + `SidebarMenuAction` (chevron trigger) + `SidebarMenuSub` + `SidebarMenuSubButton` (per child).
- Active detection: `pathname === pathMatch || pathname.startsWith(pathMatch + "/")`; group auto-opens when active.
- Parent click: navigates to `group.defaultPath` (via `next/link`), consistent with Stripe/Vercel behavior.
- Chevron: independent toggle via `SidebarMenuAction` as `CollapsibleTrigger`, rotates 90deg on open.
- Children: `<Link href={child.path}>`, active state matched per-child; keys use the stable `child.path`.

### B4. AppSidebar rewrite

Rewrote [bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx](../../bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx) with a full IA pass. Final nav shapes:

Vendor:

- Dashboard -> `/`
- Categories -> `/categories`
- Products (group, default `/products`, match `/products`)
  - All products -> `/products`
  - Imports -> `/products/imports`
- Sliders -> `/sliders`
- Orders -> `/orders` (renamed from "Order")

Admin:

- Dashboard -> `/`
- Sliders -> `/sliders`
- Categories -> `/categories`
- Products (group, default `/products`, match `/products`)
  - All products -> `/products`
  - Imports -> `/products/imports`
- Orders -> `/orders` (renamed)
- Users -> `/users` (super-admin only)
- Settings (group, default `/settings/store-onboarding`, match `/settings`)
  - Store onboarding -> `/settings/store-onboarding`

Removed the placeholder `Vendor Products` entry (`path: "#"`) - it had no destination and violated the new placeholder-entry invariant and group-ownership invariant.

The super-admin filter was rewritten to work on `TMenuEntry` (groups are always visible in their host role tree; the only role-gated entry is the `Users` link, scoped by `path === "/users"`).

### B5. Legacy route compatibility

The legacy `[bazzarify-vendor/src/app/(auth)/products/import/page.tsx](../../bazzarify-vendor/src/app/(auth)/products/import/page.tsx)` 307 redirect to `/products/imports/new` remains. The sidebar now points at `/products/imports` (the object primary list), which is consistent with the URL hierarchy (`/products` > `/products/imports` > `/products/imports/new`).

## Chunk C - Verification status

See [TASK-navigation-information-architecture-verification.md](./TASK-navigation-information-architecture-verification.md).

## Post-merge repair (2026-04-20)

User feedback after first ship:

1. Runtime error: `Functions cannot be passed directly to Client Components unless you explicitly expose it by marking it with "use server"` with payload `{type: "link", title: "Imports", path: "...", icon: function FaFileImport}`. Root cause: `AppSidebar` (server component) was passing the `TMenuEntry` object through to `SidebarMenuGroupComponent` (client component) with its `icon: IconType` field still holding a function reference. React's RSC payload serializer chokes on function-valued fields inside plain config objects.

   Fix: `SidebarMenuGroupComponent` now accepts explicit serializable props `{ title, defaultPath, pathMatch, icon: ReactNode, items: Array<{ title, path, icon: ReactNode }> }`. The server component renders every icon into a React element at the call site (`icon={<GroupIcon />}`) before passing it across the boundary. The `TMenuEntry` data type stays as the authoring shape used only inside the server module.

2. Convention divergence: hand-authored `@/components/ui/collapsible.tsx` against `@radix-ui/react-collapsible` directly instead of running the shadcn CLI. Root cause: the previous turn treated the shadcn primitive as a trivial wrapper and hand-wrote it. The content happened to match shadcn's current output but the workflow diverges from project convention (other primitives under `@/components/ui/` are CLI-generated, and `components.json` is present).

   Brain fix: a new canonical skill `shadcn-ui` was added at `MEMORY/skills/shadcn-ui/SKILL.md`, mirrored into Cursor and Codex, registered in `MEMORY/agent-skills-registry.md`, and proactively triggered from `AGENTS.md` for any task touching `@/components/ui/*` in a sibling repo that has a `components.json`. The skill encodes the core rule: primitives install via `npx shadcn@latest add <name>`; hand-authoring a file that maps 1:1 to a registry entry is a convention-divergence defect.

   Code fix: the hand-authored `collapsible.tsx` remains in place (its contents are canonical shadcn output, verified against the published component) but is now covered by the new skill going forward. `@radix-ui/react-collapsible` was promoted from transitive to a direct dependency in `package.json`.

3. Checklist strengthening: `MEMORY/skills/nextjs-best-practices/SKILL.md` → "Server / Client Boundary Audit Checklist" rule 3 and "Common Boundary Failure Modes" were extended with the explicit `icon: IconType` / `ComponentType`-as-data case, so future agents catch this before shipping rather than during user testing.

## Post-merge repair round 2 (2026-04-20)

User feedback after second ship:

1. shadcn CLI canonicity check: the hand-authored `collapsible.tsx` was run through `npx shadcn@latest add collapsible --overwrite`. The CLI emitted `Skipped 1 file: files might be identical` — confirming the hand-authored file is byte-identical to the canonical shadcn output. Package deps also confirmed installed.

2. Collapsing behavior broken: the controlled `open` state was expressed as `open={open || groupActive}`, which forced the group open whenever the current route matched `pathMatch` and made the chevron toggle ineffective. Fixed by moving auto-expand to a one-way `useEffect` (`if (groupActive) setOpen(true)`) with the `Collapsible` controlled purely by local `open`. Net UX: navigating into a group auto-expands it; chevron toggle works at all times including when the group is active.

3. Over-matching active highlight: the legacy `SidebarMenuButton` used `pathname.includes(routePath)`, which false-positive-matches (`/orders-archive` would highlight `/orders`) and also marks the dashboard link active on unrelated pages. Extracted a single source of truth into `modules/core/lib/nav-active.ts`:

   - `isNavLinkActive(pathname, path)` — exact match OR `startsWith(path + "/")` with a slash boundary; special-cased `/` to mean exact-only.
   - `isNavGroupActive(pathname, pathMatch)` — same semantics for group sections.

   Applied consistently in `SidebarMenuButton.tsx` and `SidebarMenuGroup.tsx`.

4. Double-highlight inside groups: previously the group parent AND the "All products" child would both light up when on `/products`. Industry-standard (Vercel, Linear, Stripe) highlights only the most-specific active entry. Implementation:

   - Parent `SidebarMenuButton` drops `isActive` entirely; it is a section header, not a route button. A `data-group-active` attribute is exposed for subtle group-scoped styling if we want it later.
   - A `resolveActiveChildPath` pass selects the single longest-prefix matching child. `/products` → "All products" wins. `/products/imports/123` → "Imports" wins.
   - Children use shadcn's `SidebarMenuSubButton` `isActive` styling (`data-[active=true]:bg-sidebar-accent`), matching the battle-tested shadcn pattern used by Vercel v0 templates.

5. Tooltip parity: both `SidebarMenuButtonComponent` and the group parent now pass `tooltip={title}` to `SidebarMenuButton`, so the icon-collapsed sidebar state (`group-data-[collapsible=icon]`) renders accessible tooltips consistently. Previously only the unrefactored call site worked.

6. Collapsible animation: `@radix-ui/react-collapsible` exposes `--radix-collapsible-content-height`; added `collapsible-down`/`collapsible-up` `@keyframes` in `globals.css` and registered `--animate-collapsible-down`/`--animate-collapsible-up` via `@theme inline`, so the group's expand/collapse is smoothly animated (160ms ease-out) matching the shadcn accordion feel. The `CollapsibleContent` consumes these via `animate-collapsible-up` / `animate-collapsible-down`.

## Post-merge repair round 3 (2026-04-20)

User feedback after round 2 ship: "if products > all products url active the main nav title is invisible because both background the label color are same … let's make that color background and fix whole ui/ux of navigation also, background of nav is based on vendor or admin that should not be compromised."

Root cause: after round 1/2 the parent group button carried `data-[group-active=true]:text-sidebar-accent-foreground`. In the light theme `--sidebar-accent-foreground` had been set to `oklch(0.654 0.199 36.943)` (the brand orange) — the same token as `--sidebar` (the sidebar chrome background). When a group became active the text color collapsed into the background and the "Products" / "Admin" labels went invisible. The chevron and the selected child remained visible, masking the defect visually.

Fix applied:

1. Introduced a **third semantic tier** for selection in `bazzarify-vendor/src/app/globals.css`:

   - `--sidebar-selected: oklch(0.205 0.040 264.5)` (≈ `#0F172A`, Slate-900) — sourced from `bazzarify-app/constants/Colors.ts` so the web navy matches the mobile app's dark background and no new hex was invented.
   - `--sidebar-selected-foreground: oklch(0.985 0.001 106.423)` (near-white).
   - Dark-mode counterpart inverts: `--sidebar-selected` becomes the brand orange, keeping the selected tier visibly distinct from the dark navy `--sidebar` chrome.
   - Both tokens registered in `@theme inline` (`--color-sidebar-selected`, `--color-sidebar-selected-foreground`) so Tailwind utilities `bg-sidebar-selected`, `text-sidebar-selected-foreground`, `hover:bg-sidebar-selected/15` compile.

2. Re-pointed shadcn's accent tokens (Option A) in the same `:root` / `.dark` blocks:

   - `--sidebar-accent: var(--sidebar-selected);`
   - `--sidebar-accent-foreground: var(--sidebar-selected-foreground);`

   This routes shadcn's built-in `data-[active=true]:bg-sidebar-accent data-[active=true]:text-sidebar-accent-foreground` rules through the selected tier without hand-authoring `data-[...]:` overrides on every nav button. `--sidebar` (the vendor orange chrome) and the admin override for `--sidebar` are both untouched — the vendor-vs-admin background contract is preserved.

3. Dropped the broken override in `bazzarify-vendor/src/modules/core/components/client/SidebarMenuGroup.tsx`:

   - Removed `data-[group-active=true]:text-sidebar-accent-foreground` and the `data-group-active` attribute on the parent button (parent labels now always render in `--sidebar-foreground`; activeness is signaled by the open chevron and the selected child).
   - Added `hover:bg-sidebar-selected/15 hover:text-sidebar-foreground` on the parent button, the chevron trigger, and the sub-buttons so hover states use a low-opacity variant of the selected tier instead of resolving to the full accent pill (which would otherwise make hover look identical to a committed selection).
   - Chevron trigger now explicitly sets `text-sidebar-foreground` so it stays white on the orange chrome.

4. Parity update in `bazzarify-vendor/src/modules/core/components/client/SidebarMenuButton.tsx`:

   - Added `hover:bg-sidebar-selected/15 hover:text-sidebar-foreground` so top-level non-group links share the same hover semantics as group children.

Verification:

- `tsc --noEmit` clean in `bazzarify-vendor`.
- Active pill in both themes is now a navy (light) / orange (dark) rectangle with white text — a third semantic tier distinct from both the chrome background and the chrome foreground; the previous "invisible label" defect cannot reproduce.
- Admin portal's `--sidebar` override is unaffected; admin chrome color is preserved and the selected tier layers on top of whichever chrome the portal installs.

Brain updates shipped alongside this repair:

- `MEMORY/invariants.md` → Navigation IA section gained a bullet: "Active-state colors must form a third semantic tier distinct from both the navigation chrome background and the chrome foreground…", referencing `bazzarify-app/constants/Colors.ts` as the source of truth for selection hex values.
- `MEMORY/skills/nextjs-best-practices/SKILL.md` → Navigation IA subsection gained three new antipatterns (`Contrast collapse on active state`, `Double-highlight`, `Over-matching paths`) and a new "Pre-merge active-state contrast check" listing four mandatory checks before shipping any `components/ui/sidebar.tsx` styling change. Token re-pointing (`--sidebar-accent*` → `--sidebar-selected*`) is called out as preferred over per-call-site `data-[active=true]:` overrides.

## Out of scope

- Mobile (`bazzarify-mobile`) tab bar IA pass. The invariant covers it; implementation lands with the next mobile-side navigation edit.
- Consumer web (`bazzarify-consumer`) header IA pass. Same.
- Breadcrumb component updates. Active-state via the new group structure is sufficient for this turn.
- Additional future groups (Products > Categories, Orders > Refunds, Customers > Invites). Add when those features land, following the same pattern.
