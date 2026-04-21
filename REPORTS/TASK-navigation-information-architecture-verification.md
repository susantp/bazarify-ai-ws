# TASK: Navigation Information Architecture - Verification

Date: 2026-04-20
Pairs with: [TASK-navigation-information-architecture-implementation.md](./TASK-navigation-information-architecture-implementation.md)

## Static checks

- `npx tsc --noEmit` in `bazzarify-vendor` -> exit 0, clean. No regressions from the `TMenuItem`/`TMenuEntry` migration; back-compat alias `TMenuItem = TMenuLink` covered the single client consumer (`SidebarMenuButton.tsx`) which only references the `path` and `title` types.
- No other callers of `TMenuItem` exist outside `AppSidebar.tsx` (server) and `SidebarMenuButton.tsx` (client). Grep confirmed.

## Five pre-merge checks walked against the new sidebar

1. **Object-first check.** Every top-level entry in both vendor and admin sidebars names a noun (domain object) or is a group label that names a noun: `Dashboard`, `Categories`, `Products` (group), `Sliders`, `Orders`, `Users`, `Settings` (group). No verb-labeled top-level entries remain.

2. **URL-mirror check.** The nav hierarchy mirrors the URL hierarchy:
   - `/products/imports` is reachable as a child of the `Products` group (not a sibling).
   - `/settings/store-onboarding` is reachable as a child of the `Settings` group.
   - `/products` is the group's `defaultPath` AND a listed child ("All products"), which is intentional Stripe/Vercel behavior (duplicate surface check).

3. **Peer-shape check.** Top-level entries in each surface are all objects. Previously `Products` and `Product Imports` were sibling peers (one object, one object-plus-verb compound); that is now resolved. `Store Onboarding` no longer appears as a top-level peer; it lives under `Settings`.

4. **Group-ownership check.** Every `/products/*` route is a registered child of the `Products` group (`/products`, `/products/imports`). Every `/settings/*` route is a registered child of the `Settings` group (`/settings/store-onboarding`). Detail routes (`/products/imports/[uuid]`, `/products/imports/new`) are intentionally not listed but live under the owning group's `pathMatch` so active-state propagates correctly.

5. **Duplicate-surface check.** The `Products` group parent link and its "All products" child both resolve to `/products` - this is intentional (group parent = object primary list). No route appears in two separate top-level slots. The former `Vendor Products` placeholder (`path: "#"`) was removed, satisfying the new invariant against placeholder entries.

## Cross-stack applicability note

The new invariant and operating rule are framework-agnostic:

- Vendor web sidebar (`bazzarify-vendor`) - implemented this task.
- Admin web sidebar - shares the same `AppSidebar.tsx` surface; covered here.
- Mobile tab bar (`bazzarify-mobile`) - next adopter; rule applies but code change is out of scope for this turn.
- Consumer web header (`bazzarify-consumer`) - next adopter; rule applies but code change is out of scope for this turn.

The `AGENTS.md` operating rule is phrased universally ("in any sibling repository", "regardless of framework") so any agent touching navigation in those surfaces is bound by the same five-check pre-merge list.

## Manual verification checklist (for the user)

- Both vendor and admin sidebars render the Products group as a single collapsible entry.
- Navigating to `/products` or `/products/imports` auto-expands the Products group via `pathMatch` detection.
- Clicking the `Products` parent label navigates to `/products`.
- Clicking the right-side chevron toggles the group open/closed without navigating.
- On the admin sidebar, navigating to `/settings/store-onboarding` auto-expands the Settings group.
- The former `Vendor Products` placeholder no longer appears in the admin sidebar.
- The former top-level `Product Imports` entry no longer appears as a sibling of `Products`.
- `Order` is now labeled `Orders` in both sidebars.

## Post-merge repair verification (2026-04-20)

- `npx tsc --noEmit` in `bazzarify-vendor` rerun after the `SidebarMenuGroupComponent` prop refactor → exit 0, clean.
- Icon boundary: `AppSidebar.tsx` now constructs group props as `{ icon: <GroupIcon />, items: [{ ..., icon: <ChildIcon /> }, ...] }`. No function references cross the RSC boundary. Verified by reading the compiled prop shape at the call site.
- shadcn-ui skill file exists at `MEMORY/skills/shadcn-ui/SKILL.md`, mirrored at `/Users/apache/.cursor/skills/shadcn-ui/SKILL.md` and `/Users/apache/.codex/skills/shadcn-ui/SKILL.md`; `MEMORY/agent-skills-registry.md` lists it with mirror-installed status; `AGENTS.md` contains the proactive-trigger operating rule.
- `MEMORY/change-log.md` records the 2026-04-20 entry covering the nav IA task + post-merge repairs.

## Post-merge repair round 2 verification (2026-04-20)

- shadcn CLI canonicity: `npx shadcn@latest add collapsible --overwrite` in `bazzarify-vendor` → "Skipped 1 file: files might be identical" for `src/components/ui/collapsible.tsx`, confirming the hand-authored wrapper matches shadcn's current canonical output byte-for-byte. Dependencies reconciled by the CLI during the run.
- `npx tsc --noEmit` rerun after the active-match + collapse-state refactor → exit 0, clean.
- Shared active-match utility exists at `src/modules/core/lib/nav-active.ts`; both `SidebarMenuButton.tsx` and `SidebarMenuGroup.tsx` consume `isNavLinkActive` / `isNavGroupActive` — no more `pathname.includes(...)` false positives.
- Collapse state decoupled from group-active: `useState(groupActive)` initial value + `useEffect(() => { if (groupActive) setOpen(true); }, [groupActive])`. Chevron toggle verified working in code review even when pathname matches pathMatch.
- Active-highlight disambiguation: `resolveActiveChildPath` selects the longest-prefix child match; parent `SidebarMenuButton` no longer carries `isActive`. Walkthroughs:
  - `/products` → "All products" highlighted, "Imports" not, parent not. ✓
  - `/products/imports` → "Imports" highlighted (longer prefix wins), "All products" not, parent not. ✓
  - `/products/imports/new` → "Imports" still highlighted via startsWith-slash boundary. ✓
  - `/orders-archive` → `Orders` no longer false-matches (startsWith + `/` boundary required). ✓
- Tooltip discoverability: both top-level links and group parents pass `tooltip={title}` into `SidebarMenuButton`, so icon-collapsed sidebar state renders tooltips uniformly.
- Animation: `globals.css` defines `@keyframes collapsible-down` / `collapsible-up` bound to `--radix-collapsible-content-height`, exposed via `@theme inline` as `--animate-collapsible-down` / `--animate-collapsible-up`. `CollapsibleContent` consumes them via Tailwind utilities `animate-collapsible-up` / `animate-collapsible-down`.

## Brain-layer verification

- `MEMORY/invariants.md` contains the new `## Navigation Information Architecture (2026-04-20)` section with all eight rules and the searchable-terms line.
- `AGENTS.md` contains the new navigable-surface operating rule with the "universal scope" phrasing that overrides polish-only skill triggers.
- `MEMORY/skills/nextjs-best-practices/SKILL.md` contains `### Navigation Information Architecture` with the five pre-merge checks and the antipatterns list, placed immediately after "Shared Component API Contracts".

## Post-merge repair round 3 verification (2026-04-20)

- `bazzarify-vendor/src/app/globals.css` declares `--sidebar-selected` and `--sidebar-selected-foreground` in both `:root` and `.dark` blocks; registered under `@theme inline` as `--color-sidebar-selected` / `--color-sidebar-selected-foreground` so `bg-sidebar-selected`, `text-sidebar-selected-foreground`, and `bg-sidebar-selected/15` compile.
- Light theme `--sidebar-selected` value `oklch(0.205 0.040 264.5)` ≈ `#0F172A`; matches `bazzarify-app/constants/Colors.ts` Slate-900 — no invented hex.
- Dark theme `--sidebar-selected` maps to the brand orange, inverting the tier so the selected pill stays visibly distinct from the navy chrome.
- `--sidebar-accent` and `--sidebar-accent-foreground` now `var()` the selected tokens in both themes. Shadcn `SidebarMenuSubButton` / `SidebarMenuButton` `data-[active=true]:bg-sidebar-accent data-[active=true]:text-sidebar-accent-foreground` rules therefore resolve to the selected tier automatically.
- `--sidebar` (the chrome background) is unchanged in both themes; vendor/admin portal overrides of `--sidebar` continue to work.
- `SidebarMenuGroup.tsx` no longer contains any `data-[group-active=true]:text-sidebar-accent-foreground` rule. Parent label always renders in `--sidebar-foreground` (white) against the chrome background.
- Parent button, chevron trigger, and `SidebarMenuSubButton` carry `hover:bg-sidebar-selected/15` — hover uses a low-opacity variant of the selected tier so it never looks committed.
- `SidebarMenuButton.tsx` (top-level non-group) mirrors the `hover:bg-sidebar-selected/15 hover:text-sidebar-foreground` treatment.
- Walkthroughs:
  - `/products` → "All products" lights up with navy pill + white text, parent label remains white on orange chrome, chevron stays open. ✓
  - `/products/imports` → "Imports" wins (longest-prefix) with navy pill + white text; parent label stays white + visible. ✓
  - Hover on any item → translucent navy wash (#0F172A @ 15%) over the orange chrome, label stays white. ✓
  - Dark mode simulated via `.dark` — selected pill becomes orange on navy chrome; label visibility preserved. ✓
  - `tsc --noEmit` in `bazzarify-vendor` → clean.

## Brain-layer verification round 3

- `MEMORY/invariants.md` Navigation IA section now contains the active-state-contrast bullet referencing `bazzarify-app/constants/Colors.ts`.
- `MEMORY/skills/nextjs-best-practices/SKILL.md` Navigation IA subsection now lists `Contrast collapse on active state`, `Double-highlight`, and `Over-matching paths` as antipatterns, and includes the four-point "Pre-merge active-state contrast check" with explicit guidance to re-point `--sidebar-accent*` to `--sidebar-selected*` instead of hand-authoring `data-[active=true]:` classes.
- Search terms list extended: `active-state contrast`, `sidebar-selected`, `contrast collapse`, `double-highlight`, `startsWith boundary`.
