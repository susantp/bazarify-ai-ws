---
name: nextjs-best-practices
description: Provides Next.js and React best-practice guidance for App Router patterns, server and client component boundaries, data fetching, bundle size, rendering performance, re-renders, and load-time optimization. Use when working on Next.js codebases, especially when reviewing, refactoring, or improving recently modified app code without changing intended behavior.
---

# Next.js Best Practices

Apply Next.js and React best practices with a bias toward measurable performance, correct server/client boundaries, and maintainable code.

Derived from Vercel's React and Next.js performance guidance, adapted into a concise Cursor skill.

## Goals

1. Improve performance and clarity without changing intended behavior.
2. Prefer App Router and server-first patterns when they fit the task.
3. Eliminate avoidable waterfalls, overfetching, and unnecessary client work.
4. Keep bundles smaller and rendering paths simpler.

## When To Use

- Reviewing or polishing recently modified Next.js code
- Improving App Router structure or server/client component boundaries
- Refactoring data fetching in pages, layouts, routes, or server actions
- Reducing bundle size or load-time regressions
- Investigating slow rendering, re-renders, or hydration issues
- Improving React/Next.js performance without changing product behavior

## High-Value Areas

### Server And Client Boundaries

- Keep components server-side by default unless client interactivity is required.
- Minimize data passed from server components into client components.
- Avoid turning large subtrees into client components without need.
- Keep server actions authenticated and scoped like other mutation surfaces.

#### Server / Client Boundary Audit Checklist (mandatory before closing any Next.js edit)

Treat "Event handlers cannot be passed to Client Component props" and its siblings as correctness defects, not runtime surprises. Before finishing an edit, walk every `.tsx` file touched or newly rendered in the edit path and confirm all of the following:

1. **Directory convention ⇒ directive**: a file located under `components/client/` (or any codebase-local convention that means "this is a client island") MUST start with `"use client"`. Directory naming is not enforceable by React — only the directive is. Missing directives in a `client/` folder is the single most common source of this class of bug.
2. **Capability ⇒ directive**: a file that uses any of the following MUST start with `"use client"`, regardless of folder:
   - DOM event handlers on intrinsic elements (`onClick`, `onChange`, `onSubmit`, `onInput`, `onKeyDown`, etc.)
   - React hooks (`useState`, `useEffect`, `useMemo`, `useRef`, `useTransition`, `useLayoutEffect`, `useReducer`, `useContext` where the provider is client, `useRouter` from `next/navigation`)
   - Browser-only globals (`window`, `document`, `navigator`, `localStorage`, `sessionStorage`, `crypto.randomUUID`) outside of guarded `typeof` checks
   - Third-party hooks-based libraries (`react-query`, `zustand` store hooks, `sonner`/`toast`, `framer-motion` hooks)
3. **Props crossing the boundary must be serializable**: when a Server Component renders a Client Component, every prop must be JSON-serializable. Functions, class instances, `Date` objects (pass ISO strings), `Map`/`Set`, and JSX containing event handlers (e.g. `<Button onClick={fn}/>` composed in the server file) all break the boundary. If you need to compose interactive JSX, build it inside a Client Component and import that, or pass primitives/strings/ReactNode trees that contain only Server Components and other Client Components (not raw event handlers). **Component/function references are the most subtle case**: passing `icon: FaFileImport` (a `react-icons` or `lucide-react` component reference) or any `ComponentType`/`IconType` field as data to a Client Component is a function-across-boundary violation even though it looks like static config. The Next.js RSC payload serializes plain data (`type: "link", title: "Imports", path: "/..."`) but chokes the instant a field holds a function body. The fix is always: **render the component inside the Server Component** (`icon={<FaFileImport />}`) so the prop value becomes a plain React element (JSON-serializable), then have the Client Component consume it as `ReactNode`. Do not alias `TFoo = { icon: IconType }` and pass the raw config through.
4. **`actionSlot` / `children` / render-prop patterns are a trap**: a Server Component that accepts a `ReactNode` slot and forwards it to a Client Component is fine only when the slot's subtree itself is composed of Server Components or Client Components — never intrinsic elements with inline handlers. If you find yourself writing `actionSlot={<Button onClick={...}>...</Button>}` in a server file, extract the button into a dedicated Client Component file with `"use client"`.
5. **Link vs Button**: for pure navigation use `<Button asChild><Link href="..."/></Button>` (no handler, server-safe). Reach for `onClick` only when there is actual client state or side effects beyond navigation.

When the audit finds a violation, fix it at the declaration (add `"use client"` to the leaf component file) rather than pushing the boundary further up. Moving the directive up the tree silently widens the client bundle and hides the boundary.

### Common Boundary Failure Modes

- File lives under `components/client/` but the `"use client"` directive was never added — Next.js treats it as a Server Component and rejects the first event handler it encounters. Fix at the file, not at the caller.
- A "generic" helper component (e.g. an ErrorComponent with a "Try again" button that calls `window.location.reload()`) is imported from both server pages and client screens; the directive must live on the helper.
- A Server Component imports a Client Component and passes a callback as prop ("onSubmit", "onCancel", etc.). The correct fix is to expose a Server Action via `action` prop or move the caller into a Client Component — not to serialize the function.
- A Server Component composes JSX with inline handlers and passes it via a `ReactNode` prop to a Client Component. The handler is lost at the RSC payload boundary; extract the interactive subtree into its own Client Component.
- A Server Component passes a navigation/table/sidebar config object whose shape includes `icon: IconType` (or any `ComponentType` field) to a Client Component. React complains with `Functions cannot be passed directly to Client Components ... {type: "link", title: "...", icon: function FooIcon}`. The fix is to render the icon into a `ReactNode` inside the Server Component (`icon: <FooIcon />`) before handing the object to the Client Component; do not redesign the client prop shape to accept a function.

### React Child Key Discipline

React surfaces duplicate-key warnings as console errors ("Encountered two children with the same key, `X`"). Treat them as defects, not warnings. Before closing any edit that renders a list (table columns, rows, select options, nav items, form field arrays, etc.):

1. **Every `.map(...) => <Element key={...}/>` must yield a key that is unique within its sibling set and stable across re-renders.** Do not use `index` when the list reorders, filters, or has inserts/deletes. Prefer domain identifiers (`uuid`, `id`, composite of `entity:id`).
2. **When composing a list from multiple sources** (e.g. custom columns plus a shared component's injected column, custom toolbar items plus plugin items), each source must namespace its keys so they cannot collide. `"__actions"`, `"__meta"`, `"__id"`, `"__select"` are the most common collisions because both sides reach for the same "obviously private" name.
3. **Shared/library components that auto-inject children** (columns, rows, tabs, steps) own a set of reserved keys. Before passing your own entries, read the component's source for hard-coded keys and avoid them. If you control the library, document the reserved keys in the component's prop JSDoc so the contract is discoverable without reading the source.

### Shared Component API Contracts

When consuming a shared component that accepts both a declarative collection (e.g. `columns`) AND an additive helper (e.g. `rowActions`, `toolbarAction`, `filters`), pick exactly one path for a given concern. Using both is almost always a bug:

- If the helper already renders what you need (the default "View" button column from `rowActions`), use it and skip the custom column.
- If you need custom rendering (conditional cancel/download actions), render your own column and drop the helper — do not pass both. Passing both produces duplicated keys, duplicated DOM, duplicated accessibility targets, and unclear ownership.
- Keys you choose for your own columns/rows must not collide with the library's reserved private keys (`__actions`, `__select`, `__expand`, etc.). Grep the shared component for `key:` literals before picking a name; when in doubt, prefix with your feature name (`import_actions`, `order_bulk_select`).

### Navigation Information Architecture

Navigation is a contract between the URL tree and the user's mental model. Getting the shape wrong is a correctness defect, not a styling nit. Before merging any change that adds, moves, or renames a navigable surface (sidebar entry, tab, header link, drawer item, mobile tab, command-palette group), walk these five pre-merge checks:

1. **Object-first check.** Every top-level navigation entry names a domain **object** (noun: `Products`, `Orders`, `Customers`, `Categories`, `Users`, `Sliders`). If an entry's label is a verb or a compound like `Product Imports`, `Order Refunds`, `User Invites`, `Bulk Upload`, it is an action/view on an object and must be a child of that object, not a sibling of it.
2. **URL-mirror check.** The nav hierarchy must mirror the URL hierarchy. A route at `/<object>/<child>` must render as a child of the `<object>` group in the sidebar/header. If the URL says `/products/imports` but the sidebar places `Product Imports` next to `Products`, the nav shape is wrong.
3. **Peer-shape check.** All top-level entries within a single navigation surface share shape. You cannot mix domain objects (`Products`, `Orders`) with secondary views of another object (`Product Imports`) or with action verbs (`Import`, `Bulk`). If peers do not share shape, the outlier relocates under its owning object.
4. **Group-ownership check.** Every route under `/<object>/...` must be a registered child of the `<object>` group's sub-nav (or intentionally hidden, e.g. detail pages). An unregistered `/<object>/<child>` route is incomplete nav wiring; the fix is to add it as a child, not to promote it to a top-level entry.
5. **Duplicate-surface check.** The group parent link and the "All <objects>" child can resolve to the same route (`/<object>`) — that is intentional Stripe/Vercel behavior. But a given route must appear in exactly one place in the tree. Do not ship two top-level entries pointing at the same URL, and do not ship a placeholder entry (`path: "#"`, `href: null`, `TODO`).

#### Common antipatterns

- **Flattening:** promoting a secondary feature of an existing object to a top-level entry (`Products` and `Product Imports` as peers). The correction is `Products` → `[All products, Imports]`.
- **Pivot confusion:** nesting an object underneath an unrelated object because they share a prefix in code (`Users > Invoices` when invoices belong to `Billing`). Use the user-facing taxonomy, not the implementation module graph.
- **Orphan routes:** shipping a page at `/<object>/<child>` with no nav affordance. If a human should reach it via navigation, it must be registered in its group; if it is truly internal (redirect, deep-link target), exempt it explicitly and document the exemption at the call site.
- **Ghost groups:** a placeholder parent entry with `path: "#"` or a non-existent default child. Every group must have a real `defaultPath` that resolves to the object's primary list (or dashboard), and every child path must be a mounted route.
- **Verb-as-peer:** a top-level `Import`, `Export`, `Bulk`, `Archive`, `Reports`, `Settings` entry. These are actions on an object and live under it.
- **Contrast collapse on active state:** defining the active-item text color as the same token as the sidebar chrome background (or vice versa) makes the label disappear when active. A common trap is `data-[active=true]:text-sidebar-accent-foreground` where `--sidebar-accent-foreground` has been set to the same value as `--sidebar`. Active states require a **third semantic tier** — a `--sidebar-selected` / `--sidebar-selected-foreground` pair distinct from both `--sidebar` and `--sidebar-foreground` in every theme. When possible, re-point `--sidebar-accent*` to the selected tier so shadcn's built-in `data-[active=true]` rules flow through without per-call-site overrides, instead of hand-authoring `data-[...]:` classes on each button. Source colors from existing ecosystem tokens (e.g. sibling mobile app) rather than inventing hex values.
- **Double-highlight:** marking both the group parent and the active child as `isActive`. Only the most specific match should carry the selected pill; the group parent's "activeness" is signaled by the open chevron and the visible selected child, not by duplicating the pill.
- **Over-matching paths:** using a naive `pathname.startsWith(path)` for active detection causes `/products-v2` to light up `/products`. Active matching must be **exact or prefix-with-boundary** (`pathname === path || pathname.startsWith(path + "/")`), with the root `/` special-cased to exact-only.

#### Pre-merge active-state contrast check

Before merging any navigation or `components/ui/sidebar.tsx` styling change, verify in both themes:
- The active pill background is visibly distinct from the chrome background.
- The active pill foreground is visibly distinct from the active pill background **and** from the chrome foreground.
- Hover states use a low-opacity variant of the selected tier (e.g. `hover:bg-sidebar-selected/15`) rather than the full selected color, so hover never looks like a committed selection.
- No navigation component hand-authors `data-[active=true]:bg-*` or `data-[active=true]:text-*` classes when the token system can express the intent via `--sidebar-accent*` → `--sidebar-selected*` re-pointing.

Search terms for recall: `object-action IA`, `navigation flattening`, `nav group`, `secondary navigation`, `information architecture`, `sidebar hierarchy`, `URL mirror`, `peer shape`, `active-state contrast`, `sidebar-selected`, `contrast collapse`, `double-highlight`, `startsWith boundary`.

### Data Fetching

- Start independent async work early and await late.
- Parallelize independent fetches instead of serial waterfalls.
- Use Suspense and streaming boundaries where they improve perceived speed.
- Avoid duplicate fetches and duplicate serialization across component boundaries.

### Bundle Size

- Avoid barrel imports that pull unnecessary modules into the bundle.
- Use dynamic imports for heavy, non-critical client components.
- Load third-party code only when needed and as late as practical.
- Watch for accidental client-only dependencies leaking into broad surfaces.

### Rendering And Re-renders

- Keep expensive work out of hot render paths.
- Avoid unnecessary effects for derived state.
- Prefer stable dependencies, functional state updates, and event-local logic.
- Every mapped sibling and dynamic table column must use a stable key unique within its immediate collection. Structural column keys must be unique even when renderers read the same record property; never use array indexes or duplicate source-field names as keys.
- Before closing a UI edit, scan modified `.map(...)` calls and column arrays for duplicate or unstable keys and verify the rendered collection's identity semantics.
- Data tables should prefer a small set of decision-useful columns over dumping the full record. Truncate long values with CSS and expose the complete value through an accessible hover/focus tooltip; move secondary details to the detail surface. Constrain the table layout so long content cannot expand the viewport; retain local horizontal scrolling only as a deliberate fallback.
- Extract expensive or static subtrees when it clearly reduces churn.

### Hydration And UX

- Prevent avoidable hydration mismatches by keeping server and client output aligned.
- Suppress mismatches only when the divergence is intentional and understood.
- Prefer loading and transition patterns that preserve responsiveness.
- Use the shared responsive page container for consumer/vendor web content (`container mx-auto` with breakpoint-aware insets) so primary pages do not stretch across large viewports. Keep wide data tables locally scrollable rather than removing the page constraint.

## Optimization Workflow

1. Measure or identify the concrete problem first.
2. Apply the smallest targeted improvement.
3. Re-check the same surface for regressions or improvement.
4. Keep the change only if it improves behavior, clarity, or measurable performance.

## Guardrails

- Do not force client components when server components are sufficient.
- Do not apply memoization or caching blindly without a reason.
- Do not broaden focused cleanup into architecture churn unless the user asks.
- Do not trade readability for micro-optimizations without evidence.

## Good Triggers

Use this skill when the user asks to:

- improve a Next.js page, layout, route, or server action
- review Next.js code for best practices
- optimize bundle size, waterfalls, or load time
- fix React re-renders or hydration issues in Next.js
- polish recently modified Next.js code without changing behavior
